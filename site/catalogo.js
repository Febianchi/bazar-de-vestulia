const BK={LB:["Básico","Tormenta20 — Livro Básico"],HA:["Heróis","Heróis de Arton"],DA:["Deuses","Deuses de Arton"],AM:["Ameaças","Ameaças de Arton"]};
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
let activePanel = panels[0];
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

try{const s=JSON.parse(localStorage.getItem("bazar-vestulia")||"null");if(s&&Array.isArray(s.b)){books.clear();s.b.forEach(b=>{if(BK[b])books.add(b)});qd.checked=s.d!==false}}catch(e){}

const abbr=v=>v.replace(/corte/gi,"C").replace(/impacto/gi,"I").replace(/perfuração/gi,"P");
const badges=s=>s.map(([b,p])=>`<span class="b ${b}" title="${esc(BK[b][1])}, p. ${p}"><span class="bl">${BK[b][0]}</span><span class="bs">${b}</span> ${p}</span>`).join("");

function build(){
  for(const tb of tables){
    const key=tb.dataset.t,groups=(tb.dataset.g||"").split("|").filter(Boolean),w=+tb.dataset.w||0,e=+tb.dataset.e||0,ncol=tb.tHead.rows[0].cells.length,cat=tb.dataset.c||"";
    const recs=R.filter(r=>r.t===key),arm=key.startsWith("arm-");
    const panel = tb.closest(".panel");
    const cell=(v,j)=>{
      const cls=[j+1===w?"w":"",j+1===e?"ef":"",arm&&(j===1||j===2)?"dn":""].filter(Boolean).join(" ");
      const txt=p=>arm&&j===1?esc(p).replace(/\//g,"/​"):esc(p);
      let h=v.includes(" · ")?v.split(" · ").map(p=>`<span class="hy">${txt(p)}</span>`).join(""):txt(v);
      if(arm&&j+1===w&&v!=="—")h=`<span class="lg">${esc(v)}</span><span class="sm">${esc(abbr(v))}</span>`;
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
    if(groups.length){for(const g of groups){const rs=recs.filter(r=>r.g===g);if(rs.length)h+=`<tr class="gr"><td colspan="${ncol}">${esc(g)}</td></tr>`+rs.map(row).join("")}}
    else h=recs.map(row).join("");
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
  try{localStorage.setItem("bazar-vestulia",JSON.stringify({b:[...books],d:qd.checked}))}catch(e){}
}

function selectPanel(panel) {
  activePanel = panel;
  presets.updateControls();
  const isMap = panel === map;
  const isEmporium = panel === emporium;
  emporiumEntry.setAttribute("aria-expanded", isEmporium);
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
emporiumEntry.addEventListener("click", () => {
  emporiumDiscovered = true;
  openPanel(emporium);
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

document.addEventListener("pointerdown",e=>{lastPT=e.pointerType},true);
document.addEventListener("pointerover",e=>{if(e.pointerType!=="mouse")return;const el=e.target.closest(".nm");if(el&&el!==cur)show(el)});
document.addEventListener("pointerout",e=>{if(e.pointerType!=="mouse"||!cur)return;if(e.target.closest(".nm")===cur&&!(e.relatedTarget&&cur.contains(e.relatedTarget)))hide()});
document.addEventListener("click",e=>{if(lastPT==="mouse")return;const el=e.target.closest(".nm");if(el){if(el===cur)hide();else show(el)}else if(cur)hide()});
document.addEventListener("focusin",e=>{const el=e.target.closest&&e.target.closest(".nm");if(el&&lastPT==="mouse"&&el!==cur)show(el)});
document.addEventListener("focusout",e=>{if(cur&&e.target===cur&&lastPT==="mouse")hide()});
document.addEventListener("keydown",e=>{
  if(e.key==="Tab")lastPT="mouse";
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
