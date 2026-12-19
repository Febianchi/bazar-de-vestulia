// Cliente da API de presets do Google Apps Script (apps_script/Bazar.js). Só entra em ação
// quando o config.js traz o link /exec da implantação; sem ele, o site segue sem presets.
//
// O Apps Script não responde à verificação prévia (preflight) do CORS. Por isso, toda chamada
// é uma requisição simples: GET, ou POST com o corpo em texto puro e sem cabeçalhos próprios.
(() => {
  const api = globalThis.vestuliaConfig?.presetsApi;
  if (!api || globalThis.vestuliaHost) return;

  async function chamar(acao, dados = null) {
    let resposta;
    try {
      if (dados) {
        resposta = await fetch(api, { method: "POST", body: JSON.stringify({ acao, ...dados }) });
      } else {
        const url = new URL(api);
        url.searchParams.set("acao", acao);
        resposta = await fetch(url, { cache: "no-store" });
      }
    } catch {
      throw new Error("Não foi possível falar com o Apps Script. Tente novamente.");
    }
    if (!resposta.ok) throw new Error("O Apps Script não respondeu. Tente novamente.");
    const resultado = await resposta.json();
    if (resultado?.ok !== true) throw new Error(resultado?.erro || "O Apps Script recusou o pedido.");
    return resultado.valor;
  }

  function masterAccess() {
    const button = document.getElementById("acesso-mestre");
    const dialog = document.getElementById("dialogo-mestre");
    const form = document.getElementById("form-mestre");
    const status = document.getElementById("mestre-status");
    const submit = form.querySelector('[type="submit"]');
    let credential = "";
    let validating = null;

    function updateRole(key) {
      credential = key;
      button.textContent = key ? "Sair do modo mestre" : "Entrar como mestre";
      document.dispatchEvent(new Event("papel-alterado"));
    }

    button.hidden = false;
    button.addEventListener("click", () => {
      if (credential) {
        updateRole("");
      } else {
        dialog.showModal();
      }
    });
    form.querySelector("[data-close]").addEventListener("click", () => dialog.close());
    dialog.addEventListener("close", () => {
      validating = null;
      submit.disabled = false;
      status.hidden = true;
      form.reset();
    });
    form.addEventListener("submit", async event => {
      event.preventDefault();
      if (validating || !dialog.open) return;
      const key = form.elements.chave.value.trim();
      const attempt = chamar("entrar", { chave: key });
      validating = attempt;
      submit.disabled = true;
      status.hidden = true;
      try {
        if (await attempt !== true) throw new Error("Chave do mestre inválida.");
        if (validating !== attempt || !dialog.open) return;
        updateRole(key);
        dialog.close();
      } catch (error) {
        if (validating !== attempt || !dialog.open) return;
        status.textContent = error?.message || "Não foi possível validar a chave. Tente novamente.";
        status.hidden = false;
      } finally {
        if (validating === attempt) {
          validating = null;
          submit.disabled = false;
        }
      }
    });

    return {
      get master() { return Boolean(credential); },
      publishPreset: preset => chamar("publicar", { chave: credential, preset }),
      unpublishPreset: id => chamar("despublicar", { chave: credential, id }),
    };
  }

  globalThis.vestuliaHost = Object.assign(masterAccess(), {
    listPresets: () => chamar("presets"),
  });
})();
