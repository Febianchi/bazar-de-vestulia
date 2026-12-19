function configurePresets(tables, { baseRecords, formatCurrency, currentPanel, emporiumOpen, onChange }) {
  const storageKey = "bazar-vestulia-presets-v1";
  const host = globalThis.vestuliaHost;
  const api = "api/presets";
  const publishedKey = id => `publicado:${id}`;
  const role = document.getElementById("papel");
  const bar = document.getElementById("presets");
  const selected = document.getElementById("preset-ativo");
  const newPreset = document.getElementById("novo-preset");
  const newItem = document.getElementById("novo-item");
  const compareButton = document.getElementById("ver-diferencas");
  const renameButton = document.getElementById("renomear-preset");
  const unpublishButton = document.getElementById("despublicar-preset");
  const deleteButton = document.getElementById("excluir-preset");
  const publishButton = document.getElementById("publicar-preset");
  const publishHelp = document.getElementById("publicar-ajuda");
  const status = document.getElementById("preset-status");
  const presetDialog = document.getElementById("dialogo-preset");
  const presetForm = document.getElementById("form-preset");
  const compareDialog = document.getElementById("dialogo-diferencas");
  const removeDialog = document.getElementById("dialogo-remover");
  const removeForm = document.getElementById("form-remover");
  const removeStatus = document.getElementById("remover-status");
  const submitRemoval = removeForm.querySelector("[type=submit]");
  const cancelRemoval = removeForm.querySelector("[data-close]");
  const itemDialog = document.getElementById("dialogo-item");
  const itemForm = document.getElementById("form-item");
  const publishDialog = document.getElementById("dialogo-publicar");
  const publishForm = document.getElementById("form-publicar");
  const publishStatus = document.getElementById("publicar-status");
  const submitPublication = publishForm.querySelector("[type=submit]");
  const cancelPublication = publishForm.querySelector("[data-close]");
  const publicationKey = publishForm.elements.chave;
  role.hidden = true;
  publicationKey.disabled = Boolean(host);
  publicationKey.closest("label").hidden = Boolean(host);
  const customFields = document.getElementById("item-custom");
  const groupField = document.getElementById("grupo-campo");
  const itemFields = document.getElementById("item-campos");
  const descriptionField = document.getElementById("item-descricao");
  const presetName = presetForm.elements.nome;
  const itemName = itemForm.elements.nome;
  const categorySelect = itemForm.elements.tabela;
  const groupSelect = itemForm.elements.grupo;
  const available = itemForm.elements.disponivel;
  const description = itemForm.elements.descricao;
  const schemas = new Map(tables.map(table => {
    const id = table.dataset.t;
    const section = table.closest(".sec");
    const columns = Array.from(table.tHead.rows[0].cells).slice(1, -1).map((cell, index) => {
      const label = (cell.querySelector(".lg") || cell).textContent.trim();
      return { index, label, price: label === "Preço" || id === "materiais" };
    });
    const groups = (table.dataset.g || "").split("|").filter(Boolean);
    return [id, {
      id,
      label: table.dataset.c === "Encantos" ? groups[0] : table.dataset.c || section.querySelector("h2").textContent,
      panel: table.closest(".panel").id,
      groups,
      columns,
      extraPrice: columns.some(column => column.price) ? null : { index: columns.length, label: "Preço", price: true },
    }];
  }));
  let state = load() || { role: "jogador", active: "", presets: [] };
  // Sem Apps Script nem servidor.py, como no GitHub Pages, o catálogo funciona sem presets.
  let presetBackend = Boolean(host);
  let sessionOnly = false;
  let editing = null;
  let dialogPresetId = "";
  let inputs = [];
  const published = new Map();
  let publishingEnabled = false;
  let publicationChecked = false;
  let listingFailed = false;
  let presetToPublish = null;
  let renameId = "";
  let removal = null;

  function isPreset(preset) {
    return typeof preset?.id === "string" && typeof preset.name === "string"
      && Array.isArray(preset.items) && preset.changes && typeof preset.changes === "object";
  }

  function load() {
    try {
      const saved = JSON.parse(localStorage.getItem(storageKey));
      if (!Array.isArray(saved?.presets)) return null;
      const presets = saved.presets.filter(isPreset);
      return {
        role: saved.role === "mestre" ? "mestre" : "jogador",
        active: typeof saved.active === "string" ? saved.active : "",
        presets,
      };
    } catch {
      return null;
    }
  }

  const local = () => state.presets.find(preset => preset.id === state.active);
  const isMaster = (current = state) => host ? host.master === true : presetBackend && current.role === "mestre";
  const canEdit = () => isMaster() && Boolean(local());
  const showDrafts = () => host ? isMaster() : presetBackend;
  const selection = () => !isMaster() && published.has(publishedKey(state.active)) ? publishedKey(state.active) : state.active;
  const active = () => published.get(selection()) || (showDrafts() ? local() : null);
  const selectedPublication = () => published.get(selection()) || published.get(publishedKey(state.active));
  const isUnpublished = id => publicationChecked && !published.has(publishedKey(id));
  const recordKey = record => JSON.stringify([record.t, record.n]);
  const newId = () => Array.from(crypto.getRandomValues(new Uint32Array(4)), n => n.toString(36)).join("-");

  function updateControls() {
    role.value = isMaster() ? "mestre" : "jogador";
    const drafts = showDrafts() ? state.presets : [];
    bar.hidden = currentPanel() === "mapa" || (!isMaster() && !drafts.length && !published.size && !listingFailed);
    selected.replaceChildren(new Option("Catálogo original", ""));
    const groups = [
      ["Publicados para a mesa", [...published].map(([key, preset]) => new Option(preset.name, key))],
      ["Neste navegador", drafts.filter(preset => isMaster() || !published.has(publishedKey(preset.id)))
        .map(preset => new Option(preset.name, preset.id))],
    ];
    for (const [label, options] of groups) {
      if (!options.length) continue;
      const group = document.createElement("optgroup");
      group.label = label;
      group.append(...options.sort((a, b) => a.text.localeCompare(b.text, "pt-BR")));
      selected.append(group);
    }
    selected.value = active() ? selection() : "";
    const hasDraft = canEdit();
    const catalogReady = baseRecords().length > 0;
    newPreset.hidden = !isMaster();
    newItem.hidden = !hasDraft;
    compareButton.hidden = !published.has(selection());
    compareButton.disabled = !catalogReady;
    renameButton.hidden = deleteButton.hidden = !hasDraft || !isUnpublished(state.active);
    unpublishButton.hidden = !isMaster() || !publishingEnabled || !selectedPublication();
    publishButton.hidden = !isMaster() || (!host && (!hasDraft || !publishingEnabled));
    publishButton.disabled = !hasDraft || !publishingEnabled || !catalogReady;
    publishButton.textContent = published.has(publishedKey(state.active)) ? "Republicar para a mesa" : "Publicar para a mesa";
    publishHelp.hidden = !host || publishButton.hidden || !publishButton.disabled;
    if (publishHelp.hidden) {
      publishHelp.textContent = "";
    } else {
      if (listingFailed) {
        publishHelp.textContent = "Confira o PLANILHA_ID e o acesso à planilha na conta que implantou o Bazar.";
      } else if (!hasDraft) {
        publishHelp.textContent = "Crie ou selecione um rascunho para publicar.";
      } else if (!catalogReady) {
        publishHelp.textContent = "Aguarde o catálogo original carregar.";
      } else {
        publishHelp.textContent = "Conectando à planilha de presets…";
      }
    }
  }

  async function loadPublished() {
    try {
      const data = await (host ? host.listPresets() : loadFromServer());
      for (const preset of (data?.presets || []).filter(isPreset)) published.set(publishedKey(preset.id), preset);
      publishingEnabled = data?.publishing === true;
      publicationChecked = true;
    } catch {
      listingFailed = true;
      status.textContent = "Os presets publicados estão temporariamente indisponíveis.";
    }
    role.hidden = Boolean(host) || !presetBackend;
    updateControls();
    onChange();
  }

  // Só o servidor.py responde a api/presets com JSON, inclusive nos erros. Sem ele, como no
  // GitHub Pages, a resposta é null e o catálogo segue sem presets.
  async function loadFromServer() {
    let response;
    try {
      response = await fetch(api, { cache: "no-store" });
    } catch {
      return null;
    }
    if (!response.headers.get("Content-Type")?.startsWith("application/json")) return null;
    presetBackend = true;
    if (!response.ok) throw new Error();
    return response.json();
  }

  async function writeToServer(method, key, payload) {
    const response = await fetch(api, {
      method,
      headers: { "Content-Type": "application/json", Authorization: `Bearer ${key}` },
      body: JSON.stringify(payload),
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Tente novamente.");
    return data;
  }

  function change(edit, message = "") {
    if (!sessionOnly) state = load() || state;
    if (edit(state) === false) {
      updateControls();
      onChange();
      return false;
    }
    try {
      localStorage.setItem(storageKey, JSON.stringify(state));
      sessionOnly = false;
      status.textContent = message;
    } catch {
      sessionOnly = true;
      status.textContent = "O navegador não salvou as mudanças. Elas valem nesta sessão.";
    }
    updateControls();
    onChange();
    return true;
  }

  function records(base, preset = active()) {
    if (!preset) return base;
    const customized = base.map(record => {
      const key = recordKey(record);
      const override = preset.changes[key];
      return {
        ...record,
        key,
        baseCells: record.c,
        unavailable: override?.unavailable === true,
        price: typeof override?.price === "string" ? override.price : "",
        c: record.c.map((value, index) => {
          const replacement = override?.prices?.[index];
          return typeof replacement === "string" ? replacement : value;
        }),
      };
    });
    for (const item of preset.items) {
      const schema = schemas.get(item?.t);
      if (!schema || typeof item.id !== "string" || typeof item.n !== "string" || typeof item.d !== "string"
          || !Array.isArray(item.c) || item.c.length !== schema.columns.length
          || item.c.some(value => typeof value !== "string")
          || (schema.groups.length ? !schema.groups.includes(item.g) : item.g !== "")) continue;
      customized.push({ ...item, s: [], custom: true, price: typeof item.price === "string" ? item.price : "" });
    }
    return customized;
  }

  function renderDifferences(container, preset) {
    const list = document.createElement("ul");
    const fieldLabel = column => column.price && column.label !== "Preço" ? `Preço (${column.label})` : column.label;
    for (const record of records(baseRecords(), preset)) {
      const schema = schemas.get(record.t);
      const details = [];
      if (record.custom) {
        details.push(record.unavailable ? "Item adicionado, indisponível no preset." : "Item adicionado.");
        for (const column of schema.columns) {
          const value = record.c[column.index];
          if (value && value !== "—") details.push(`${column.label}: ${formatCurrency(value)}`);
        }
        if (record.price) details.push(`Preço: ${formatCurrency(record.price)}`);
        if (record.d && !record.c.includes(record.d)) details.push(record.d);
      } else {
        if (record.unavailable) details.push("Disponibilidade: disponível → indisponível.");
        for (const column of schema.columns) {
          const original = formatCurrency(record.baseCells[column.index]);
          const changed = formatCurrency(record.c[column.index]);
          if (changed !== original) details.push(`${fieldLabel(column)}: ${original} → ${changed}`);
        }
        if (record.price && record.price !== "—") details.push(`Preço: — → ${formatCurrency(record.price)}`);
      }
      if (!details.length) continue;

      const item = document.createElement("li");
      const name = document.createElement("strong");
      name.textContent = formatCurrency(record.n);
      const category = document.createElement("small");
      category.textContent = [...new Set([schema.label, record.g].filter(Boolean))].join(" · ");
      const changes = document.createElement("ul");
      for (const detail of details) {
        const line = document.createElement("li");
        line.textContent = detail;
        changes.append(line);
      }
      item.append(name, category, changes);
      list.append(item);
    }
    container.replaceChildren(list.childElementCount ? list : "Nenhuma diferença em relação ao catálogo original.");
    container.scrollTop = 0;
  }

  function priceText(input) {
    const text = formatCurrency(input.trim());
    if (text === "—" || text === "-") return "—";
    const match = /^(\+)?(?:(P\$|Tr\$|C\$)\s*)?(\d+(?:\.\d{3})*(?:,\d+)?)(\s+por km)?$/i.exec(text);
    if (!match) return null;
    const [, plus = "", symbol = "P$", amount, unit = ""] = match;
    return plus + symbol[0].toUpperCase() + symbol.slice(1).toLowerCase() + " " + amount + unit.toLowerCase();
  }

  function renderFields(schema, record) {
    const custom = !record || record.custom;
    groupField.hidden = !custom || !schema.groups.length;
    groupSelect.disabled = groupField.hidden;
    groupSelect.replaceChildren(...schema.groups.map(group => new Option(group, group)));
    if (record?.g && schema.groups.includes(record.g)) groupSelect.value = record.g;

    const columns = custom ? schema.columns : schema.columns.filter(column => column.price);
    const fields = schema.extraPrice ? [...columns, schema.extraPrice] : columns;
    inputs = fields.map(column => {
      const label = document.createElement("label");
      label.textContent = column.price && column.label !== "Preço" ? "Preço · " + column.label : column.label;
      const input = document.createElement("input");
      const previous = (column === schema.extraPrice ? record?.price : record?.c[column.index]) || "";
      input.value = previous;
      input.maxLength = 250;
      if (column.price) input.placeholder = "P$ 10";
      input.addEventListener("input", () => input.setCustomValidity(""));
      label.append(input);
      return { column, input, label, previous };
    });
    itemFields.replaceChildren(...inputs.map(field => field.label));
    itemFields.hidden = !inputs.length;
  }

  function edit(record = null) {
    if (!canEdit()) return;
    editing = record;
    dialogPresetId = active().id;
    itemForm.reset();
    const custom = !record || record.custom;
    customFields.hidden = descriptionField.hidden = !custom;
    itemName.disabled = description.disabled = categorySelect.disabled = !custom;
    itemName.required = custom;
    itemName.setCustomValidity("");
    available.checked = !record?.unavailable;
    itemName.value = record?.n || "";
    description.value = record?.d || "";

    const choices = [...schemas.values()].filter(schema => schema.panel !== "emporio" || emporiumOpen());
    categorySelect.replaceChildren(...choices.map(schema => new Option(schema.label, schema.id)));
    categorySelect.value = record?.t || choices.find(schema => schema.panel === currentPanel())?.id || choices[0].id;
    renderFields(schemas.get(categorySelect.value), record);
    document.getElementById("titulo-item").textContent = record ? `Editar ${record.n}` : "Adicionar item";
    itemDialog.showModal();
    (custom ? itemName : available).focus();
  }

  role.addEventListener("change", () => {
    if (host) return;
    const value = role.value;
    change(current => { current.role = value; });
  });
  if (host) {
    document.addEventListener("papel-alterado", () => {
      if (!listingFailed) status.textContent = "";
      updateControls();
      onChange();
    });
  }
  selected.addEventListener("change", () => {
    const value = selected.value;
    change(current => { current.active = value; });
  });
  function openPresetForm(preset = null) {
    renameId = preset?.id || "";
    presetForm.reset();
    presetName.setCustomValidity("");
    presetName.value = preset?.name || "";
    document.getElementById("titulo-preset").textContent = preset ? "Renomear preset" : "Novo preset";
    presetForm.querySelector("[type=submit]").textContent = preset ? "Salvar nome" : "Criar preset";
    presetDialog.showModal();
  }

  newPreset.addEventListener("click", () => {
    if (isMaster()) openPresetForm();
  });
  renameButton.addEventListener("click", () => {
    if (canEdit() && isUnpublished(state.active)) openPresetForm(local());
  });
  presetName.addEventListener("input", () => presetName.setCustomValidity(""));
  presetForm.addEventListener("submit", event => {
    event.preventDefault();
    const name = presetName.value.trim();
    const saved = change(current => {
      if (!isMaster(current)) return false;
      const draft = current.presets.find(preset => preset.id === renameId);
      if (renameId && (!draft || current.active !== renameId || !isUnpublished(renameId))) {
        presetDialog.close();
        status.textContent = "O rascunho mudou. Selecione o preset novamente.";
        return false;
      }
      if (!name || current.presets.some(preset => preset.id !== renameId
        && preset.name.toLocaleLowerCase("pt-BR") === name.toLocaleLowerCase("pt-BR"))) {
        presetName.setCustomValidity(name ? "Já existe um preset com esse nome." : "Informe um nome.");
        presetName.reportValidity();
        return false;
      }
      if (draft) {
        draft.name = name;
      } else {
        const id = newId();
        current.presets.push({ id, name, changes: {}, items: [] });
        current.active = id;
      }
    }, renameId ? "Nome do preset atualizado." : "Preset criado.");
    if (saved) presetDialog.close();
  });

  newItem.addEventListener("click", () => edit());
  publishButton.addEventListener("click", () => {
    if (!canEdit() || publishButton.disabled) return;
    const preset = local();
    presetToPublish = JSON.stringify(preset);
    publishForm.reset();
    publishStatus.hidden = true;
    document.getElementById("titulo-publicar").textContent = `Publicar ${preset.name}`;
    renderDifferences(document.getElementById("publicar-diferencas"), preset);
    publishDialog.showModal();
  });
  publishForm.addEventListener("submit", async event => {
    event.preventDefault();
    if (submitPublication.disabled || !publishDialog.open) return;
    const current = sessionOnly ? state : load() || state;
    const preset = current.presets.find(entry => entry.id === current.active);
    if (!isMaster(current) || !preset || JSON.stringify(preset) !== presetToPublish) {
      publishStatus.textContent = "O preset mudou. Abra a publicação novamente para revisar as diferenças.";
      publishStatus.hidden = false;
      return;
    }
    submitPublication.disabled = cancelPublication.disabled = true;
    publishStatus.hidden = true;
    try {
      const data = await (host ? host.publishPreset(preset) : writeToServer("POST", publicationKey.value, preset));
      if (!isPreset(data.preset)) throw new Error("Tente novamente.");
      published.set(publishedKey(data.preset.id), data.preset);
      updateControls();
      onChange();
      publishDialog.close();
      status.textContent = "Preset publicado para a mesa.";
    } catch (error) {
      publishStatus.textContent = "Não foi possível publicar. " + (error instanceof TypeError ? "Verifique a conexão e tente novamente." : error.message);
      publishStatus.hidden = false;
    } finally {
      submitPublication.disabled = cancelPublication.disabled = false;
    }
  });
  publishDialog.addEventListener("cancel", event => {
    if (submitPublication.disabled) event.preventDefault();
  });
  publishDialog.addEventListener("close", () => publishForm.reset());

  compareButton.addEventListener("click", () => {
    const preset = published.get(selection());
    if (!preset || compareButton.disabled) return;
    document.getElementById("titulo-diferencas").textContent = `Diferenças de ${preset.name}`;
    renderDifferences(document.getElementById("lista-diferencas"), preset);
    compareDialog.showModal();
  });

  function confirmRemoval(preset, unpublish) {
    removal = { preset, unpublish };
    removeForm.reset();
    const key = removeForm.elements.chave;
    key.disabled = Boolean(host) || !unpublish;
    key.closest("label").hidden = key.disabled;
    removeStatus.hidden = true;
    document.getElementById("titulo-remover").textContent = `${unpublish ? "Despublicar" : "Excluir"} ${preset.name}`;
    document.getElementById("remover-aviso").textContent = unpublish
      ? "O preset sairá da lista da mesa e ficará disponível para edição como rascunho."
      : "O rascunho será excluído deste navegador. Essa ação é permanente.";
    submitRemoval.textContent = unpublish ? "Despublicar" : "Excluir rascunho";
    removeDialog.showModal();
  }

  unpublishButton.addEventListener("click", () => {
    const preset = selectedPublication();
    if (isMaster() && publishingEnabled && preset) confirmRemoval(preset, true);
  });
  deleteButton.addEventListener("click", () => {
    if (canEdit() && isUnpublished(state.active)) confirmRemoval(local(), false);
  });

  removeForm.addEventListener("submit", async event => {
    event.preventDefault();
    if (!removeDialog.open || submitRemoval.disabled || !removal) return;
    const { preset, unpublish } = removal;
    const { id } = preset;
    const publicId = publishedKey(id);
    const current = sessionOnly ? state : load() || state;
    const selectedId = current.active === id || (unpublish && current.active === publicId);
    const draft = current.presets.find(entry => entry.id === id);
    const stillRemovable = unpublish ? published.has(publicId)
      : isUnpublished(id) && JSON.stringify(draft) === JSON.stringify(preset);
    if (!isMaster(current) || !selectedId || !stillRemovable) {
      removeStatus.textContent = "O preset ativo mudou. Selecione o preset novamente.";
      removeStatus.hidden = false;
      return;
    }
    if (!unpublish) {
      change(next => {
        next.presets = next.presets.filter(draft => draft.id !== id);
        next.active = "";
      }, "Rascunho excluído.");
      removeDialog.close();
      selected.focus();
      return;
    }

    submitRemoval.disabled = cancelRemoval.disabled = true;
    removeStatus.hidden = true;
    try {
      const data = await (host ? host.unpublishPreset(id) : writeToServer("DELETE", removeForm.elements.chave.value, { id }));
      if (data.id !== id) throw new Error("Tente novamente.");
      published.delete(publicId);
      change(next => {
        const latest = isPreset(data.preset) && data.preset.id === id ? data.preset : preset;
        if (!next.presets.some(draft => draft.id === id)) next.presets.push(latest);
        if (next.active === publicId) next.active = id;
      }, "Preset despublicado. O rascunho está disponível para edição.");
      removeDialog.close();
      selected.focus();
    } catch (error) {
      removeStatus.textContent = "Não foi possível despublicar. " + (error.message || "Tente novamente.");
      removeStatus.hidden = false;
    } finally {
      submitRemoval.disabled = cancelRemoval.disabled = false;
    }
  });
  removeDialog.addEventListener("cancel", event => {
    if (submitRemoval.disabled) event.preventDefault();
  });
  removeDialog.addEventListener("close", () => removeForm.reset());

  categorySelect.addEventListener("change", () => renderFields(schemas.get(categorySelect.value)));
  itemName.addEventListener("input", () => itemName.setCustomValidity(""));
  itemForm.addEventListener("submit", event => {
    event.preventDefault();
    const custom = !editing || editing.custom;
    const name = itemName.value.trim();
    if (custom && !name) {
      itemName.setCustomValidity("Informe o nome do item.");
      itemName.reportValidity();
      return;
    }
    const schema = schemas.get(categorySelect.value);
    const values = {};
    let price = "";
    for (const { column, input, previous } of inputs) {
      const text = input.value.trim() || (column === schema.extraPrice ? "" : "—");
      const value = column.price && text && text !== previous ? priceText(text) : text;
      if (value === null) {
        input.setCustomValidity("Digite um preço como P$ 10 ou use —.");
        input.reportValidity();
        return;
      }
      if (column === schema.extraPrice) price = value;
      else values[column.index] = value;
    }
    const unavailable = !available.checked;
    const saved = change(current => {
      const preset = current.presets.find(entry => entry.id === dialogPresetId);
      if (!isMaster(current) || current.active !== dialogPresetId || !preset) {
        status.textContent = "O preset ativo mudou. Abra o item novamente.";
        itemDialog.close();
        return false;
      }
      if (custom) {
        const effect = schema.columns.find(column => column.label === "Efeito");
        const summary = values[effect?.index];
        const item = {
          id: editing?.id || newId(),
          t: schema.id,
          g: groupSelect.value,
          n: name,
          d: description.value.trim() || (summary && summary !== "—" ? summary : "Item adicionado pelo mestre."),
          c: Object.values(values),
          unavailable,
          price,
        };
        const index = preset.items.findIndex(existing => existing.id === item.id);
        if (index === -1) preset.items.push(item);
        else preset.items[index] = item;
      } else {
        const prices = Object.fromEntries(Object.entries(values).filter(([index, value]) =>
          value !== formatCurrency(editing.baseCells[index])
        ));
        if (unavailable || price || Object.keys(prices).length) preset.changes[editing.key] = { prices, unavailable, price };
        else delete preset.changes[editing.key];
      }
    }, "Item salvo.");
    if (saved) itemDialog.close();
  });

  for (const dialog of [presetDialog, itemDialog, publishDialog, removeDialog]) {
    dialog.querySelector("[data-close]").addEventListener("click", () => dialog.close());
  }
  addEventListener("storage", event => {
    if (event.key !== storageKey || sessionOnly) return;
    state = load() || { role: "jogador", active: "", presets: [] };
    updateControls();
    onChange();
  });
  updateControls();
  loadPublished();
  return { records, edit, canEdit, updateControls };
}
