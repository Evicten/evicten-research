/* evicten-research: research directions with reading lists, lecture notes and textbooks, new arXiv papers,
   and a small fixed catalog of lectures (Seminars). Built from AriTube's code.
   Data: data/*.json (static, in the repository). Personal state (reading lists, video progress,
   arXiv settings) lives in localStorage; when signed in, cloud.js keeps it in sync with Firebase. */
(() => {
'use strict';

const SITE_NAME = "evicten-research";
// The GitHub repository "owner/name", used for the "edit the author list" link. Empty hides the link.
const GITHUB_REPO = 'Evicten/evicten-research';
const KEY = 'vi:state';

/* ---------------- persistence ---------------- */
const defaults = () => ({ projects: null, progress: {}, watched: {}, later: [], userLib: [], arxivLast: '', arxivMuted: {}, seeded: {}, starred: {}, removed: {}, libHidden: {}, autoplay: true });
let S;
try { S = Object.assign(defaults(), JSON.parse(localStorage.getItem(KEY) || '{}')); } catch (e) { S = defaults(); }
let saveTimer;
const persist = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
const save = () => { clearTimeout(saveTimer); saveTimer = setTimeout(persist, 150); window.Cloud && window.Cloud.dirty(); };
const CLOUD = { available: false, user: null, status: 'off' };

/* ---------------- helpers ---------------- */
const $ = (s, el = document) => el.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const fmtDur = s => { if (!s) return ''; s = Math.round(s); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return h ? `${h}:${String(m).padStart(2, '0')}:${String(x).padStart(2, '0')}` : `${m}:${String(x).padStart(2, '0')}`; };
const thumb = id => `https://i.ytimg.com/vi/${id}/mqdefault.jpg`;
const slug = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const hash = str => { let h = 0; for (const c of str) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h); };
const parseYT = s => { s = (s || '').trim(); const m = s.match(/(?:v=|youtu\.be\/|embed\/|shorts\/|live\/)([\w-]{11})/) || s.match(/^([\w-]{11})$/); return m ? m[1] : null; };
const parseArxiv = s => { s = (s || '').trim(); const m = s.match(/(?:arxiv\.org\/(?:abs|pdf|html)\/|arxiv:|^)(\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?\/\d{7})(?:v\d+)?(?:\.pdf)?\/?$/i); return m ? m[1] : null; };
const parseDOI = s => { const m = (s || '').trim().match(/(?:doi\.org\/|doi:\s*|^)(10\.\d{4,9}\/\S+)$/i); return m ? m[1] : null; };
// toast(msg) shows a short message; toast(msg, {label, fn}) adds a button (e.g. Undo) and stays a little longer
const toast = (msg, act) => {
  const t = $('#toast'); t.textContent = msg; t.hidden = false; clearTimeout(toast.t);
  if (act) { const b = document.createElement('button'); b.className = 'toast-act'; b.textContent = act.label; b.onclick = () => { t.hidden = true; act.fn(); }; t.append(' ', b); }
  toast.t = setTimeout(() => t.hidden = true, act ? 6000 : 2200);
};
const fmtDate = iso => iso ? new Date(iso + 'T12:00').toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' }) : '';
const fmtDay = iso => iso ? new Date(iso + 'T12:00').toLocaleDateString(undefined, { weekday: 'long', day: 'numeric', month: 'long' }) : '';
const todayISO = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
const daysAgo = n => { const d = new Date(); d.setDate(d.getDate() - n); return d.toISOString().slice(0, 10); };
const shortAuthors = (list, n = 3) => { const a = Array.isArray(list) ? list : String(list || '').split(/,\s*/).filter(Boolean); return a.length > n ? `${a.slice(0, n).join(', ')} et al.` : a.join(', '); };

/* ---------------- data ---------------- */
let BLOGFEED = {}, LIB = { topics: [], notes: [], books: [] }, VT = { topics: [], series: [], videos: [] }, ARX = { papers: [] }, AUTH = { groups: [], authors: [] }, SEED = { projects: [] };
let VT_ALL = VT, VALL = new Map(), VMAP = new Map(), SERIES = new Map(), TOPICS = new Map(), AMAP = new Map(), LMAP = new Map();
async function loadData() {
  const get = async (f, fb) => { try { const r = await fetch(`data/${f}`, { cache: 'no-cache' }); return r.ok ? await r.json() : fb; } catch (e) { return fb; } };
  [LIB, VT, ARX, AUTH, SEED, BLOGFEED] = await Promise.all([get('library.json', LIB), get('vitube.json', VT), get('arxiv.json', ARX), get('authors.json', AUTH), get('projects.json', SEED), get('blogfeed.json', {})]);
  VT_ALL = VT; VALL = new Map(VT_ALL.videos.map(v => [v.id, v]));
  applyRemoved();
  TOPICS = new Map([...LIB.topics, ...VT.topics].map(t => [t.id, t]));
  AMAP = new Map(AUTH.authors.map(a => [a.id, a]));
  rebuildLib();
  seedProjects();
}
// The Seminars catalog without what you removed (S.removed: video or course id -> time).
// VT, VMAP and SERIES hold what is shown; VT_ALL and VALL keep the full catalog, for the Removed list.
function applyRemoved() {
  const gone = S.removed || {};
  const videos = VT_ALL.videos.filter(v => !gone[v.id]).map(v => { const c = { ...v }; delete c.series; delete c.part; return c; });
  VMAP = new Map(videos.map(v => [v.id, v]));
  const series = VT_ALL.series.filter(s => !gone[s.id]).map(s => ({ ...s, videos: s.videos.filter(id => VMAP.has(id)) })).filter(s => s.videos.length);
  SERIES = new Map(series.map(s => [s.id, s]));
  for (const s of series) s.videos.forEach((id, i) => { const v = VMAP.get(id); if (v && !v.series) { v.series = s.id; v.part = i + 1; } });
  VT = { ...VT_ALL, series, videos };
}
// Projects and reading-list items in data/projects.json are added to the personal lists once each.
// S.seeded remembers what was added, so an item or project that you delete never comes back,
// and new suggestions added to the file later still appear.
function seedProjects() {
  const first = !S.projects;
  if (first) S.projects = {};
  if (!S.seeded) S.seeded = {};
  let changed = first;
  SEED.projects.forEach((sp, i) => {
    const pk = 'p:' + sp.id;
    if (!S.seeded[pk]) {
      S.seeded[pk] = 1; changed = true;
      if (!S.projects[sp.id] && first) S.projects[sp.id] = { title: sp.title, blurb: sp.blurb || '', order: i, items: [] };
    }
    const p = S.projects[sp.id]; if (!p) return; // deleted by you
    if (sp.sections && !(p.sections || []).length) { p.sections = sp.sections.slice(); changed = true; }
    for (const it of sp.items || []) {
      const k = `${sp.id}:${it.id}`;
      if (S.seeded[k]) continue;
      S.seeded[k] = 1; changed = true;
      if (!(p.items || []).some(x => x.id === it.id)) p.items = (p.items || []).concat([{ status: 'todo', added: Date.now(), ...it }]);
    }
  });
  if (changed) save();
}
function rebuildLib() {
  LMAP = new Map([...LIB.notes.map(e => ({ ...e, kind: 'notes' })), ...LIB.books.map(e => ({ ...e, kind: 'book' })), ...(LIB.problems || []).map(e => ({ ...e, kind: 'problems' })), ...(LIB.blogs || []).map(e => ({ ...e, kind: 'blog' })), ...S.userLib.map(e => ({ ...e, mine: true }))].map(e => [e.id, e]));
}

/* ---------------- projects & reading lists ---------------- */
const STATUS = { todo: 'To read', reading: 'Reading', done: 'Done' };
const NEXT = { todo: 'reading', reading: 'done', done: 'todo' };
const KINDS = { paper: 'Paper', notes: 'Notes', book: 'Book', video: 'Video', link: 'Link' };
const projects = () => Object.entries(S.projects || {}).map(([id, p]) => ({ id, ...p, items: p.items || [] })).sort((a, b) => (a.order ?? 99) - (b.order ?? 99));
const proj = id => S.projects && S.projects[id] ? { id, ...S.projects[id], items: S.projects[id].items || [] } : null;
const counts = p => { const c = { todo: 0, reading: 0, done: 0 }; p.items.forEach(i => c[i.status || 'todo']++); return c; };
const inProjects = itemId => projects().filter(p => p.items.some(i => i.id === itemId));
function setItems(pid, items) { S.projects[pid] = { ...S.projects[pid], items }; save(); }
function addItem(pid, item) {
  const p = proj(pid); if (!p) return false;
  if (p.items.some(i => i.id === item.id)) { toast(`Already in “${p.title}”`); return false; }
  setItems(pid, p.items.concat([{ status: 'todo', added: Date.now(), ...item }]));
  toast(`Added to “${p.title}”`); return true;
}
// what a thing on the site looks like as a reading-list item
const itemFromPaper = p => ({ id: 'arxiv:' + p.id, kind: 'paper', title: p.title, authors: shortAuthors(p.authors, 4), year: +p.published.slice(0, 4), url: `https://arxiv.org/abs/${p.id}` });
const itemFromLib = e => ({ id: 'lib:' + e.id, kind: { book: 'book', problems: 'paper', blog: 'link' }[e.kind] || 'notes', title: e.title, authors: e.authors, year: e.year, url: e.url });
const itemFromVideo = v => ({ id: 'yt:' + v.id, kind: 'video', title: v.title, authors: v.speaker || v.channel || '', year: v.date ? +String(v.date).slice(0, 4) : null, url: `https://www.youtube.com/watch?v=${v.id}` });
const itemHref = it => it.kind === 'video' && it.id.startsWith('yt:') ? `#/watch/${it.id.slice(3)}` : it.url;

function itemRow(it, pid, opts = {}) {
  const st = it.status || 'todo';
  const href = itemHref(it), ext = href && !href.startsWith('#');
  const p = opts.showProject && proj(pid);
  return `<div class="item st-${st}" data-pid="${pid}" data-iid="${esc(it.id)}">
    <button class="status" data-status title="Click to change: To read → Reading → Done">${STATUS[st]}</button>
    <div class="item-main">
      ${href ? `<a class="item-title" href="${esc(href)}" ${ext ? 'target="_blank" rel="noopener"' : ''}>${esc(it.title)}</a>` : `<span class="item-title">${esc(it.title)}</span>`}
      <div class="item-meta"><span class="kind">${KINDS[it.kind] || 'Link'}</span>${[esc(shortAuthors(it.authors)), it.year || ''].filter(Boolean).join(' · ')}${p ? ` · <a href="#/projects/${pid}">${esc(p.title)}</a>` : ''}</div>
      ${it.note ? `<div class="item-note">${esc(it.note)}</div>` : ''}
    </div>
    ${opts.compact ? '' : `<div class="item-actions">
      <button class="icon-sm" data-iact="note" title="Note">✎</button>
      <button class="icon-sm" data-iact="section" title="Change section">§</button>
      <button class="icon-sm" data-iact="up" title="Move up">↑</button>
      <button class="icon-sm" data-iact="down" title="Move down">↓</button>
      <button class="icon-sm" data-iact="move" title="Move to another project">⇄</button>
      <button class="icon-sm" data-iact="del" title="Remove">✕</button>
    </div>`}
  </div>`;
}
document.addEventListener('click', e => {
  const row = e.target.closest('.item[data-pid]'); if (!row) return;
  const pid = row.dataset.pid, iid = row.dataset.iid, p = proj(pid); if (!p) return;
  const items = p.items.slice(), i = items.findIndex(x => x.id === iid); if (i < 0) return;
  if (e.target.closest('[data-status]')) { items[i] = { ...items[i], status: NEXT[items[i].status || 'todo'], changed: Date.now() }; setItems(pid, items); return render(true); }
  const a = e.target.closest('[data-iact]'); if (!a) return;
  const act = a.dataset.iact;
  if (act === 'del') { if (!confirm(`Remove “${items[i].title}” from this list?`)) return; items.splice(i, 1); }
  if (act === 'up' && i > 0) [items[i - 1], items[i]] = [items[i], items[i - 1]];
  if (act === 'down' && i < items.length - 1) [items[i + 1], items[i]] = [items[i], items[i + 1]];
  if (act === 'note') { const n = prompt('Note for this item (leave empty to remove):', items[i].note || ''); if (n === null) return; items[i] = { ...items[i], note: n.trim() }; }
  if (act === 'move') return openModal('move-item', { pid, iid });
  if (act === 'section') return openModal('item-section', { pid, iid });
  setItems(pid, items); render(true);
});

/* "+ List" buttons on papers, notes and videos */
document.addEventListener('click', e => {
  const b = e.target.closest('[data-tolist]'); if (!b) return;
  e.preventDefault();
  const [kind, id] = b.dataset.tolist.split('|');
  const item = kind === 'paper' ? itemFromPaper(ARX.papers.find(p => p.id === id)) : kind === 'lib' ? itemFromLib(LMAP.get(id)) : itemFromVideo(VMAP.get(id) || { id, title: document.title });
  openModal('to-list', item);
});
const listBtn = (kind, id, itemId) => { const n = inProjects(itemId).length; return `<button class="pill-sm ${n ? 'on' : ''}" data-tolist="${kind}|${esc(id)}" title="Add to a project's reading list">${n ? '✓ In list' : '+ List'}</button>`; };

/* ---------------- top bar ---------------- */
const TABS = [['', 'Desk'], ['projects', 'Projects'], ['notes', 'Lecture notes'], ['arxiv', 'arXiv'], ['seminars', 'Seminars']];
function renderTabs(first) {
  const cur = first === 'watch' || first === 'vitube' ? 'seminars' : (first || '');
  const nNew = newPapers().length;
  $('#tabs').innerHTML = TABS.map(([id, label]) => `<a class="tab ${cur === id ? 'active' : ''}" href="#/${id}">${label}${id === 'arxiv' && nNew ? `<span class="dot-count">${nNew}</span>` : ''}</a>`).join('');
}
function renderAccount() {
  const acc = $('#account');
  if (!CLOUD.available) { acc.innerHTML = ''; return; }
  const u = CLOUD.user;
  acc.innerHTML = u
    ? `<button class="account-btn ${CLOUD.status}" data-account aria-label="Account">${u.photo ? `<img src="${esc(u.photo)}" alt="" referrerpolicy="no-referrer">` : esc((u.name || '?')[0])}</button>`
    : `<button class="pill-btn" data-signin>Sign in</button>`;
}
document.addEventListener('click', async e => {
  if (e.target.closest('[data-signin]')) { e.preventDefault(); window.Cloud && window.Cloud.signIn(); return; }
  const old = $('.popover');
  if (old && !e.target.closest('.popover')) old.remove();
  const b = e.target.closest('[data-account]'); if (!b || old) return;
  const u = CLOUD.user;
  const status = { ok: '✓ Synced', syncing: 'Syncing…', error: '⚠︎ Sync problem, will retry', off: '' }[CLOUD.status] || '';
  const pop = document.createElement('div'); pop.className = 'popover';
  pop.innerHTML = `<div class="pop-head"><b>${esc(u.name || '')}</b><span>${esc(u.email || '')}</span><span>${status}</span></div>
    <button data-acc="sync">Sync now</button><button data-acc="backup">Back up / restore</button><button data-acc="out">Sign out</button>`;
  document.body.appendChild(pop);
  const r = b.getBoundingClientRect();
  pop.style.top = r.bottom + 6 + 'px'; pop.style.left = Math.max(8, r.right - pop.offsetWidth) + 'px';
  pop.addEventListener('click', async ev => {
    const a = ev.target.closest('[data-acc]'); if (!a) return; pop.remove();
    if (a.dataset.acc === 'sync') { await window.Cloud.syncNow(); toast(CLOUD.status === 'error' ? 'Sync failed' : 'Synced'); }
    if (a.dataset.acc === 'backup') openModal('backup');
    if (a.dataset.acc === 'out') { await window.Cloud.signOut(); toast('Signed out'); }
  });
});

/* ---------------- pages ---------------- */
const main = () => $('#main');
function setTitle(t) { document.title = t ? `${t} · ${SITE_NAME}` : SITE_NAME; }

/* Desk: the home page, kept minimal */
function pageDesk() {
  setTitle('');
  const h = new Date().getHours();
  const hello = h < 5 ? 'Working late' : h < 12 ? 'Good morning' : h < 18 ? 'Good afternoon' : 'Good evening';
  const ps = projects();
  const reading = ps.flatMap(p => p.items.filter(i => i.status === 'reading').map(i => ({ i, pid: p.id }))).sort((a, b) => (b.i.changed || b.i.added || 0) - (a.i.changed || a.i.added || 0));
  const cont = Object.entries(S.progress).filter(([id, p]) => VMAP.has(id) && !S.watched[id] && p.d && p.t / p.d > 0.02).sort((a, b) => b[1].ts - a[1].ts).map(([id]) => VMAP.get(id)).slice(0, 2);
  const nNew = newPapers().length;
  main().innerHTML = `<div class="desk">
    <header class="desk-hello"><h1>${hello}.</h1><p>${fmtDay(todayISO())}</p></header>
    <section>
      <h3>Reading now</h3>
      ${reading.length ? `<div class="items">${reading.slice(0, 6).map(x => itemRow(x.i, x.pid, { compact: true, showProject: true })).join('')}</div>`
        : `<p class="quiet">Nothing in progress. In a project, click <b>To read</b> on an item to mark it as <b>Reading</b>.</p>`}
    </section>
    <section>
      <h3>Projects</h3>
      <div class="desk-projects">${ps.map(p => { const c = counts(p); return `<a href="#/projects/${p.id}"><span>${esc(p.title)}</span><small>${p.items.length ? `${c.reading ? `${c.reading} reading · ` : ''}${c.todo} to read · ${c.done} done` : 'empty list'}</small></a>`; }).join('')}</div>
    </section>
    <section class="desk-line">
      <a href="#/arxiv">${nNew ? `<b>${nNew}</b> new arXiv ${nNew === 1 ? 'paper' : 'papers'} by people you follow` : 'No new arXiv papers since your last visit'} →</a>
    </section>
    ${cont.length ? `<section><h3>Continue watching</h3><div class="side-list">${cont.map(v => miniHTML(v)).join('')}</div></section>` : ''}
  </div>`;
}

/* Projects */
function pageProjects() {
  setTitle('Projects');
  const ps = projects();
  main().innerHTML = `<div class="page narrow">
    <div class="page-head"><div><h1>Projects</h1><div class="sub">Current research directions, each with its own reading list.</div></div>
      <div class="watch-actions"><button class="pill-btn" data-open="add-item">+ Add to a list</button><button class="pill-btn" data-open="new-project">+ New project</button></div></div>
    <div class="proj-grid">${ps.map(p => { const c = counts(p); const next = p.items.filter(i => i.status !== 'done').slice(0, 3); return `<a class="proj-card" href="#/projects/${p.id}">
      <h2>${esc(p.title)}</h2>${p.blurb ? `<p>${esc(p.blurb)}</p>` : ''}
      <div class="proj-counts"><span>${c.todo} to read</span><span>${c.reading} reading</span><span>${c.done} done</span></div>
      ${next.length ? `<ul>${next.map(i => `<li>${esc(i.title)}</li>`).join('')}</ul>` : '<ul><li class="quiet">The reading list is empty.</li></ul>'}
    </a>`; }).join('')}</div>
  </div>`;
}
let PF = 'all';
function pageProject(id) {
  const p = proj(id); if (!p) return notFound();
  setTitle(p.title);
  const c = counts(p);
  const list = p.items.filter(i => PF === 'all' || (i.status || 'todo') === PF);
  const chip = (v, label) => `<button class="chip ${PF === v ? 'on' : ''}" data-pf="${v}">${label}</button>`;
  main().innerHTML = `<div class="page narrow">
    <a class="back" href="#/projects">← Projects</a>
    <div class="page-head"><div><h1 class="serif">${esc(p.title)}</h1>${p.blurb ? `<div class="sub">${esc(p.blurb)}</div>` : ''}</div>
      <div class="watch-actions"><button class="pill-btn primary" data-open="add-item" data-arg="${id}">+ Add</button><button class="pill-btn" data-open="edit-project" data-arg="${id}">Edit</button></div></div>
    <div class="chips">${chip('all', `All ${p.items.length}`)}${chip('todo', `To read ${c.todo}`)}${chip('reading', `Reading ${c.reading}`)}${chip('done', `Done ${c.done}`)}</div>
    ${list.length ? sectionsHTML(p, list).map(([name, items]) => `${name ? `<h2 class="list-section">${esc(name)} <small>${items.length}</small></h2>` : ''}<div class="items">${items.map(i => itemRow(i, id)).join('')}</div>`).join('')
      : `<div class="empty"><h3>${p.items.length ? 'Nothing with this status' : 'The reading list is empty'}</h3><p>Add papers, notes, books or videos with <b>+ Add</b>, or with the <b>+ List</b> buttons on the arXiv, Lecture notes and Seminars tabs.</p></div>`}
  </div>`;
}
// Split a reading list into its sections: the project's own order first, then any other section
// names in the order the items use them, then items without a section ("Other", or no heading at all).
function sectionsHTML(p, list) {
  const names = [...new Set([...(p.sections || []), ...list.map(i => i.section).filter(Boolean)])];
  if (!names.length) return [['', list]];
  const groups = names.map(n => [n, list.filter(i => i.section === n)]);
  const rest = list.filter(i => !i.section || !names.includes(i.section));
  if (rest.length) groups.push(['Other', rest]);
  return groups.filter(g => g[1].length);
}
const sectionNames = p => [...new Set([...(p?.sections || []), ...(p?.items || []).map(i => i.section).filter(Boolean)])];
document.addEventListener('click', e => { const b = e.target.closest('[data-pf]'); if (b) { PF = b.dataset.pf; render(true); } });

/* Lecture notes & textbooks */
// the four kinds of reading on the Lecture notes tab: [route, kind, tab label, what "+ Add" adds]
const LIB_TABS = [['', 'notes', 'Lecture notes', 'notes'], ['books', 'book', 'Textbooks', 'a book'], ['problems', 'problems', 'Open problems', 'a paper'], ['blogs', 'blog', 'Blog posts', 'a blog post']];
// topic ids from before the topics were split, so that entries you added earlier still land somewhere sensible
const OLD_TOPIC = { statphys: 'smlearn', highdim: 'hdprob', dltheory: 'dloverview', scaling: 'scaling', unsup: 'diffusion', interp: 'mi-intro', mlfound: 'mltext', physics: 'statmech' };
let showHidden = false;
const openTopics = new Set(); // topic sections that are open on this visit, as "kind:topic id"; all start closed
// The topic sections of a Lecture notes tab. Each topic opens and closes; ★ Starred is always open.
// A topic with a "parent" goes inside the parent's section, e.g. Mechanistic Interpretability > Sparse autoencoders.
function libSections(groups, row, kind) {
  const plain = ([t, l]) => `<section class="lib-topic" id="t-${t.id}"><h2>${esc(t.name)}</h2>${l.map(row).join('')}</section>`;
  const fold = (id, name, inner) => { const k = kind + ':' + id;
    return `<details class="lib-fold" data-fold="${esc(k)}" ${openTopics.has(k) ? 'open' : ''}><summary><h2>${esc(name)}</h2></summary>${inner}</details>`; };
  const out = [], done = new Set();
  for (const g of groups) {
    const t = g[0], p = t.parent;
    if (t.id === 'starred') { out.push(plain(g)); continue; }
    if (!p) { out.push(fold(t.id, t.name, g[1].map(row).join(''))); continue; }
    if (done.has(p)) continue; done.add(p);
    const pt = LIB.topics.find(x => x.id === p) || { id: p, name: p };
    out.push(fold(p, pt.name, groups.filter(x => x[0].parent === p).map(plain).join('')));
  }
  return out.join('');
}
document.addEventListener('toggle', e => { const d = e.target; if (d.classList?.contains('lib-fold')) { if (d.open) openTopics.add(d.dataset.fold); else openTopics.delete(d.dataset.fold); } }, true);
// "Blogs I follow": the latest posts of the blogs in LIB.follow, from data/blogfeed.json (refreshed every night)
function followedBlogs() {
  const blogs = LIB.follow || [], posts = [];
  for (const b of blogs) for (const p of (BLOGFEED[b.id] || [])) posts.push({ ...p, blog: b });
  posts.sort((a, b) => (b.date || '').localeCompare(a.date || ''));
  const recent = new Date(Date.now() - 14 * 864e5).toISOString().slice(0, 10);
  const day = d => d ? new Date(d + 'T12:00').toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' }) : '';
  return `<p class="quiet follow-list">${blogs.map(b => `<a href="${esc(b.url)}" target="_blank" rel="noopener">${esc(b.name)}</a>`).join(' · ')}</p>
    ${posts.length ? posts.map(p => `<div class="lib-row"><div class="lib-main">
      <a class="item-title" href="${esc(p.url)}" target="_blank" rel="noopener">${esc(p.title)}</a>
      <div class="item-meta">${esc(p.blog.name)} · ${day(p.date)}${p.date >= recent ? ' · <span class="new-badge">new</span>' : ''}</div></div></div>`).join('')
      : '<div class="empty"><h3>No posts yet</h3></div>'}`;
}
function pageNotes(which = '', sub = '') {
  const tab = LIB_TABS.find(t => t[0] === which) || LIB_TABS[0], kind = tab[1];
  setTitle(tab[2]);
  const ofKind = [...LMAP.values()].filter(e => (e.kind || 'notes') === kind).map(e => ({ ...e, topic: TOPICS.has(e.topic) ? e.topic : (OLD_TOPIC[e.topic] || e.topic) }));
  const hidden = ofKind.filter(e => !e.mine && S.libHidden[e.id]);
  const shown = ofKind.filter(e => e.mine || !S.libHidden[e.id]);
  const star = e => !!S.starred['lib:' + e.id];
  const starred = shown.filter(star).sort((a, b) => S.starred['lib:' + b.id] - S.starred['lib:' + a.id]);
  const all = shown.filter(e => !star(e));
  const groups = LIB.topics.map(t => [t, all.filter(e => e.topic === t.id)]).filter(g => g[1].length);
  const other = all.filter(e => !LIB.topics.some(t => t.id === e.topic));
  if (other.length) groups.push([{ id: 'other', name: 'Other' }, other]);
  if (starred.length) groups.unshift([{ id: 'starred', name: '★ Starred' }, starred]);
  const row = e => `<div class="lib-row">
    <div class="lib-main"><a class="item-title" href="${esc(e.url)}" target="_blank" rel="noopener">${esc(e.title)}</a>
      <div class="item-meta">${[esc(shortAuthors(e.authors, 4)), e.year || ''].filter(Boolean).join(' · ')}${e.mine ? ' · added by you' : ''}</div>
      ${e.blurb ? `<div class="lib-blurb">${esc(e.blurb)}</div>` : ''}</div>
    <div class="lib-acts">
      <button class="lib-star ${star(e) ? 'on' : ''}" data-libstar="${esc(e.id)}" title="${star(e) ? 'Remove the star' : 'Star: keep it at the top'}" aria-label="${star(e) ? 'Remove the star' : 'Star'}">${star(e) ? '★' : '☆'}</button>
      ${listBtn('lib', e.id, 'lib:' + e.id)}
      <button class="lib-x" data-unlib="${esc(e.id)}" title="Remove from this page" aria-label="Remove">✕</button>
    </div>
  </div>`;
  const hiddenRow = e => `<div class="lib-row lib-hidden"><div class="lib-main"><span class="item-title">${esc(e.title)}</span>
      <div class="item-meta">${[esc(shortAuthors(e.authors, 4)), e.year || ''].filter(Boolean).join(' · ')}</div></div>
    <button class="pill-sm" data-restore="${esc(e.id)}">Restore</button></div>`;
  main().innerHTML = `<div class="page narrow">
    <div class="page-head"><div><h1>Lecture notes</h1></div>
      <div class="watch-actions"><button class="pill-btn" data-open="add-lib" data-arg="${kind}">+ Add ${tab[3]}</button></div></div>
    <div class="seg">${LIB_TABS.map(t => `<a class="${t === tab ? 'on' : ''}" href="#/notes${t[0] ? '/' + t[0] : ''}">${t[2]}</a>`).join('')}</div>
    ${kind === 'blog' ? `<div class="seg seg-sm"><a class="${sub ? '' : 'on'}" href="#/notes/blogs">Saved posts</a><a class="${sub === 'follow' ? 'on' : ''}" href="#/notes/blogs/follow">Blogs I follow</a></div>` : ''}
    ${kind === 'blog' && sub === 'follow' ? followedBlogs() : groups.length ? libSections(groups, row, kind)
      : `<div class="empty"><h3>Nothing here yet</h3><p>Add ${tab[3]} with <b>+ Add</b>, or ask Claude to fill this list.</p></div>`}
    ${hidden.length ? `<div class="lib-removed"><button class="link-btn" data-showhidden>${showHidden ? 'Hide' : 'Show'} ${hidden.length} removed</button>
      ${showHidden ? hidden.map(hiddenRow).join('') : ''}</div>` : ''}
  </div>`;
}
document.addEventListener('click', e => {
  const j = e.target.closest('[data-jump]'); if (j) { e.preventDefault(); document.getElementById(j.dataset.jump)?.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  const st = e.target.closest('[data-libstar]');
  if (st) { const k = 'lib:' + st.dataset.libstar; if (S.starred[k]) delete S.starred[k]; else S.starred[k] = Date.now(); save(); render(true); }
  const u = e.target.closest('[data-unlib]');
  if (u) {
    const id = u.dataset.unlib, mine = S.userLib.some(x => x.id === id);
    if (mine) { if (!confirm('Delete this entry that you added?')) return; S.userLib = S.userLib.filter(x => x.id !== id); rebuildLib(); }
    else { S.libHidden[id] = Date.now(); toast('Removed. "Show removed" at the bottom brings it back.'); }
    delete S.starred['lib:' + id]; save(); render(true);
  }
  const r = e.target.closest('[data-restore]'); if (r) { delete S.libHidden[r.dataset.restore]; save(); render(true); }
  if (e.target.closest('[data-showhidden]')) { showHidden = !showHidden; render(true); }
});

/* arXiv */
let prevSeen = null; // S.arxivLast as it was when this visit started: papers seen after it are "new"
const followed = a => !S.arxivMuted[a.id];
const visiblePapers = () => ARX.papers.filter(p => p.by.some(id => AMAP.has(id) && followed(AMAP.get(id))));
function newPapers() {
  const since = prevSeen ?? S.arxivLast;
  return visiblePapers().filter(p => since ? p.seen > since : p.published >= daysAgo(7));
}
const AF = { range: null }; // today, week or month. Opens on today, or on the past week when today has nothing
function pageArxiv() {
  setTitle('arXiv');
  if (prevSeen === null) { prevSeen = S.arxivLast || ''; if (ARX.updated && S.arxivLast !== ARX.updated) { S.arxivLast = ARX.updated; save(); } }
  // arXiv dates a paper by its submission, and announces it about a day later, so "Today" covers today and yesterday
  const cuts = { today: daysAgo(1), week: daysAgo(7), month: daysAgo(31) };
  if (!AF.range) AF.range = visiblePapers().some(p => p.published >= cuts.today) ? 'today' : 'week';
  const newIds = new Set(newPapers().map(p => p.id));
  const list = visiblePapers().filter(p => p.published >= cuts[AF.range]);
  // group by submission day
  const days = new Map(); for (const p of list) { if (!days.has(p.published)) days.set(p.published, []); days.get(p.published).push(p); }
  const chip = (k, v, label) => `<button class="chip ${AF[k] === v ? 'on' : ''}" data-af="${k}" data-v="${v}">${label}</button>`;
  const fol = new Set(AUTH.authors.filter(followed).map(a => a.id));
  const isF = (name, p) => p.by.some(id => fol.has(id) && sameName(name, AMAP.get(id)));
  const authorsHTML = p => { const a = p.authors.map(n => isF(n, p) ? `<b>${esc(n)}</b>` : esc(n)); return a.length > 10 ? a.slice(0, 8).join(', ') + `, … (${a.length} authors)` : a.join(', '); };
  const row = p => `<article class="paper ${newIds.has(p.id) ? 'is-new' : ''}">
    <div class="paper-top"><span class="cat">${esc(p.primary)}</span>${p.updated !== p.published ? `<span class="quiet">updated ${fmtDate(p.updated)}</span>` : ''}</div>
    <a class="item-title" href="https://arxiv.org/abs/${p.id}" target="_blank" rel="noopener">${esc(p.title)}</a>
    <div class="item-meta">${authorsHTML(p)}</div>
    <details><summary>Abstract</summary><p>${esc(p.abstract)}</p></details>
    <div class="paper-actions"><a class="pill-sm" href="https://arxiv.org/pdf/${p.id}" target="_blank" rel="noopener">PDF</a>${listBtn('paper', p.id, 'arxiv:' + p.id)}<span class="quiet">${p.id}</span></div>
  </article>`;
  main().innerHTML = `<div class="page narrow">
    <div class="page-head"><div><h1>arXiv</h1><div class="sub">New papers by ${fol.size} people you follow.${ARX.updated ? ` Checked ${fmtDate(ARX.updated)}.` : ' Not fetched yet.'}</div></div>
      <div class="watch-actions"><a class="pill-btn" style="display:inline-flex;align-items:center" href="#/arxiv/authors">Authors</a></div></div>
    <div class="chips">${chip('range', 'today', 'Today')}${chip('range', 'week', 'Past week')}${chip('range', 'month', 'Past month')}</div>
    ${list.length ? [...days.entries()].map(([d, ps]) => `<section class="day"><h3>${fmtDay(d)}</h3>${ps.map(row).join('')}</section>`).join('')
      : `<div class="empty"><h3>No papers in this range</h3><p>${AF.range === 'month' ? 'The list is updated every night.' : 'Try a longer range. The list is updated every night.'}</p></div>`}
  </div>`;
}
function sameName(name, a) {
  if (!a) return false;
  const fold = s => s.normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[.-]/g, ' ').split(/\s+/).filter(Boolean);
  const x = fold(name);
  return (a.match || [a.name]).some(sp => { const y = fold(sp); return x[x.length - 1] === y[y.length - 1] && (x[0] === y[0] || x[0][0] === y[0][0] && (x[0].length === 1 || y[0].length === 1)); });
}
document.addEventListener('click', e => { const b = e.target.closest('[data-af]'); if (b) { AF[b.dataset.af] = b.dataset.v; render(); } });
function pageAuthors() {
  setTitle('arXiv authors');
  const n = id => ARX.papers.filter(p => p.by.includes(id)).length;
  const row = (a, showInst) => `<div class="lib-row">
      <div class="lib-main"><span class="item-title">${esc(a.name)}</span><div class="item-meta">${[showInst ? a.inst : '', a.note].filter(Boolean).map(esc).join(', ')}${showInst || a.note ? ' · ' : ''}${n(a.id)} recent ${n(a.id) === 1 ? 'paper' : 'papers'} · <a href="https://arxiv.org/a/${esc(slug(a.name.split(' ').pop()))}_${esc(a.name[0].toLowerCase())}_1" target="_blank" rel="noopener">arXiv page</a></div></div>
      <button class="pill-sm ${followed(a) ? 'on' : ''}" data-mute="${a.id}">${followed(a) ? '✓ Following' : 'Follow'}</button></div>`;
  const byName = (a, b) => a.name.split(' ').pop().localeCompare(b.name.split(' ').pop());
  const on = AUTH.authors.filter(followed), off = AUTH.authors.filter(a => !followed(a)).sort(byName);
  // institutions with the most followed people first
  const insts = [...new Set(on.map(a => a.inst || 'Other'))].map(i => [i, on.filter(a => (a.inst || 'Other') === i).sort(byName)])
    .sort((x, y) => y[1].length - x[1].length || x[0].localeCompare(y[0]));
  main().innerHTML = `<div class="page narrow">
    <a class="back" href="#/arxiv">← arXiv</a>
    <div class="page-head"><div><h1>Authors</h1></div>
      ${GITHUB_REPO ? `<div class="watch-actions"><a class="pill-btn" style="display:inline-flex;align-items:center" target="_blank" rel="noopener" href="https://github.com/${GITHUB_REPO}/edit/main/data/authors.json">Add or remove authors ↗</a></div>` : ''}</div>
    ${insts.map(([i, l]) => `<section class="lib-topic"><h2>${esc(i)}</h2>${l.map(a => row(a, false)).join('')}</section>`).join('')}
    ${off.length ? `<section class="lib-topic"><h2>Not following</h2>${off.map(a => row(a, true)).join('')}</section>` : ''}
    <p class="quiet">To add someone, add a line to <code>data/authors.json</code> (or ask Claude), and the next nightly run picks them up.</p>
  </div>`;
}
document.addEventListener('click', e => { const b = e.target.closest('[data-mute]'); if (b) { const id = b.dataset.mute; if (S.arxivMuted[id]) delete S.arxivMuted[id]; else S.arxivMuted[id] = true; save(); render(true); } });

/* Seminars */
const prog = id => { const p = S.progress[id]; return p && p.d ? Math.min(1, p.t / p.d) : 0; };
const isWatched = id => !!S.watched[id] || prog(id) > 0.92;
let VTF = { q: '' };
// dates: YouTube gives YYYYMMDD; show month and year only
const vDate = v => { const d = String(v?.date || '').replace(/-/g, ''); return d.length >= 6 ? d.slice(0, 6) : ''; };
const sDate = s => s.videos.map(id => vDate(VMAP.get(id))).filter(Boolean).sort().pop() || '';
const fmtMonth = d => d ? new Date(`${d.slice(0, 4)}-${d.slice(4, 6)}-15T12:00`).toLocaleDateString(undefined, { month: 'short', year: 'numeric' }) : '';
const isStarred = id => !!S.starred[id];
const starBtn = (id, cls = 'star-btn') => `<button class="${cls} ${isStarred(id) ? 'on' : ''}" data-star="${id}" title="${isStarred(id) ? 'Remove the star' : 'Star'}" aria-label="${isStarred(id) ? 'Remove the star' : 'Star'}">${isStarred(id) ? '★' : '☆'}</button>`;
document.addEventListener('click', e => {
  const b = e.target.closest('[data-star]'); if (!b) return;
  e.preventDefault(); e.stopPropagation();
  const id = b.dataset.star; if (S.starred[id]) delete S.starred[id]; else S.starred[id] = Date.now();
  save(); render(true);
});
const isRemoved = id => !!(S.removed && S.removed[id]);
const removeBtn = (id, cls = 'rm-btn') => isRemoved(id)
  ? `<button class="${cls}" data-unremove="${id}" title="Put it back in Seminars">Restore</button>`
  : `<button class="${cls}" data-remove="${id}" title="Remove from Seminars (you can undo this)" aria-label="Remove from Seminars">${cls === 'rm-btn' ? '✕' : 'Remove'}</button>`;
function setRemoved(id, on) {
  if (!S.removed) S.removed = {};
  if (on) S.removed[id] = Date.now(); else delete S.removed[id];
  save(); applyRemoved(); render(true);
}
document.addEventListener('click', e => {
  const r = e.target.closest('[data-remove]'), u = e.target.closest('[data-unremove]'); if (!r && !u) return;
  e.preventDefault(); e.stopPropagation();
  if (u) { setRemoved(u.dataset.unremove, false); return toast('Back in Seminars'); }
  const id = r.dataset.remove, name = VALL.get(id)?.title || VT_ALL.series.find(s => s.id === id)?.title || 'it';
  setRemoved(id, true);
  toast(`Removed “${name.length > 50 ? name.slice(0, 48) + '…' : name}”`, { label: 'Undo', fn: () => setRemoved(id, false) });
});
function cardHTML(v, opts = {}) {
  const p = prog(v.id), s = (opts.list && SERIES.get(opts.list)) || (v.series && SERIES.get(v.series));
  const part = s ? s.videos.indexOf(v.id) + 1 : 0;
  const href = `#/watch/${v.id}${opts.list ? `?list=${opts.list}` : ''}`;
  return `<article class="card">
    <a class="thumb" href="${href}"><img loading="lazy" src="${thumb(v.id)}" alt="">
      <span class="badge-tl">${part ? `<span>Part ${part}/${s.videos.length}</span>` : ''}${isWatched(v.id) ? '<span>✓ Watched</span>' : ''}</span>
      ${v.duration ? `<span class="badge-dur">${fmtDur(v.duration)}</span>` : ''}
      ${p > 0.02 && !isWatched(v.id) ? `<span class="progress"><i style="width:${(p * 100).toFixed(1)}%"></i></span>` : ''}</a>
    ${starBtn(v.id)}${removeBtn(v.id)}
    <div class="card-text"><a href="${href}" class="card-title" title="${esc(v.title)}">${esc(v.title)}</a>
      <div class="card-meta">${esc([fmtMonth(vDate(v)), v.speaker || v.channel].filter(Boolean).join(' · '))}</div>
      ${s && !opts.inSeries ? `<div class="card-meta"><a href="#/seminars/series/${s.id}">${esc(s.title)}</a></div>` : ''}</div>
  </article>`;
}
function seriesCardHTML(s) {
  const vs = s.videos.map(id => VMAP.get(id)).filter(Boolean); if (!vs.length) return '';
  const done = vs.filter(v => isWatched(v.id)).length, total = vs.reduce((a, v) => a + (v.duration || 0), 0);
  const unit = s.kind === 'conference' ? 'talks' : 'lectures';
  return `<article class="card series-card"><a class="thumb" href="#/seminars/series/${s.id}"><img loading="lazy" src="${thumb(vs[0].id)}" alt=""><span class="series-count">${vs.length}<small>${unit}</small></span></a>
    ${starBtn(s.id)}${removeBtn(s.id)}
    <div class="card-text"><a href="#/seminars/series/${s.id}" class="card-title" title="${esc(s.title)}">${esc(s.title)}</a>
      <div class="card-meta">${esc([fmtMonth(sDate(s)), `${Math.max(1, Math.round(total / 3600))} h`].filter(Boolean).join(' · '))}${done ? ` · ${done}/${vs.length} watched` : ''}</div></div></article>`;
}
const SEM_TABS = [['starred-courses', '★ Starred courses'], ['starred-talks', '★ Starred talks'], ['', 'Courses & schools'], ['talks', 'Talks']];
function pageVitube(tab = '') {
  if (!SEM_TABS.some(t => t[0] === tab)) tab = '';
  setTitle(SEM_TABS.find(t => t[0] === tab)[1].replace('★ ', '') + ' · Seminars');
  const terms = VTF.q.toLowerCase().split(/\s+/).filter(Boolean);
  const vHay = v => `${v.title} ${v.channel} ${v.speaker || ''} ${v.series ? SERIES.get(v.series)?.title : ''}`.toLowerCase();
  const sHay = s => `${s.title} ${s.school || ''} ${s.videos.map(id => VMAP.get(id)?.speaker || '').join(' ')}`.toLowerCase();
  const newest = (x, y) => y[0].localeCompare(x[0]);
  const series = VT.series.filter(s => terms.every(t => sHay(s).includes(t))).map(s => [sDate(s), s]).sort(newest).map(x => x[1]);
  const videos = VT.videos.filter(v => terms.every(t => vHay(v).includes(t))).map(v => [vDate(v), v]).sort(newest).map(x => x[1]);
  const count = { '': VT.series.filter(s => !isStarred(s.id)).length, talks: VT.videos.filter(v => !v.series && !isStarred(v.id)).length,
    'starred-courses': VT.series.filter(s => isStarred(s.id)).length, 'starred-talks': VT.videos.filter(v => isStarred(v.id)).length };
  let body;
  if (tab === '' || tab === 'starred-courses') {
    const l = series.filter(s => isStarred(s.id) === (tab === 'starred-courses'));
    body = l.length ? `<div class="grid">${l.map(seriesCardHTML).join('')}</div>`
      : `<div class="empty"><h3>${tab ? 'No starred courses yet' : 'No courses'}</h3><p>${tab ? 'Click ☆ on a course to keep it here.' : 'Try another filter.'}</p></div>`;
  } else {
    const l = tab === 'talks' ? videos.filter(v => !v.series && !isStarred(v.id)) : videos.filter(v => isStarred(v.id));
    body = l.length ? `<div class="grid">${l.map(v => cardHTML(v)).join('')}</div>`
      : `<div class="empty"><h3>${tab === 'talks' ? 'No talks' : 'No starred talks yet'}</h3><p>${tab === 'talks' ? 'Try another filter.' : 'Click ☆ on a talk or a lecture to keep it here.'}</p></div>`;
  }
  main().innerHTML = `<div class="page sem">
    <nav class="sem-nav">${SEM_TABS.map(([id, label]) => `<a class="${id === tab ? 'on' : ''}" href="#/seminars${id ? '/' + id : ''}">${label}<small>${count[id]}</small></a>`).join('')}</nav>
    <div class="sem-main">
      <div class="page-head"><h1>${SEM_TABS.find(t => t[0] === tab)[1]}</h1>
        <input class="filter" id="vtq" type="search" placeholder="Filter by title or speaker" value="${esc(VTF.q)}"></div>
      ${body}
      ${VT.generated || removedCount() ? `<p class="quiet sem-foot">${[VT.generated ? `Last updated ${fmtDate(VT.generated)}` : '', removedCount() ? `<a href="#" data-open="removed">${removedCount()} removed</a>` : ''].filter(Boolean).join(' · ')}</p>` : ''}
    </div></div>`;
  const q = $('#vtq'); q.oninput = () => { VTF.q = q.value; clearTimeout(q.t); q.t = setTimeout(() => { render(true); const n = $('#vtq'); n.focus(); n.setSelectionRange(n.value.length, n.value.length); }, 200); };
}
const removedCount = () => Object.keys(S.removed || {}).filter(id => VALL.has(id) || VT_ALL.series.some(s => s.id === id)).length;
function pageSeries(id) {
  const s = SERIES.get(id);
  if (!s) {
    const r = isRemoved(id) && VT_ALL.series.find(x => x.id === id); if (!r) return notFound();
    setTitle(r.title);
    main().innerHTML = `<div class="page"><a class="back" href="#/seminars">← Seminars</a><div class="empty"><h3>${esc(r.title)}</h3><p>You removed this course from Seminars.</p><p>${removeBtn(id, 'pill-btn')}</p></div></div>`;
    return;
  }
  const vs = s.videos.map(x => VMAP.get(x)).filter(Boolean);
  const next = vs.find(v => !isWatched(v.id)) || vs[0];
  const total = vs.reduce((a, v) => a + (v.duration || 0), 0);
  setTitle(s.title);
  main().innerHTML = `<div class="page"><a class="back" href="#/seminars${isStarred(s.id) ? '/starred-courses' : ''}">← Seminars</a>
    <div class="page-head"><div><h1>${esc(s.title)}</h1><div class="sub">${esc([fmtMonth(sDate(s)), s.school, `${vs.length} ${s.kind === 'conference' ? 'talks' : 'lectures'}`, `${Math.max(1, Math.round(total / 3600))} h`].filter(Boolean).join(' · '))}</div></div>
      <div class="watch-actions">${starBtn(s.id, 'pill-btn star-pill')}${removeBtn(s.id, 'pill-btn')}${next ? `<a class="pill-btn primary" style="display:inline-flex;align-items:center" href="#/watch/${next.id}?list=${s.id}">${vs.some(v => isWatched(v.id)) ? 'Continue' : 'Play all'}</a>` : ''}</div></div>
    <div class="grid">${vs.map(v => cardHTML(v, { list: s.id, inSeries: true })).join('')}</div></div>`;
}

/* watch page & player (from AriTube) */
let player = null, progTimer = null, ytReady = null;
function loadYT() {
  if (ytReady) return ytReady;
  ytReady = new Promise(res => {
    if (window.YT && window.YT.Player) return res();
    window.onYouTubeIframeAPIReady = () => res();
    const s = document.createElement('script'); s.src = 'https://www.youtube.com/iframe_api'; document.head.appendChild(s);
  });
  return ytReady;
}
function destroyPlayer() { clearInterval(progTimer); progTimer = null; try { player && player.destroy(); } catch (e) {} player = null; }
function saveProgress() {
  if (!player || !player.getCurrentTime || !player.__id) return;
  const t = player.getCurrentTime(), d = player.getDuration();
  if (d > 0 && t > 5) { S.progress[player.__id] = { t: Math.round(t), d: Math.round(d), ts: Date.now() }; save(); }
}
function mountPlayer(el, id, onEnd) {
  destroyPlayer();
  const p = S.progress[id]; const start = p && p.d && p.t / p.d < 0.95 ? Math.max(0, p.t - 3) : 0;
  loadYT().then(() => {
    if (!document.body.contains(el)) return;
    player = new YT.Player(el, {
      videoId: id, host: 'https://www.youtube-nocookie.com',
      playerVars: { autoplay: 1, rel: 0, modestbranding: 1, start, playsinline: 1 },
      events: { onStateChange: e => {
        if (e.data === YT.PlayerState.PAUSED) saveProgress();
        if (e.data === YT.PlayerState.ENDED) { S.watched[id] = Date.now(); delete S.progress[id]; save(); onEnd && onEnd(); }
      } }
    });
    player.__id = id;
    progTimer = setInterval(saveProgress, 5000);
  });
}
function miniHTML(v, opts = {}) {
  return `<a class="mini ${opts.current ? 'current' : ''}" href="#/watch/${v.id}${opts.list ? `?list=${opts.list}` : ''}">
    <span class="thumb"><img loading="lazy" src="${thumb(v.id)}" alt="">${v.duration ? `<span class="badge-dur">${fmtDur(v.duration)}</span>` : ''}${prog(v.id) > .02 && !isWatched(v.id) ? `<span class="progress"><i style="width:${prog(v.id) * 100}%"></i></span>` : ''}</span>
    <span><span class="card-title">${opts.n ? `${opts.n}. ` : ''}${esc(v.title)}</span><span class="card-meta">${esc([fmtMonth(vDate(v)), v.speaker || v.channel].filter(Boolean).join(' · '))}${isWatched(v.id) ? ' · ✓' : ''}</span></span>
  </a>`;
}
function upNext(v, s) {
  const seen = new Set([v.id]), out = [];
  const push = arr => arr.forEach(x => { if (x && !seen.has(x.id)) { seen.add(x.id); out.push(x); } });
  if (s) push(s.videos.slice(s.videos.indexOf(v.id) + 1).map(id => VMAP.get(id)));
  push(VT.videos.filter(x => !x.series && x.topics.some(t => v.topics.includes(t)) && !isWatched(x.id)).sort((a, b) => hash(a.id + v.id) - hash(b.id + v.id)).slice(0, 12));
  return out.slice(0, 20);
}
function pageWatch(id, params) {
  const v = VMAP.get(id) || VALL.get(id) || { id, title: 'YouTube video', topics: [], channel: '' };
  const listId = params.get('list') || v.series || null, s = listId && SERIES.get(listId);
  setTitle(v.title);
  const nexts = upNext(v, s);
  main().innerHTML = `<div class="page"><div class="watch">
    <div>
      <div class="player-wrap"><div id="player"></div></div>
      <h1>${esc(v.title)}</h1>
      <div class="watch-meta"><div class="who">${esc([fmtMonth(vDate(v)), v.speaker, v.channel].filter(Boolean).join(' · '))}</div>
        <div class="watch-actions">
          ${starBtn(id, 'pill-btn star-pill')}
          ${listBtn('video', id, 'yt:' + id).replace('pill-sm', 'pill-btn')}
          <button class="pill-btn ${isWatched(id) ? 'on' : ''}" data-wact="watched">${isWatched(id) ? '✓ Watched' : 'Mark watched'}</button>
          <a class="pill-btn" style="display:inline-flex;align-items:center" target="_blank" rel="noopener" href="https://www.youtube.com/watch?v=${id}">YouTube ↗</a>
          ${VALL.has(id) ? removeBtn(id, 'pill-btn') : ''}
        </div></div>
      <div class="info-box">${[v.duration ? fmtDur(v.duration) : '', ...(v.topics || []).map(t => TOPICS.get(t)?.name).filter(Boolean)].filter(Boolean).map(esc).join(' · ')}
        ${s ? `<div style="margin-top:6px">Part ${s.videos.indexOf(id) + 1} of <a href="#/seminars/series/${s.id}">${esc(s.title)}</a></div>` : ''}</div>
    </div>
    <aside>
      ${s ? `<div class="playlist"><div class="playlist-head"><b>${esc(s.title)}</b><span>${s.videos.indexOf(id) + 1} / ${s.videos.length}</span></div>
        <div class="playlist-body side-list">${s.videos.map((x, i) => VMAP.get(x) ? miniHTML(VMAP.get(x), { list: s.id, current: x === id, n: i + 1 }) : '').join('')}</div></div>` : ''}
      <div class="row-title" style="margin-top:0"><h2>Up next</h2><label class="toggle"><input type="checkbox" id="autoplay" ${S.autoplay ? 'checked' : ''}> Autoplay</label></div>
      <div class="side-list">${nexts.map(x => miniHTML(x, { list: s && s.videos.includes(x.id) ? s.id : '' })).join('')}</div>
    </aside>
  </div></div>`;
  const cur = $('.mini.current'); if (cur) cur.parentElement.scrollTop = cur.offsetTop - cur.parentElement.offsetTop - 60;
  $('#autoplay').onchange = e => { S.autoplay = e.target.checked; save(); };
  mountPlayer($('#player'), id, () => {
    if (!S.autoplay || !nexts[0]) return;
    const n = nexts[0]; location.hash = `#/watch/${n.id}${s && s.videos.includes(n.id) ? `?list=${s.id}` : ''}`;
  });
}
document.addEventListener('click', e => {
  const b = e.target.closest('[data-wact]'); if (!b) return;
  const id = location.hash.match(/watch\/([\w-]{11})/)[1];
  const w = isWatched(id); if (w) { delete S.watched[id]; delete S.progress[id]; } else S.watched[id] = Date.now();
  b.classList.toggle('on', !w); b.textContent = !w ? '✓ Watched' : 'Mark watched'; save();
});
function notFound() { setTitle('Not found'); main().innerHTML = `<div class="empty"><h3>Page not found</h3><p><a href="#/" style="color:var(--accent)">Back to the desk</a></p></div>`; }

/* ---------------- modals ---------------- */
async function lookup(s) {
  const ax = parseArxiv(s), doi = !ax && parseDOI(s), yt = !ax && !doi && parseYT(s);
  if (ax || doi) {
    const r = await fetch(`https://api.openalex.org/works/doi:${encodeURIComponent(ax ? `10.48550/arXiv.${ax}` : doi)}`);
    if (!r.ok) return ax ? { id: 'arxiv:' + ax, kind: 'paper', url: `https://arxiv.org/abs/${ax}` } : { id: 'doi:' + doi, kind: 'paper', url: `https://doi.org/${doi}` };
    const d = await r.json();
    return { id: ax ? 'arxiv:' + ax : 'doi:' + doi, kind: 'paper', title: d.display_name || d.title, authors: shortAuthors((d.authorships || []).map(a => a.author?.display_name).filter(Boolean), 4), year: d.publication_year, url: ax ? `https://arxiv.org/abs/${ax}` : `https://doi.org/${doi}` };
  }
  if (yt) {
    const v = VMAP.get(yt); if (v) return itemFromVideo(v);
    try { const r = await fetch(`https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=${yt}`); const d = await r.json(); return { id: 'yt:' + yt, kind: 'video', title: d.title, authors: d.author_name, url: `https://www.youtube.com/watch?v=${yt}` }; }
    catch (e) { return { id: 'yt:' + yt, kind: 'video', url: `https://www.youtube.com/watch?v=${yt}` }; }
  }
  if (/^https?:\/\//.test(s.trim())) return { id: 'url:' + s.trim(), kind: 'link', url: s.trim() };
  return null;
}
function openModal(kind, arg) {
  const body = $('#modalBody');
  const close = () => { $('#modal').hidden = true; };
  $('#modalClose').onclick = close;
  $('#modal').onclick = e => { if (e.target.id === 'modal') close(); };
  const projOpts = sel => projects().map(p => `<option value="${p.id}" ${p.id === sel ? 'selected' : ''}>${esc(p.title)}</option>`).join('');

  if (kind === 'to-list') {
    const it = arg, already = new Set(inProjects(it.id).map(p => p.id));
    body.innerHTML = `<h2>Add to a reading list</h2><p>${esc(it.title)}</p>
      <form id="fTo"><div class="pick-list">${projects().map(p => `<label><input type="checkbox" name="p" value="${p.id}" ${already.has(p.id) ? 'checked disabled' : ''}> ${esc(p.title)}${already.has(p.id) ? ' <small>(already there)</small>' : ''}</label>`).join('')}</div>
      <div class="field"><label>Section (optional)</label><input name="section" list="secList2" placeholder="A heading inside the reading list"><datalist id="secList2">${[...new Set(projects().flatMap(sectionNames))].map(n => `<option value="${esc(n)}">`).join('')}</datalist></div>
      <div class="field"><label>Note (optional)</label><input name="note" placeholder="Why it matters, which part to read…"></div>
      <div class="form-actions"><button type="button" class="pill-btn" data-close>Cancel</button><button class="pill-btn primary">Add</button></div></form>`;
    $('#fTo').onsubmit = e => {
      e.preventDefault();
      const ps = [...e.target.querySelectorAll('input[name=p]:checked:not(:disabled)')].map(x => x.value);
      if (!ps.length) return toast('Pick a project');
      const note = e.target.note.value.trim(), section = e.target.section.value.trim();
      ps.forEach(pid => addItem(pid, { ...it, ...(note ? { note } : {}), ...(section ? { section } : {}) }));
      close(); render(true);
    };
  }
  if (kind === 'add-item') {
    body.innerHTML = `<h2>Add to a reading list</h2><p>Paste an arXiv link or ID, a DOI, a YouTube link or any web address. The title and authors are filled in when possible.</p>
      <form id="fItem">
        <div class="field"><label>Link, arXiv ID or DOI</label><input name="src" placeholder="e.g. 2001.08361 or https://arxiv.org/abs/2001.08361" autofocus><span class="hint" id="lkHint"></span></div>
        <div class="field"><label>Title</label><input name="title" required></div>
        <div class="field"><label>Authors</label><input name="authors" placeholder="First Last, First Last"></div>
        <div class="row2"><div class="field"><label>Year</label><input name="year" inputmode="numeric"></div>
          <div class="field"><label>Kind</label><select name="kind">${Object.entries(KINDS).map(([k, n]) => `<option value="${k}">${n}</option>`).join('')}</select></div></div>
        <div class="field"><label>Project</label><select name="pid">${projOpts(arg)}</select></div>
        <div class="field"><label>Section (optional)</label><input name="section" list="secList" placeholder="A heading inside the reading list"><datalist id="secList"></datalist></div>
        <div class="field"><label>Note (optional)</label><input name="note"></div>
        <div class="form-actions"><button type="button" class="pill-btn" data-close>Cancel</button><button class="pill-btn primary">Add</button></div>
      </form>`;
    const f = $('#fItem'); let found = null;
    const fillSecs = () => { $('#secList').innerHTML = sectionNames(proj(f.pid.value)).map(n => `<option value="${esc(n)}">`).join(''); };
    f.pid.onchange = fillSecs; fillSecs();
    const go = async () => {
      const s = f.src.value.trim(); if (!s) return;
      $('#lkHint').textContent = 'Looking it up…';
      try { found = await lookup(s); } catch (e) { found = null; }
      if (!found) { $('#lkHint').textContent = 'Not recognised. Fill in the fields by hand.'; return; }
      $('#lkHint').textContent = found.title ? '✓ Found' : 'No details found. Fill in the title by hand.';
      if (found.title) f.title.value = found.title;
      if (found.authors) f.authors.value = found.authors;
      if (found.year) f.year.value = found.year;
      f.kind.value = found.kind;
    };
    f.src.addEventListener('change', go); f.src.addEventListener('paste', () => setTimeout(go, 0));
    f.onsubmit = e => {
      e.preventDefault();
      const src = f.src.value.trim();
      const id = found?.id || (src ? 'url:' + src : 'own:' + slug(f.title.value) + '-' + Date.now().toString(36));
      const ok = addItem(f.pid.value, { id, kind: f.kind.value, title: f.title.value.trim(), authors: f.authors.value.trim(), year: +f.year.value || null, url: found?.url || (/^https?:/.test(src) ? src : ''), ...(f.note.value.trim() ? { note: f.note.value.trim() } : {}), ...(f.section.value.trim() ? { section: f.section.value.trim() } : {}) });
      if (ok) { close(); location.hash === `#/projects/${f.pid.value}` ? render(true) : (location.hash = `#/projects/${f.pid.value}`); }
    };
  }
  if (kind === 'item-section') {
    // choose a section from a list of the project's sections, or make a new one
    const { pid, iid } = arg, p = proj(pid), it = p.items.find(i => i.id === iid);
    const names = sectionNames(p), cur = it.section || '';
    body.innerHTML = `<h2>Section</h2><p>${esc(it.title)}</p>
      <form id="fSec"><div class="field"><label for="secPick">Put it in</label><select name="pick" id="secPick">
        <option value="" ${cur ? '' : 'selected'}>No section</option>
        ${names.map(n => `<option value="${esc(n)}" ${n === cur ? 'selected' : ''}>${esc(n)}</option>`).join('')}
        <option value="__new">New section…</option></select></div>
      <div class="field" id="secNewF" hidden><label for="secNew">Name of the new section</label><input name="fresh" id="secNew" placeholder="e.g. Background"></div>
      <div class="form-actions"><button type="button" class="pill-btn" data-close>Cancel</button><button class="pill-btn primary">Save</button></div></form>`;
    const f = $('#fSec'), showNew = () => { const on = f.pick.value === '__new'; $('#secNewF').hidden = !on; f.fresh.required = on; if (on) f.fresh.focus(); };
    f.pick.onchange = showNew;
    f.pick.setAttribute('autofocus', '');
    f.onsubmit = e => {
      e.preventDefault();
      const name = (f.pick.value === '__new' ? f.fresh.value : f.pick.value).trim();
      const items = proj(pid).items.map(x => x.id === iid ? { ...x, section: name || undefined } : x);
      if (name && !(proj(pid).sections || []).includes(name)) S.projects[pid].sections = [...(proj(pid).sections || []), name];
      setItems(pid, items); close(); render(true);
    };
  }
  if (kind === 'move-item') {
    const { pid, iid } = arg, p = proj(pid), it = p.items.find(i => i.id === iid);
    body.innerHTML = `<h2>Move to another project</h2><p>${esc(it.title)}</p>
      <form id="fMove"><div class="field"><select name="to">${projects().filter(q => q.id !== pid).map(q => `<option value="${q.id}">${esc(q.title)}</option>`).join('')}</select></div>
      <label class="toggle"><input type="checkbox" name="copy"> Keep it in “${esc(p.title)}” too</label>
      <div class="form-actions"><button type="button" class="pill-btn" data-close>Cancel</button><button class="pill-btn primary">Move</button></div></form>`;
    $('#fMove').onsubmit = e => {
      e.preventDefault();
      if (addItem(e.target.to.value, it) && !e.target.copy.checked) setItems(pid, proj(pid).items.filter(i => i.id !== iid));
      close(); render(true);
    };
  }
  if (kind === 'new-project' || kind === 'edit-project') {
    const p = kind === 'edit-project' ? proj(arg) : null;
    body.innerHTML = `<h2>${p ? 'Edit project' : 'New project'}</h2>
      <form id="fProj"><div class="field"><label>Title</label><input name="title" required value="${esc(p?.title || '')}" autofocus></div>
      <div class="field"><label>One-line description</label><textarea name="blurb" rows="2">${esc(p?.blurb || '')}</textarea></div>
      <div class="form-actions">${p ? '<button type="button" class="pill-btn danger" id="delProj">Delete project</button><span style="flex:1"></span>' : ''}<button type="button" class="pill-btn" data-close>Cancel</button><button class="pill-btn primary">Save</button></div></form>`;
    $('#fProj').onsubmit = e => {
      e.preventDefault();
      const title = e.target.title.value.trim(), blurb = e.target.blurb.value.trim();
      if (p) S.projects[p.id] = { ...S.projects[p.id], title, blurb };
      else { let id = slug(title) || 'project'; while (S.projects[id]) id += '-2'; S.projects[id] = { title, blurb, order: projects().length, items: [] }; arg = id; }
      save(); close(); location.hash === `#/projects/${arg}` ? render(true) : (location.hash = `#/projects/${arg}`);
    };
    if (p) $('#delProj').onclick = () => {
      if (!confirm(`Delete “${p.title}” and its reading list of ${p.items.length} items? This can’t be undone.`)) return;
      delete S.projects[p.id]; save(); close(); location.hash = '#/projects';
    };
  }
  if (kind === 'add-lib') {
    const lk = LIB_TABS.some(t => t[1] === arg) ? arg : 'notes';
    body.innerHTML = `<h2>Add ${{ notes: 'lecture notes', book: 'a textbook', problems: 'an open-problems or position paper', blog: 'a blog post' }[lk]}</h2><p>It is saved to your own list${CLOUD.user ? ' and synced' : ' in this browser'}.</p>
      <form id="fLib"><div class="field"><label>Title</label><input name="title" required autofocus></div>
      <div class="field"><label>Authors</label><input name="authors"></div>
      <div class="row2"><div class="field"><label>Year</label><input name="year" inputmode="numeric"></div>
        <div class="field"><label>Topic</label><select name="topic">${LIB.topics.map(t => `<option value="${t.id}">${esc(t.name)}</option>`).join('')}</select></div></div>
      <div class="field"><label>Link</label><input name="url" type="url" placeholder="https://…"></div>
      <div class="field"><label>One line on what it is (optional)</label><input name="blurb"></div>
      <div class="form-actions"><button type="button" class="pill-btn" data-close>Cancel</button><button class="pill-btn primary">Add</button></div></form>`;
    $('#fLib').onsubmit = e => {
      e.preventDefault(); const f = e.target;
      S.userLib.push({ id: 'u-' + slug(f.title.value).slice(0, 40) + '-' + Date.now().toString(36), kind: lk, title: f.title.value.trim(), authors: f.authors.value.trim(), year: +f.year.value || null, topic: f.topic.value, url: f.url.value.trim(), blurb: f.blurb.value.trim() });
      save(); rebuildLib(); close(); render(true); toast('Added');
    };
  }
  if (kind === 'removed') {
    const draw = () => {
      const rows = Object.entries(S.removed || {}).sort((a, b) => b[1] - a[1]).map(([id]) => {
        const v = VALL.get(id), s = !v && VT_ALL.series.find(x => x.id === id); if (!v && !s) return '';
        const t = v ? v.title : s.title, meta = v ? [fmtMonth(vDate(v)), v.speaker || v.channel].filter(Boolean).join(' · ') : `Course · ${s.videos.length} lectures`;
        return `<div class="rm-row"><div><a href="${v ? `#/watch/${id}` : `#/seminars/series/${id}`}" data-close>${esc(t)}</a><div class="card-meta">${esc(meta)}</div></div><button class="pill-btn" data-restore="${id}">Restore</button></div>`;
      }).join('');
      body.innerHTML = `<h2>Removed from Seminars</h2><p>Videos and courses you removed. They stay hidden on all your devices${CLOUD.user ? '' : ' once you sign in'}, also after the catalog is updated.</p>${rows || '<p class="quiet">Nothing removed.</p>'}`;
      body.querySelectorAll('[data-restore]').forEach(b => b.onclick = () => { setRemoved(b.dataset.restore, false); draw(); });
    };
    draw();
  }
  if (kind === 'backup') {
    body.innerHTML = `<h2>Back up / restore</h2><p>Download a copy of your reading lists, video progress and arXiv settings. Restoring adds the backup to what is already here; nothing is lost.</p>
      <div class="form-actions" style="justify-content:flex-start"><button class="pill-btn primary" id="dl">Download backup</button><label class="pill-btn" style="display:inline-flex;align-items:center">Restore from file<input type="file" id="ul" accept="application/json" hidden></label></div>`;
    $('#dl').onclick = () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(S, null, 1)], { type: 'application/json' })); a.download = `desk-backup-${todayISO()}.json`; a.click(); };
    $('#ul').onchange = async e => {
      let d; try { d = JSON.parse(await e.target.files[0].text()); } catch (err) { return toast('Could not read that file'); }
      S = Object.assign(defaults(), SyncCore.union(SyncCore.pick(d), SyncCore.pick(S)));
      persist(); save(); rebuildLib(); applyRemoved(); close(); render(); toast('Backup restored');
    };
  }
  $('#modal').hidden = false;
  setTimeout(() => body.querySelector('[autofocus]')?.focus(), 30);
}
document.addEventListener('click', e => {
  if (e.target.closest('[data-close]')) { $('#modal').hidden = true; }
  const o = e.target.closest('[data-open]'); if (o) { e.preventDefault(); openModal(o.dataset.open, o.dataset.arg); }
});

/* ---------------- interface for cloud.js ---------------- */
function refresh() { rebuildLib(); applyRemoved(); const r = (location.hash || '#/').split(/[/?]/)[1]; if (r === 'watch') { renderTabs(r); renderAccount(); } else render(true); }
window.App = {
  getState: () => S,
  replaceState(st) { S = Object.assign(defaults(), st); if (!S.projects) S.projects = {}; persist(); refresh(); },
  resetState() { S = defaults(); S.projects = null; persist(); location.reload(); },
  setUser(u) { CLOUD.user = u; CLOUD.status = u ? CLOUD.status : 'off'; renderAccount(); },
  setSyncStatus(st) { CLOUD.status = st; renderAccount(); },
  cloudReady() { CLOUD.available = true; renderAccount(); },
  toast,
};

/* ---------------- router ---------------- */
let lastRoute = '';
function render(keepScroll) {
  const h = location.hash || '#/';
  const [path, qs] = h.slice(1).split('?'); const params = new URLSearchParams(qs || '');
  const parts = path.split('/').filter(Boolean);
  if (parts[0] !== 'watch') destroyPlayer();
  if (h !== lastRoute) PF = 'all'; // each project page opens on "All"
  renderTabs(parts[0]); renderAccount();
  const sc = scrollY;
  switch (parts[0]) {
    case undefined: pageDesk(); break;
    case 'projects': parts[1] ? pageProject(parts[1]) : pageProjects(); break;
    case 'notes': pageNotes(parts[1], parts[2]); break;
    case 'arxiv': parts[1] === 'authors' ? pageAuthors() : pageArxiv(); break;
    case 'seminars': case 'vitube': parts[1] === 'series' ? pageSeries(parts[2]) : pageVitube(parts[1] || ''); break;
    case 'watch': pageWatch(parts[1], params); break;
    default: notFound();
  }
  if (keepScroll && h === lastRoute) scrollTo(0, sc); else if (h !== lastRoute) scrollTo(0, 0);
  lastRoute = h;
}
addEventListener('hashchange', () => render());
addEventListener('beforeunload', saveProgress);
document.addEventListener('visibilitychange', () => { if (document.hidden) saveProgress(); });

$('#brandName').textContent = SITE_NAME;
$('#themeBtn').onclick = () => {
  const dark = matchMedia('(prefers-color-scheme: dark)').matches;
  const cur = document.documentElement.dataset.theme || (dark ? 'dark' : 'light');
  const next = cur === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme = next;
  try { localStorage.setItem('vi:theme', next); } catch (e) {}
};
document.addEventListener('keydown', e => {
  if (e.target.matches('input, textarea, select')) { if (e.key === 'Escape') e.target.blur(); return; }
  if (e.key === 'Escape' && !$('#modal').hidden) $('#modal').hidden = true;
});

loadData().then(() => render());
})();
