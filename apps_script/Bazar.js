// API de presets do Bazar. O site, servido pelo GitHub Pages, chama este aplicativo da Web por
// fetch (veja site/apps-script.js): GET ?acao=presets lista os presets publicados, e POST recebe
// um JSON em texto puro com a ação "entrar", "publicar" ou "despublicar". REGISTROS, LARGURAS e
// GRUPOS vêm do Catalogo.js, gerado pelo apps_script/preparar.py.
const SITE = "https://febianchi.github.io/bazar-de-vestulia/";
const ABA_PRESETS = "Presets publicados";
const MAX_PRESETS = 100;
const MAX_BYTES = 256 * 1024;
const TAMANHO_CELULA = 40000;
const CELULAS = Math.ceil(Math.ceil(MAX_BYTES / 3) * 4 / TAMANHO_CELULA);
const ID_VALIDO = /^[a-z0-9-]{1,80}$/;
const CHAVE_VALIDA = /^[A-Za-z0-9_-]{20,256}$/;

function doGet(e) {
  if (e && e.parameter && e.parameter.acao === "presets") return responder_(listarPresets);
  // O link /exec já serviu o site inteiro. Quem ainda o usa é levado ao GitHub Pages.
  return HtmlService.createHtmlOutput(paginaDoSite_())
    .setTitle("Bazar de Vestulia")
    .addMetaTag("viewport", "width=device-width, initial-scale=1");
}

function doPost(e) {
  return responder_(() => {
    let pedido = null;
    try {
      pedido = JSON.parse(e && e.postData ? e.postData.contents : "");
    } catch (error) {
      pedido = null;
    }
    if (!objeto_(pedido)) throw new Error("O pedido enviado ao Apps Script é inválido.");
    if (pedido.acao === "entrar") return entrarComoMestre(pedido.chave);
    if (pedido.acao === "publicar") return publicarPreset(pedido.chave, pedido.preset);
    if (pedido.acao === "despublicar") return despublicarPreset(pedido.chave, pedido.id);
    throw new Error("Ação desconhecida.");
  });
}

function responder_(acao) {
  let resultado;
  try {
    resultado = { ok: true, valor: acao() };
  } catch (error) {
    resultado = { ok: false, erro: (error && error.message) || "Erro inesperado no Apps Script." };
  }
  return ContentService.createTextOutput(JSON.stringify(resultado)).setMimeType(ContentService.MimeType.JSON);
}

function paginaDoSite_() {
  return `<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <base target="_top">
  <style>
    :root { color-scheme: dark; font: 16px/1.5 system-ui, sans-serif; background: #1a222e; color: #f3eddc; }
    body { margin: 0; min-height: 100vh; display: grid; place-items: center; padding: 16px; box-sizing: border-box; }
    main { width: min(100%, 420px); box-sizing: border-box; padding: 24px; border: 1px solid #717e66; border-radius: 8px; background: #23312c; }
    h1 { margin-top: 0; font: 600 clamp(25px, 7vw, 36px) Georgia, serif; }
    a { color: #ebd298; font-weight: 700; }
  </style>
</head>
<body>
  <main>
    <h1>Bazar de Vestulia</h1>
    <p>O Bazar agora abre no GitHub Pages, com o mapa e os presets publicados para a mesa.</p>
    <p><a href="${SITE}">Abrir o Bazar de Vestulia</a></p>
    <p>Atualize o link salvo nos favoritos.</p>
  </main>
</body>
</html>`;
}

function listarPresets() {
  const id = PropertiesService.getScriptProperties().getProperty("PLANILHA_ID");
  const sheet = abrirPlanilha_(id).getSheetByName(ABA_PRESETS);
  if (!sheet || sheet.getLastRow() < 2) return { publishing: true, presets: [] };
  const rows = sheet.getRange(2, 1, sheet.getLastRow() - 1, CELULAS + 1).getValues();
  const presets = rows.filter(row => String(row[0]).startsWith("preset:")).map(lerPresetPublicado_);
  return { publishing: true, presets };
}

function lerPresetPublicado_(row) {
  const data = row.slice(1).map(value => String(value).slice(1)).join("");
  return JSON.parse(Utilities.newBlob(Utilities.base64Decode(data)).getDataAsString("UTF-8"));
}

function entrarComoMestre(chave) {
  autorizarMestre_(chave);
  return true;
}

function publicarPreset(chave, preset) {
  const config = autorizarMestre_(chave);
  if (!presetValido_(preset)) throw new Error("O preset contém dados inválidos.");

  const data = Utilities.newBlob(JSON.stringify(preset), "application/json").getBytes();
  if (data.length > MAX_BYTES) throw new Error("O preset excede o tamanho aceito.");
  const encoded = Utilities.base64Encode(data);
  const key = "preset:" + preset.id;
  const row = [key];
  for (let index = 0; index < CELULAS; index++) {
    const offset = index * TAMANHO_CELULA;
    const part = encoded.slice(offset, offset + TAMANHO_CELULA);
    row.push(part ? ":" + part : "");
  }

  return alterarPublicacoes_(() => {
    const book = abrirPlanilha_(config.PLANILHA_ID);
    let sheet = book.getSheetByName(ABA_PRESETS);
    if (!sheet) {
      sheet = book.insertSheet(ABA_PRESETS);
      sheet.getRange(1, 1, 1, 2).setValues([["ID do preset", "Conteúdo publicado (gerenciado pelo Bazar)"]]);
      sheet.setFrozenRows(1);
    }
    const last = sheet.getLastRow();
    const keys = chavesPublicadas_(sheet);
    const index = keys.indexOf(key);
    if (index === -1 && keys.filter(value => String(value).startsWith("preset:")).length >= MAX_PRESETS) {
      throw new Error("O limite de presets publicados foi atingido.");
    }
    sheet.getRange(index === -1 ? last + 1 : index + 2, 1, 1, row.length).setValues([row]);
    return { preset };
  });
}

function despublicarPreset(chave, id) {
  const config = autorizarMestre_(chave);
  if (!idValido_(id)) throw new Error("O identificador do preset é inválido.");

  return alterarPublicacoes_(() => {
    const sheet = abrirPlanilha_(config.PLANILHA_ID).getSheetByName(ABA_PRESETS);
    const index = sheet ? chavesPublicadas_(sheet).indexOf("preset:" + id) : -1;
    if (index === -1) return { id };
    const row = index + 2;
    const preset = lerPresetPublicado_(sheet.getRange(row, 1, 1, CELULAS + 1).getValues()[0]);
    sheet.deleteRow(row);
    return { id, preset };
  });
}

function chavesPublicadas_(sheet) {
  const last = sheet.getLastRow();
  return last > 1 ? sheet.getRange(2, 1, last - 1, 1).getValues().map(([id]) => id) : [];
}

function alterarPublicacoes_(edit) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const result = edit();
    SpreadsheetApp.flush();
    return result;
  } finally {
    lock.releaseLock();
  }
}

function autorizarMestre_(chave) {
  const config = PropertiesService.getScriptProperties().getProperties();
  if (!validaChave_(config.CHAVE_MESTRE)) throw new Error("Configure a propriedade CHAVE_MESTRE no Apps Script.");
  if (!chaveConfere_(chave, config.CHAVE_MESTRE)) throw new Error("Chave do mestre inválida.");
  return config;
}

function idPlanilha_(configurado) {
  const valor = (configurado || "").trim();
  const link = /^https:\/\/docs\.google\.com\/spreadsheets\/(?:u\/\d+\/)?d\/([\w-]+)(?:[/?#]|$)/.exec(valor);
  const id = link ? link[1] : valor;
  if (!/^[\w-]+$/.test(id)) throw new Error("PLANILHA_ID precisa ser o ID ou o link de uma planilha do Google Sheets.");
  return id;
}

function abrirPlanilha_(configurado) {
  const id = idPlanilha_(configurado);
  try {
    return SpreadsheetApp.openById(id);
  } catch (error) {
    console.error("Falha ao abrir a planilha de presets:", error);
    throw new Error("A planilha de presets está indisponível. Peça ao mestre para verificar a configuração.");
  }
}

// O README mostra como chamar este diagnóstico a partir do editor do Apps Script.
function diagnosticarPlanilha_() {
  const valor = PropertiesService.getScriptProperties().getProperty("PLANILHA_ID");
  const planilha = SpreadsheetApp.openById(idPlanilha_(valor));
  console.log("Planilha acessível: " + planilha.getName());
}

function validaChave_(value) {
  return typeof value === "string" && CHAVE_VALIDA.test(value);
}

function chaveConfere_(input, expected) {
  if (!validaChave_(input)) return false;
  const algorithm = Utilities.DigestAlgorithm.SHA_256;
  const supplied = Utilities.computeDigest(algorithm, input, Utilities.Charset.UTF_8);
  const required = Utilities.computeDigest(algorithm, expected, Utilities.Charset.UTF_8);
  let difference = 0;
  for (let index = 0; index < required.length; index++) difference |= supplied[index] ^ required[index];
  return difference === 0;
}

function objeto_(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

function texto_(value, max) {
  return typeof value === "string" && value.length <= max;
}

function precoValido_(value) {
  return value == null || texto_(value, 250);
}

function idValido_(value) {
  return typeof value === "string" && ID_VALIDO.test(value);
}

function itemValido_(item) {
  if (!objeto_(item) || !idValido_(item.id) || !Object.prototype.hasOwnProperty.call(LARGURAS, item.t)) return false;
  return texto_(item.n, 100) && item.n.trim() && texto_(item.d, 4000)
    && GRUPOS[item.t].includes(item.g) && Array.isArray(item.c) && item.c.length === LARGURAS[item.t]
    && item.c.every(value => texto_(value, 250)) && typeof item.unavailable === "boolean"
    && precoValido_(item.price);
}

function alteracaoValida_(key, change) {
  let fields;
  try { fields = JSON.parse(key); } catch (error) { return false; }
  if (!Array.isArray(fields) || fields.length !== 2 || fields.some(field => typeof field !== "string")) return false;
  const width = REGISTROS[JSON.stringify(fields)];
  return Number.isInteger(width) && objeto_(change) && typeof change.unavailable === "boolean"
    && precoValido_(change.price) && objeto_(change.prices)
    && Object.entries(change.prices).every(([index, value]) => /^(0|[1-9]\d*)$/.test(index) && Number(index) < width && texto_(value, 250));
}

function presetValido_(preset) {
  return objeto_(preset) && idValido_(preset.id) && texto_(preset.name, 80) && preset.name.trim()
    && Array.isArray(preset.items) && preset.items.every(itemValido_)
    && new Set(preset.items.map(item => item.id)).size === preset.items.length
    && objeto_(preset.changes) && Object.entries(preset.changes).every(([key, change]) => alteracaoValida_(key, change));
}
