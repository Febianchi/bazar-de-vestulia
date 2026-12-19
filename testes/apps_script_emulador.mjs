// Emula o suficiente do Google Apps Script para rodar o apps_script/dist gerado pelo preparar.py:
// Utilities, PropertiesService, SpreadsheetApp (planilha em memória) e LockService, além de um
// google.script.run que chama as funções públicas do script por HTTP.
//
// Se o Bazar.js passar a usar outro serviço do Google, estenda este emulador no mesmo PR.
// O emulador não reproduz o iframe nem as restrições do HtmlService.
//
// Uso: node testes/apps_script_emulador.mjs <dist> <porta> <chave-do-mestre> <id-da-planilha>
import { readFileSync, readdirSync } from "node:fs";
import { createServer } from "node:http";
import { join } from "node:path";
import vm from "node:vm";
import zlib from "node:zlib";
import crypto from "node:crypto";

const [dist, port, masterKey, sheetId] = process.argv.slice(2);

// O Apps Script representa bytes como inteiros com sinal (byte[] do Java).
const toSigned = buffer => Array.from(buffer, byte => (byte > 127 ? byte - 256 : byte));
const toBuffer = bytes => Buffer.from(bytes.map(byte => (byte < 0 ? byte + 256 : byte)));

class Blob {
  constructor(bytes) { this.bytes = bytes; }
  getBytes() { return this.bytes; }
  getDataAsString() { return toBuffer(this.bytes).toString("utf8"); }
}

class Sheet {
  constructor() { this.rows = []; }
  getLastRow() { return this.rows.length; }
  setFrozenRows() {}
  deleteRow(row) { this.rows.splice(row - 1, 1); }
  getRange(row, column, rows = 1, columns = 1) {
    const sheet = this;
    return {
      getValues: () => Array.from({ length: rows }, (_, r) =>
        Array.from({ length: columns }, (_, c) => sheet.rows[row - 1 + r]?.[column - 1 + c] ?? "")),
      setValues(values) {
        values.forEach((line, r) => {
          const target = (sheet.rows[row - 1 + r] ||= []);
          line.forEach((value, c) => { target[column - 1 + c] = value; });
        });
        for (let index = 0; index < sheet.rows.length; index++) sheet.rows[index] ||= [];
        return this;
      },
    };
  }
}

const sheets = new Map();
const book = {
  getName: () => "Planilha emulada",
  getSheetByName: name => sheets.get(name) || null,
  insertSheet: name => { const sheet = new Sheet(); sheets.set(name, sheet); return sheet; },
};
const properties = { PLANILHA_ID: sheetId, CHAVE_MESTRE: masterKey };

const context = vm.createContext({
  console,
  Utilities: {
    base64Decode: text => toSigned(Buffer.from(text, "base64")),
    base64Encode: bytes => toBuffer(bytes).toString("base64"),
    newBlob: data => new Blob(typeof data === "string" ? toSigned(Buffer.from(data, "utf8")) : data),
    ungzip: blob => new Blob(toSigned(zlib.gunzipSync(toBuffer(blob.getBytes())))),
    computeDigest: (_, value) => toSigned(crypto.createHash("sha256").update(value, "utf8").digest()),
    DigestAlgorithm: { SHA_256: "SHA_256" },
    Charset: { UTF_8: "UTF_8" },
  },
  PropertiesService: {
    getScriptProperties: () => ({
      getProperty: key => properties[key] ?? null,
      getProperties: () => ({ ...properties }),
    }),
  },
  SpreadsheetApp: {
    openById: id => { if (id !== sheetId) throw new Error("Planilha inexistente: " + id); return book; },
    flush: () => {},
  },
  LockService: { getScriptLock: () => ({ waitLock() {}, releaseLock() {} }) },
});

// Como no editor do Apps Script: arquivos em ordem alfabética, num único escopo global.
const scripts = readdirSync(dist).filter(name => name.endsWith(".js")).sort();
for (const name of scripts) vm.runInContext(readFileSync(join(dist, name), "utf8"), context, { filename: name });

const shim = `<script>
  function runner(onSuccess, onFailure) {
    return new Proxy({}, { get(_, name) {
      if (name === "withSuccessHandler") return handler => runner(handler, onFailure);
      if (name === "withFailureHandler") return handler => runner(onSuccess, handler);
      return (...args) => fetch("/rpc/" + name, { method: "POST", body: JSON.stringify(args) })
        .then(response => response.json())
        .then(result => result.ok ? onSuccess?.(result.value) : onFailure?.(new Error(result.error)));
    } });
  }
  window.google = { script: { run: runner(null, null) } };
</script>`;

createServer((request, response) => {
  if (request.method === "GET" && request.url === "/") {
    const page = readFileSync(join(dist, "Acesso.html"), "utf8").replace("<head>", "<head>" + shim);
    response.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
    return response.end(page);
  }
  const match = /^\/rpc\/([A-Za-z0-9]+)$/.exec(request.url);
  if (request.method !== "POST" || !match) {
    response.writeHead(404);
    return response.end();
  }
  let body = "";
  request.on("data", chunk => { body += chunk; });
  request.on("end", () => {
    const name = match[1];
    let result;
    try {
      // Como no Apps Script, funções terminadas em _ são privadas e a página não pode chamá-las.
      if (name.endsWith("_") || typeof context[name] !== "function") throw new Error(`Função indisponível: ${name}`);
      const value = context[name](...JSON.parse(body || "[]"));
      result = { ok: true, value: JSON.parse(JSON.stringify(value ?? null)) };
    } catch (error) {
      result = { ok: false, error: error.message };
    }
    response.writeHead(200, { "Content-Type": "application/json" });
    response.end(JSON.stringify(result));
  });
}).listen(Number(port), "127.0.0.1", () => {
  console.log(`Apps Script emulado em http://127.0.0.1:${port} (${scripts.join(", ")})`);
});
