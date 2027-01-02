const BK={LB:["Básico","Tormenta20 — Livro Básico"],HA:["Heróis","Heróis de Arton"],DA:["Deuses","Deuses de Arton"],AM:["Ameaças","Ameaças de Arton"],AT:["Atlas","Atlas de Arton"],BE:["Bestiário","Bestiário de Arton"]};
const TAG={"Arremesso":"Arremessável"};
const CURRENCIES = {
  T: { symbol: "P$", names: ["punho", "punhos"] },
  TO: { symbol: "Tr$", names: ["trono", "tronos"] },
  TC: { symbol: "C$", names: ["coroa", "coroas"] },
};
const metalCurrency = { prata: "T", ouro: "TO", cobre: "TC" };
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const norm=s=>String(s).normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase();
const root = document.documentElement;
const themeButton = $("#tema");
const systemTheme = matchMedia("(prefers-color-scheme: dark)");
const tip=$("#tip"),q=$("#q"),qd=$("#qd"),cnt=$("#cnt"),none=$("#none"),tables=$$("table[data-t]"),secs=$$("main .sec"),books=new Set(Object.keys(BK));
const tabs = $$(".districts [role=tab]");
const panels = $$(".panel");
const bar = $(".bar");
const map = $("#mapa");
const emporium = $("#emporio");
const emporiumEntry = $("#entrada-emporio");
const toolbar = $(".ctl");
const categoryNav = $(".toc");
const categories = new Map(secs.map(section => [section.id, $(`.toc a[href="#${section.id}"]`)]));
const searchLabels = {
  bazar: "Buscar equipamento, poção, efeito ou perícia",
  cidade: "Buscar serviço, melhoria ou material",
  emporio: "Buscar item mágico, encanto ou efeito",
};
const returnLabels = {
  mapa: "Voltar para o mapa",
  bazar: "Voltar para o Bazar",
  cidade: "Voltar para a Cidade",
};
let activePanel = panels[0];
let emporiumOrigin = panels[0];
let emporiumDiscovered = false;
let loaded = false;
let sourceRecords = [];
let R=[],cur=null,lastPT="mouse",timer=0;
const presets = configurePresets(tables, {
  baseRecords: () => sourceRecords,
  formatCurrency: translateCurrency,
  currentPanel: () => activePanel.id,
  emporiumOpen: () => emporiumDiscovered,
  onChange: renderCatalog,
});

function translateCurrency(text) {
  return text
    .replace(/(?<!\p{L})(TO|TC|T)\$|(\d\s*)(TO|TC)(?![\p{L}$])/giu, (_, marked, amount, bare) =>
      (amount || "") + CURRENCIES[(marked || bare).toUpperCase()].symbol
    )
    .replace(/(?<!\p{L})tibar(es)?(?:\s+de\s+(prata|ouro|cobre))?(?!\p{L})/giu, (match, plural, metal) => {
      const currency = CURRENCIES[metalCurrency[metal?.toLowerCase()] || "T"];
      const name = currency.names[plural ? 1 : 0];
      if (match === match.toUpperCase()) return name.toUpperCase();
      return match[0] === "T" ? name[0].toUpperCase() + name.slice(1) : name;
    });
}

// Os valores de referência no HTML usam as mesmas siglas dos dados do catálogo.
const referenceText = document.createTreeWalker($("main"), NodeFilter.SHOW_TEXT);
while (referenceText.nextNode()) {
  const node = referenceText.currentNode;
  const translated = translateCurrency(node.data);
  if (translated !== node.data) node.data = translated;
}

function updateThemeButton() {
  const dark = root.dataset.theme ? root.dataset.theme === "dark" : systemTheme.matches;
  themeButton.setAttribute("aria-pressed", dark);
  themeButton.title = dark ? "Ativar modo claro" : "Ativar modo escuro";
}

themeButton.addEventListener("click", () => {
  const nextTheme = themeButton.getAttribute("aria-pressed") === "true" ? "light" : "dark";
  root.dataset.theme = nextTheme;
  try { localStorage.setItem("bazar-vestulia-tema", nextTheme); } catch {}
  updateThemeButton();
});
systemTheme.addEventListener("change", updateThemeButton);
updateThemeButton();

// O filtro salvo guarda os livros ligados (b) e os que havia no catálogo (l). Assim, um livro que
// entrou depois começa ligado. Sem a lista, o filtro é de quando havia só os quatro primeiros.
try {
  const saved = JSON.parse(localStorage.getItem("bazar-vestulia") || "null");
  if (Array.isArray(saved?.b)) {
    for (const book of saved.l || ["LB", "HA", "DA", "AM"]) if (!saved.b.includes(book)) books.delete(book);
    qd.checked = saved.d !== false;
  }
} catch {}

const abbr=v=>v.replace(/corte/gi,"C").replace(/impacto/gi,"I").replace(/perfuração/gi,"P");
const badges=s=>s.map(([b,p])=>`<span class="b ${b}" title="${esc(BK[b][1])}, p. ${p}"><span class="bl">${BK[b][0]}</span><span class="bs">${b}</span> ${p}</span>`).join("");

// Ordenação por coluna. O cabeçalho de cada coluna ordenável vira um botão: o primeiro clique
// ordena do menor para o maior, o segundo inverte e o terceiro volta à ordem do catálogo. Só os
// itens de cada bloco mudam de lugar; os blocos (como Itens Menores, Médios e Maiores) e as
// tabelas ficam onde estão. Empates seguem a ordem dos livros e, no mesmo livro, o nome.
const SORTABLE = {
  "Preço": "price",
  "Dano": "damage",
  "Crítico": "critical",
  "Alcance": "range",
  "Tipo": "text",
  "Usada em": "text",
  "Espaços": "number",
  "Bônus na Defesa": "number",
  "Penalidade de Armadura": "penalty",
};
const RANGES = { curto: 1, medio: 2, longo: 3 };
const BOOK_ORDER = Object.keys(BK);
const SORT_ICON = '<svg class="sort-icon" viewBox="0 0 8 13" aria-hidden="true" focusable="false"><path class="sort-up" d="M4 0l4 5H0z"/><path class="sort-down" d="M0 8h8l-4 5z"/></svg>';
const sortOrder = new Map();
const firstOption = text => text.split(" · ")[0];
const columnLabel = cell => (cell.querySelector(".lg") || cell).textContent.trim();
// Cada função dá o valor de uma célula para comparar. Sem valor (null), como "—", conta como o menor.
const sortValue = {
  // P$ 1.500, +P$ 300, Tr$ 2 ou C$ 5, em punhos: 1 Tr$ vale 10 P$, e 1 P$ vale 10 C$.
  price(text) {
    const match = /(?:(Tr|P|T|C)\$\s*)?(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d+))?(?:\s*(Tr|P|T|C)\$)?/.exec(text);
    if (!match) return null;
    const amount = Number(`${match[2].replaceAll(".", "")}.${match[3] || 0}`);
    return amount * ({ Tr: 10, C: 0.1 }[match[1] || match[4]] || 1);
  },
  number(text) {
    const match = /[+–−-]?\d+(?:,\d+)?/.exec(text);
    return match ? Number(match[0].replace(/[–−]/, "-").replace(",", ".")) : null;
  },
  // Da menor penalidade para a maior: 0, –1, –2… A penalidade "–2 a –10" conta como –2.
  penalty(text) {
    const value = sortValue.number(text);
    return value === null ? null : Math.abs(value);
  },
  // A média da primeira notação: 1d8/1d10 conta como 1d8.
  damage(text) {
    const match = /(\d+)d(\d+)/.exec(text);
    return match ? match[1] * (Number(match[2]) + 1) / 2 : null;
  },
  // O multiplicador pesa mais e, com o mesmo, a margem maior ganha: x2 < 19 < 18 < x3 < 19/x3 < x4 < 18/x4.
  critical(text) {
    const option = firstOption(text);
    const margin = /\b\d{1,2}\b/.exec(option);
    const multiplier = /x(\d+)/i.exec(option);
    if (!margin && !multiplier) return null;
    return (multiplier ? Number(multiplier[1]) : 2) * 100 - (margin ? Number(margin[0]) : 20);
  },
  // De curto a longo. Corpo a corpo (—) e alcances fora da escala, como Especial, ficam antes de curto.
  range: text => RANGES[norm(firstOption(text).split("/")[0]).trim()] ?? null,
  text: text => /\p{L}/u.test(text) ? norm(text) : null,
};
// Itens do mestre não têm livro e vêm depois de todos.
const bookRank = record => record.s.length
  ? Math.min(...record.s.map(([book]) => BOOK_ORDER.indexOf(book)))
  : BOOK_ORDER.length;
const nameKey = record => norm(record.x ? `${record.n}~${record.x}` : record.n);
const compareValues = (a, b) => a === b ? 0 : a === null ? -1 : b === null ? 1 : a < b ? -1 : 1;

for (const table of tables) {
  for (const cell of [...table.tHead.rows[0].cells].slice(1)) {
    // Em Materiais Especiais, cada coluna é o preço do material para um tipo de item.
    const kind = cell.classList.contains("src") ? "source"
      : table.dataset.t === "materiais" ? "price"
      : SORTABLE[columnLabel(cell)];
    if (!kind) continue;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "sort";
    button.append(...cell.childNodes);
    button.insertAdjacentHTML("beforeend", SORT_ICON);
    cell.dataset.sort = kind;
    cell.append(button);
  }
  table.tHead.addEventListener("click", event => {
    const cell = event.target.closest("th[data-sort]");
    if (cell) changeSort(table, cell.cellIndex);
  });
}
try {
  const saved = JSON.parse(localStorage.getItem("bazar-vestulia") || "null")?.o || {};
  for (const table of tables) {
    const [column, direction] = Array.isArray(saved[table.dataset.t]) ? saved[table.dataset.t] : [];
    if (Number.isInteger(column) && table.tHead.rows[0].cells[column]?.dataset.sort && Math.abs(direction) === 1) {
      sortOrder.set(table.dataset.t, { column, direction });
    }
  }
} catch {}
for (const table of tables) updateSortHeaders(table);

function updateSortHeaders(table) {
  const order = sortOrder.get(table.dataset.t);
  for (const cell of table.tHead.rows[0].cells) {
    if (!cell.dataset.sort) continue;
    const active = order?.column === cell.cellIndex;
    if (active) cell.setAttribute("aria-sort", order.direction === 1 ? "ascending" : "descending");
    else cell.removeAttribute("aria-sort");
    cell.querySelector(".sort").title = !active ? `Ordenar por ${columnLabel(cell)}`
      : order.direction === 1 ? "Inverter a ordem" : "Voltar à ordem original";
  }
}

function changeSort(table, column) {
  const key = table.dataset.t;
  const current = sortOrder.get(key);
  if (current?.column !== column) sortOrder.set(key, { column, direction: 1 });
  else if (current.direction === 1) current.direction = -1;
  else sortOrder.delete(key);
  updateSortHeaders(table);
  savePreferences();
  if (!loaded) return;
  hide();
  build([table]);
  apply();
}

function sortRecords(table, records) {
  const order = sortOrder.get(table.dataset.t);
  if (!order) return records;
  const kind = table.tHead.rows[0].cells[order.column].dataset.sort;
  const value = kind === "source" ? bookRank : record => sortValue[kind](record.c[order.column - 1] || "");
  return records
    .map(record => [value(record), record])
    .sort(([a, first], [b, second]) => order.direction * compareValues(a, b)
      || bookRank(first) - bookRank(second)
      || compareValues(nameKey(first), nameKey(second))
      || first.i - second.i)
    .map(([, record]) => record);
}

function savePreferences() {
  const order = Object.fromEntries([...sortOrder].map(([table, { column, direction }]) => [table, [column, direction]]));
  try { localStorage.setItem("bazar-vestulia", JSON.stringify({ b: [...books], l: BOOK_ORDER, d: qd.checked, o: order })); } catch {}
}

function build(list = tables){
  for(const tb of list){
    const key=tb.dataset.t,groups=(tb.dataset.g||"").split("|").filter(Boolean),w=+tb.dataset.w||0,e=+tb.dataset.e||0,ncol=tb.tHead.rows[0].cells.length,cat=tb.dataset.c||"";
    const recs=R.filter(r=>r.t===key),arm=key.startsWith("arm-");
    const panel = tb.closest(".panel");
    const cell=(v,j)=>{
      const cls=[j+1===w?"w":"",j+1===e?"ef":"",arm&&(j===1||j===2)?"dn":""].filter(Boolean).join(" ");
      const txt=p=>arm&&j===1?esc(p).replace(/\//g,"/​"):esc(p);
      let h=v.includes(" · ")?v.split(" · ").map(p=>`<span class="hy">${txt(p)}</span>`).join(""):txt(v);
      if(arm&&j+1===w&&v!=="—")h=`<span class="lg">${esc(v)}</span><span class="sm">${esc(abbr(v))}</span>`;
      // São cinco colunas de preço: no celular, o valor fica embaixo da moeda para todas caberem.
      if(key==="materiais")h=h.replace("$ ",'$ <br class="sm">');
      return `<td${cls?` class="${cls}"`:""}>${h}</td>`;
    };
    const row=r=>{
      r.cat=[cat,r.g].filter(Boolean).join(" · ");
      r.panel = panel;
      const b = r.custom ? '<span class="b b-custom">Mestre</span>' : badges(r.s);
      const status = r.unavailable ? '<span class="item-status">Indisponível</span>' : "";
      const price = r.price ? `<span class="item-price" aria-label="Preço ${esc(r.price)}">${esc(r.price)}</span>` : "";
      const dc = r.receita ? `<span class="recipe-cd" aria-label="CD de preparo ${esc(r.receita.cd)}">CD ${esc(r.receita.cd)}</span>` : "";
      const edit = presets.canEdit()
        ? `<button type="button" class="item-edit" data-edit="${r.i}" aria-label="${esc("Editar " + r.n)}">Editar</button>`
        : "";
      return `<tr data-i="${r.i}"><td><span class="nm" tabindex="0" data-i="${r.i}">${esc(r.n)}</span>${r.x?`<span class="x">${esc(r.x)}</span>`:""}${dc}${price}${status}${edit}<span class="bm">${b}</span></td>${r.c.map(cell).join("")}<td class="src">${b}</td></tr>`;
    };
    let h="";
    if(groups.length){for(const g of groups){const rs=sortRecords(tb,recs.filter(r=>r.g===g));if(rs.length)h+=`<tr class="gr"><td colspan="${ncol}">${esc(g)}</td></tr>`+rs.map(row).join("")}}
    else h=sortRecords(tb,recs).map(row).join("");
    tb.tBodies[0].innerHTML=h;
  }
  for(const tr of $$("tbody tr[data-i]"))R[tr.dataset.i].el=tr;
}

function apply(){
  if (!loaded || activePanel === map) return;
  const terms=norm(translateCurrency(q.value)).trim().split(/\s+/).filter(Boolean),deep=qd.checked;
  let shown = 0;
  let total = 0;
  for(const r of R){
    if(!r.el)continue;
    const available = !r.unavailable || presets.canEdit();
    const hay = deep ? r.h : r.hn;
    const v = available && (r.custom || r.s.some(([book]) => books.has(book))) && terms.every(term => hay.includes(term));
    r.el.hidden = !v;
    if (available && r.panel === activePanel) {
      total++;
      if (v) shown++;
    }
  }
  for(const tb of tables){
    let n=0,any=false,gr=null,ga=false;
    for(const tr of tb.tBodies[0].rows){
      if(tr.classList.contains("gr")){if(gr)gr.hidden=!ga;gr=tr;ga=false;n=0;continue}
      if(tr.hidden||!tr.dataset.i)continue;
      tr.classList.toggle("z",n%2===0);n++;ga=true;any=true;
    }
    if(gr)gr.hidden=!ga;
    tb.parentElement.hidden=!any;
  }
  for (const section of secs) {
    const count = section.querySelectorAll("tbody tr[data-i]:not([hidden])").length;
    const link = categories.get(section.id);
    section.hidden = !count;
    link.querySelector("i").textContent = count;
    link.hidden = section.hidden || section.closest(".panel") !== activePanel;
  }
  cnt.textContent = shown === total
    ? `${total} ${total === 1 ? "resultado" : "resultados"}`
    : `${shown} de ${total} resultados`;
  none.hidden=shown>0;
  if(cur&&cur.closest("[hidden]"))hide();
  savePreferences();
}

function selectPanel(panel) {
  if (panel === emporium && activePanel !== emporium) emporiumOrigin = activePanel;
  activePanel = panel;
  presets.updateControls();
  const isMap = panel === map;
  const isEmporium = panel === emporium;
  emporiumEntry.setAttribute("aria-label", isEmporium ? returnLabels[emporiumOrigin.id] : "Abrir Empório do Ithelos");
  toolbar.hidden = isMap;
  categoryNav.hidden = isMap;
  if (isMap) none.hidden = true;
  else q.placeholder = searchLabels[panel.id];

  for (const tab of tabs) {
    const selected = tab.id === panel.getAttribute("aria-labelledby");
    tab.setAttribute("aria-selected", selected);
    tab.tabIndex = selected || (isEmporium && tab === tabs[0]) ? 0 : -1;
  }
  for (const candidate of panels) candidate.hidden = candidate !== panel;
  for (const section of secs) {
    categories.get(section.id).hidden = section.hidden || section.closest(".panel") !== panel;
  }

  hide();
  apply();
  updateNavigationOffsets();
}

function openHash() {
  const target = document.getElementById(location.hash.slice(1));
  // O primeiro painel é a aba inicial: o mapa, quando a página o inclui, ou o Bazar.
  const home = panels[0];
  const panel = target?.closest(".panel") || home;
  if (panel === emporium && !emporiumDiscovered) {
    history.replaceState(null, "", `#${home.id}`);
    selectPanel(home);
    return;
  }
  selectPanel(panel);
  if (target?.classList.contains("sec") && !target.hidden) target.scrollIntoView();
}

function openPanel(panel) {
  if (panel === activePanel) return;
  history.pushState(null, "", `#${panel.id}`);
  selectPanel(panel);
  const heroHeight = $(".hero").offsetHeight;
  if (scrollY > heroHeight) scrollTo(0, heroHeight);
}

function openTab(tab) {
  openPanel(document.getElementById(tab.getAttribute("aria-controls")));
}

for (const tab of tabs) tab.addEventListener("click", () => openTab(tab));
// O símbolo dourado abre o Empório, e a joia, quase no mesmo lugar, volta para a aba de antes. O segundo
// clique de um clique duplo não conta: ele cairia na joia e sairia do Empório na mesma hora.
emporiumEntry.addEventListener("click", event => {
  if (event.detail > 1) return;
  emporiumDiscovered = true;
  openPanel(activePanel === emporium ? emporiumOrigin : emporium);
  $(".hero h1").focus({ preventScroll: true });
  scrollTo(0, 0);
});
$(".districts").addEventListener("keydown", event => {
  const current = tabs.indexOf(event.target);
  if (current < 0) return;
  const next = {
    ArrowLeft: (current + tabs.length - 1) % tabs.length,
    ArrowRight: (current + 1) % tabs.length,
    Home: 0,
    End: tabs.length - 1,
  }[event.key];
  if (next === undefined) return;
  event.preventDefault();
  tabs[next].focus();
  openTab(tabs[next]);
});
addEventListener("hashchange", openHash);
function updateNavigationOffsets() {
  root.style.setProperty("--bar-height", `${bar.offsetHeight}px`);
  root.style.setProperty("--category-height", `${categoryNav.offsetHeight}px`);
}
const navigationObserver = new ResizeObserver(updateNavigationOffsets);
navigationObserver.observe(bar);
navigationObserver.observe(categoryNav);
openHash();

// O celular não mostra a barra de rolagem das tabelas mais largas que a tela. Estas classes dizem
// ao CSS para que lado a tabela continua. Até 8 px, só o espaçamento da última coluna fica de fora.
function markHiddenColumns(box) {
  const hidden = box.scrollWidth - box.clientWidth;
  box.classList.toggle("more-left", hidden > 8 && box.scrollLeft > 1);
  box.classList.toggle("more-right", hidden > 8 && hidden - box.scrollLeft > 1);
}
// O aviso muda a altura da caixa observada, então ele só entra no quadro seguinte.
const tableObserver = new ResizeObserver(entries => requestAnimationFrame(() => {
  for (const { target } of entries) markHiddenColumns(target.closest(".scroll"));
}));
for (const table of tables) {
  const box = table.parentElement;
  tableObserver.observe(box);
  tableObserver.observe(table);
  box.addEventListener("scroll", () => markHiddenColumns(box), { passive: true });
}

function show(el){
  const r=R[el.dataset.i];if(!r)return;
  cur?.removeAttribute("aria-describedby");
  const k=(r.k||[]).map(t=>TAG[t]||t),chips=[r.x,...k].filter(Boolean);
  const paras=r.d.split("\n\n").map(p=>`<p>${esc(p)}</p>`).join("");
  const sources = r.custom ? "Item do mestre" : r.s.map(([b, p]) => `${esc(BK[b][1])}, p. ${p}`).join("<br>");
  const recipe = r.receita ? `<dl class="recipe-info">
    <dt>Ofício (cozinheiro)</dt><dd>CD ${esc(r.receita.cd)}</dd>
    <dt>Ingredientes</dt><dd>${esc(r.receita.ingredientes.join(", "))}</dd>
    <dt>Custo de referência do preparo</dt><dd>${esc(translateCurrency(r.receita.custo))}</dd>
  </dl>` : "";
  tip.innerHTML=`<div class="tn">${esc(r.n)}</div><div class="tm">${sources}<br>${esc(r.cat||"")}</div>${chips.length?`<div class="tk">${chips.map(t=>`<span>${esc(t)}</span>`).join("")}</div>`:""}${paras}${recipe}`;
  tip.hidden=false;cur=el;
  el.setAttribute("aria-describedby", tip.id);
  place();
}
function hide(){
  cur?.removeAttribute("aria-describedby");
  tip.hidden=true;cur=null;
}
function place(){
  if(!cur)return;
  const b=cur.getBoundingClientRect();
  if(b.bottom<0||b.top>innerHeight){hide();return}
  const w=tip.offsetWidth,h=tip.offsetHeight,vw=document.documentElement.clientWidth;
  const x=Math.min(Math.max(12,b.left),vw-w-12);
  let y=b.bottom+8;
  if(y+h>innerHeight-12)y=b.top-h-8;
  if(y<12)y=Math.max(12,innerHeight-h-12);
  tip.style.transform=`translate(${Math.round(x)}px,${Math.round(y)}px)`;
}

document.addEventListener("pointerdown",e=>{lastPT=e.pointerType;root.classList.remove("tabbing")},true);
document.addEventListener("pointerover",e=>{if(e.pointerType!=="mouse")return;const el=e.target.closest(".nm");if(el&&el!==cur)show(el)});
document.addEventListener("pointerout",e=>{if(e.pointerType!=="mouse"||!cur)return;if(e.target.closest(".nm")===cur&&!(e.relatedTarget&&cur.contains(e.relatedTarget)))hide()});
document.addEventListener("click",e=>{if(lastPT==="mouse")return;const el=e.target.closest(".nm");if(el){if(el===cur)hide();else show(el)}else if(cur)hide()});
document.addEventListener("focusin",e=>{const el=e.target.closest&&e.target.closest(".nm");if(el&&lastPT==="mouse"&&el!==cur)show(el)});
document.addEventListener("focusout",e=>{if(cur&&e.target===cur&&lastPT==="mouse")hide()});
document.addEventListener("keydown",e=>{
  if(e.key==="Tab"){lastPT="mouse";root.classList.add("tabbing")}
  if(e.key==="Escape")hide();
});
addEventListener("scroll",place,{passive:true});
addEventListener("resize",place);

q.addEventListener("input",()=>{clearTimeout(timer);timer=setTimeout(apply,120)});
q.addEventListener("keydown",e=>{if(e.key==="Escape"&&q.value){q.value="";apply()}});
qd.addEventListener("change",apply);
for(const b of $$(".bk")){
  b.setAttribute("aria-pressed",books.has(b.dataset.b));
  b.addEventListener("click",()=>{const k=b.dataset.b;if(books.has(k))books.delete(k);else books.add(k);b.setAttribute("aria-pressed",books.has(k));apply()});
}
$("#clr").addEventListener("click",()=>{q.value="";for(const k in BK)books.add(k);for(const b of $$(".bk"))b.setAttribute("aria-pressed","true");apply();q.focus()});
$("main").addEventListener("click", event => {
  const button = event.target.closest("button[data-edit]");
  if (!button) return;
  hide();
  presets.edit(R[button.dataset.edit]);
});

function renderCatalog() {
  if (!loaded) return;
  hide();
  R = presets.records(sourceRecords).map((record, i) => {
    const n = translateCurrency(record.n);
    const x = translateCurrency(record.x || "");
    const description = translateCurrency(record.d);
    const cells = record.c.map(translateCurrency);
    const tags = (record.k || []).map(tag => TAG[tag] || tag);
    const recipe = record.receita
      ? [`CD ${record.receita.cd}`, "Ofício (cozinheiro)", translateCurrency(record.receita.custo), ...record.receita.ingredientes]
      : [];
    return {
      ...record,
      i,
      n,
      x,
      d: description,
      c: cells,
      hn: norm([n, x].join(" ")),
      h: norm([n, x, description, record.price, ...tags, ...cells, ...recipe].join(" ")),
    };
  });
  build();
  apply();
}

const loadItems = globalThis.vestuliaHost?.loadItems || (() =>
  fetch("itens.json").then(r=>{if(!r.ok)throw new Error("HTTP "+r.status);return r.json()})
);
loadItems().then(d=>{
  sourceRecords = d;
  loaded = true;
  renderCatalog();
  openHash();
}).catch(err=>{
  for(const tb of tables)tb.tBodies[0].innerHTML=`<tr><td class="ld" colspan="${tb.tHead.rows[0].cells.length}">Não foi possível carregar os itens (${esc(err.message)}). Recarregue a página.</td></tr>`;
});
