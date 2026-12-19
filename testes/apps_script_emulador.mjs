// Emula um aplicativo da Web do Google Apps Script implantado com "Executar como: eu" e
// "Quem pode acessar: qualquer pessoa", rodando o apps_script/dist gerado pelo preparar.py.
//
// Como no Google:
// - GET e POST em /exec chamam doGet(e) e doPost(e), com e.parameter e e.postData;
// - a resposta de um ContentService sai por um redirecionamento 302 para outra URL, que a
//   entrega com Access-Control-Allow-Origin: *; a de um HtmlService sai direto;
// - a verificação prévia (preflight, OPTIONS) do CORS é recusada, então só requisições simples
//   funcionam. GET /__preflights informa quantas foram recusadas.
// Serviços emulados: ContentService, HtmlService, Utilities, PropertiesService, SpreadsheetApp
// (planilha em memória) e LockService. Se o Bazar.js passar a usar outro serviço do Google,
// estenda este emulador no mesmo PR.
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

class TextOutput {
  constructor(content = "") { this.content = String(content); this.mimeType = "text/plain"; }
  setMimeType(mimeType) { this.mimeType = mimeType; return this; }
  getContent() { return this.content; }
}

class HtmlOutput {
  constructor(html = "") { this.html = String(html); }
  setTitle() { return this; }
  addMetaTag() { return this; }
  getContent() { return this.html; }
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
  ContentService: {
    createTextOutput: content => new TextOutput(content),
    MimeType: { JSON: "application/json", TEXT: "text/plain", CSV: "text/csv" },
  },
  HtmlService: { createHtmlOutput: html => new HtmlOutput(html) },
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

const echoes = new Map();
let refusedPreflights = 0;
const cors = { "Access-Control-Allow-Origin": "*" };

function event(url, body, contentType) {
  const parameters = {};
  for (const [key, value] of url.searchParams) (parameters[key] ||= []).push(value);
  const parameter = Object.fromEntries(Object.entries(parameters).map(([key, values]) => [key, values[0]]));
  const base = { parameter, parameters, queryString: url.search.slice(1), contextPath: "", contentLength: -1 };
  if (body === null) return base;
  return {
    ...base,
    contentLength: Buffer.byteLength(body),
    postData: { contents: body, length: Buffer.byteLength(body), type: contentType || "text/plain", name: "postData" },
  };
}

function respond(response, output) {
  if (output instanceof TextOutput) {
    const id = crypto.randomUUID();
    echoes.set(id, output);
    response.writeHead(302, { ...cors, Location: `/macros/echo?user_content_key=${id}` });
    return response.end();
  }
  if (output instanceof HtmlOutput) {
    response.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
    return response.end(output.getContent());
  }
  throw new Error("A função não devolveu um ContentService nem um HtmlService.");
}

createServer((request, response) => {
  const url = new URL(request.url, "http://localhost");
  if (request.method === "OPTIONS") {
    refusedPreflights++;
    response.writeHead(405);
    return response.end();
  }
  if (request.method === "GET" && url.pathname === "/__preflights") {
    response.writeHead(200, { ...cors, "Content-Type": "application/json" });
    return response.end(JSON.stringify({ recusados: refusedPreflights }));
  }
  if (request.method === "GET" && url.pathname === "/macros/echo") {
    const id = url.searchParams.get("user_content_key");
    const output = echoes.get(id);
    echoes.delete(id);
    if (!output) {
      response.writeHead(404);
      return response.end();
    }
    response.writeHead(200, { ...cors, "Content-Type": `${output.mimeType}; charset=utf-8` });
    return response.end(output.getContent());
  }
  if (url.pathname !== "/exec" || !["GET", "POST"].includes(request.method)) {
    response.writeHead(404);
    return response.end();
  }
  let body = "";
  request.on("data", chunk => { body += chunk; });
  request.on("end", () => {
    const handler = request.method === "GET" ? "doGet" : "doPost";
    try {
      if (typeof context[handler] !== "function") throw new Error(`Função ${handler} não encontrada.`);
      const e = event(url, request.method === "GET" ? null : body, request.headers["content-type"]);
      respond(response, context[handler](e));
    } catch (error) {
      // Como o Google, um erro não tratado vira uma página HTML de erro, sem CORS.
      response.writeHead(500, { "Content-Type": "text/html; charset=utf-8" });
      response.end(`<p>Erro de script: ${error.message}</p>`);
    }
  });
}).listen(Number(port), "127.0.0.1", () => {
  console.log(`Apps Script emulado em http://127.0.0.1:${port}/exec (${scripts.join(", ")})`);
});
