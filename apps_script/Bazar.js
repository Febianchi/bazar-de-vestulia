const ABA_PRESETS = "Presets publicados";
const MAX_PRESETS = 100;
const MAX_BYTES = 256 * 1024;
const TAMANHO_CELULA = 40000;
const CELULAS = Math.ceil(Math.ceil(MAX_BYTES / 3) * 4 / TAMANHO_CELULA);
const ID_VALIDO = /^[a-z0-9-]{1,80}$/;
const CHAVE_VALIDA = /^[A-Za-z0-9_-]{7,256}$/;
const MINIMO_CHAVE_MESTRE = 20;

function doGet() {
  return HtmlService.createHtmlOutputFromFile("Acesso")
    .setTitle("Bazar de Vestulia")
    .addMetaTag("viewport", "width=device-width, initial-scale=1");
}

function carregarBazar(codigo) {
  const acesso = autorizarAcesso_(codigo);
  const data = Utilities.base64Decode(lerFragmentos_(PACOTE));
  const pacote = JSON.parse(Utilities.ungzip(Utilities.newBlob(data, "application/gzip")).getDataAsString("UTF-8"));
  pacote.master = acesso.mestre;
  pacote.url = ScriptApp.getService().getUrl();
  return pacote;
}

function carregarParteMapa(codigo, parte) {
  autorizarAcesso_(codigo);
  if (!Number.isInteger(parte) || parte < 0 || parte >= MAPA.length) throw new Error("Parte do mapa inválida.");
  return lerFragmentos_(MAPA[parte]);
}

function listarPresets(codigo) {
  const { config } = autorizarAcesso_(codigo);
  const sheet = abrirPlanilha_(config.PLANILHA_ID).getSheetByName(ABA_PRESETS);
  if (!sheet || sheet.getLastRow() < 2) return { publishing: true, presets: [] };
  const rows = sheet.getRange(2, 1, sheet.getLastRow() - 1, CELULAS + 1).getValues();
  const presets = rows.filter(row => String(row[0]).startsWith("preset:")).map(lerPresetPublicado_);
  return { publishing: true, presets };
}

function lerPresetPublicado_(row) {
  const data = row.slice(1).map(value => String(value).slice(1)).join("");
  return JSON.parse(Utilities.newBlob(Utilities.base64Decode(data)).getDataAsString("UTF-8"));
}

function publicarPreset(codigo, preset) {
  const { config, mestre } = autorizarAcesso_(codigo);
  if (!mestre) throw new Error("A chave do mestre é necessária para publicar.");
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

function despublicarPreset(codigo, id) {
  const { config, mestre } = autorizarAcesso_(codigo);
  if (!mestre) throw new Error("A chave do mestre é necessária para despublicar.");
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

function lerFragmentos_(parts) {
  return parts.map(read => read()).join("");
}

function autorizarAcesso_(codigo) {
  const config = PropertiesService.getScriptProperties().getProperties();
  if (!config.PLANILHA_ID || !validaChave_(config.CODIGO_MESA) || !validaChave_(config.CHAVE_MESTRE)
      || config.CHAVE_MESTRE.length < MINIMO_CHAVE_MESTRE
      || config.CODIGO_MESA === config.CHAVE_MESTRE) {
    throw new Error("O mestre ainda precisa configurar o Bazar.");
  }
  if (chaveConfere_(codigo, config.CHAVE_MESTRE)) return { config, mestre: true };
  if (chaveConfere_(codigo, config.CODIGO_MESA)) return { config, mestre: false };
  throw new Error("Código de acesso inválido.");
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
