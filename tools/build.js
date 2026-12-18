// Builds data/<sid>.json from src/<sid>/meta.json and src/<sid>/NN.json chapter files,
// generates the mock papers, validates everything, and rewrites data/subjects.json.
// Usage: node tools/build.js            (all subjects in src/)
//        node tools/build.js phy chem   (only these)
'use strict';
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');
const AR_OPTS = [
  'Both A and R are true, and R is the correct explanation of A.',
  'Both A and R are true, but R is not the correct explanation of A.',
  'A is true, but R is false.',
  'A is false, but R is true.',
];
// q.t (optional) puts a question in a named pool, e.g. English 'rc' or 'gram'; mock sections draw from it by kind.
const TAG = q => q.t ? q.t : q.k === 'ar' ? 'ar' : q.k === 'w' ? (q.cb ? 'cb' : 'w' + q.m) : q.k;
let errors = 0;
const err = (...a) => { errors++; console.error('ERROR', ...a); };

function rng(seed) { let x = seed >>> 0 || 1; return () => { x ^= x << 13; x >>>= 0; x ^= x >> 17; x ^= x << 5; x >>>= 0; return x / 4294967296; }; }

function buildSubject(sid) {
  const dir = path.join(ROOT, 'src', sid);
  const meta = JSON.parse(fs.readFileSync(path.join(dir, 'meta.json'), 'utf8'));
  const files = fs.readdirSync(dir).filter(f => /^\d\d\.json$/.test(f)).sort();
  const chapters = [], bank = [];
  for (const f of files) {
    let c;
    try { c = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')); } catch (e) { err(sid, f, 'bad JSON', e.message); continue; }
    if (c.n !== +f.slice(0, 2)) err(sid, f, 'chapter number mismatch');
    chapters.push({n: c.n, name: c.name, notes: c.notes});
    if (!Array.isArray(c.notes) || c.notes.length < 3) err(sid, f, 'needs notes');
    const cnt = {};
    for (const raw of c.qs) {
      const q = {...raw};
      const tag = TAG(q); cnt[tag] = (cnt[tag] || 0) + 1;
      const id = `${sid}-${String(c.n).padStart(2, '0')}-${tag}-${String(cnt[tag]).padStart(2, '0')}`;
      let out;
      if (q.k === 'ar') {
        if (!q.A || !q.R || !(q.a >= 0 && q.a <= 3)) err(id, 'bad AR');
        out = {id, ch: c.n, k: 'mcq', ar: 1, m: 1, q: 'Assertion (A): ' + q.A + '\nReason (R): ' + q.R, o: AR_OPTS, a: q.a, x: q.x};
      } else if (q.k === 'mcq') {
        if (!Array.isArray(q.o) || q.o.length !== 4 || !(q.a >= 0 && q.a <= 3)) err(id, 'bad MCQ');
        if (new Set(q.o).size !== 4) err(id, 'duplicate options');
        out = {id, ch: c.n, k: 'mcq', m: 1, q: q.q, o: q.o, a: q.a, x: q.x};
      } else if (q.k === 'vsa') {
        if (!q.a) err(id, 'vsa needs a');
        out = {id, ch: c.n, k: 'vsa', m: 1, q: q.q, a: q.a, x: q.x, kw: q.kw || [q.a]};
      } else if (q.k === 'w') {
        if (![2, 3, 4, 5, 6, 8, 10].includes(q.m)) err(id, 'bad marks', q.m);
        if (q.cb && q.m !== 4) err(id, 'case-based must be 4 marks');
        if (!Array.isArray(q.pts) || !q.pts.length) err(id, 'w needs pts');
        out = {id, ch: c.n, k: 'w', m: q.m, q: q.q, pts: q.pts};
        if (q.cb) out.cb = 1;
        if (q.sol) out.sol = q.sol;
      } else { err(id, 'unknown kind', q.k); continue; }
      if (!out.q || typeof out.q !== 'string') err(id, 'missing question text');
      if (q.t) { if (!/^[a-z]+$/.test(q.t)) err(id, 'bad tag', q.t); out.t = q.t; }
      if (q.nomock) out.nomock = true;
      for (const k of Object.keys(out)) if (out[k] === undefined) delete out[k];
      bank.push(out);
    }
  }
  // chapter weights from unit marks
  const wt = {};
  for (const u of meta.units) for (const n of u.chs) wt[n] = u.marks / u.chs.length;
  for (const c of chapters) if (!wt[c.n]) err(sid, 'chapter', c.n, 'has no unit weight');
  const total = meta.paper.secs.reduce((a, s) => a + (s.attempt || s.count) * s.m, 0);
  if (total !== meta.paper.total) err(sid, 'paper sections add to', total, 'not', meta.paper.total);

  // mocks
  const R = rng([...sid].reduce((a, ch) => a * 31 + ch.charCodeAt(0), 7));
  const used = new Map();
  const pool = {};
  for (const q of bank) if (!q.nomock) { const t = q.t || (q.ar ? 'ar' : TAG(q)); (pool[t] = pool[t] || []).push(q); }
  const mocks = [];
  for (let i = 1; i <= (meta.mocks || 20); i++) {
    const inMock = new Set(), chUse = {};
    const secs = [];
    for (const s of meta.paper.secs) {
      const cands = pool[s.kind] || [];
      if (cands.length < s.count) err(sid, 'not enough', s.kind, 'questions for a mock:', cands.length, '<', s.count);
      const qs = [];
      for (let j = 0; j < s.count; j++) {
        const avail = cands.filter(q => !inMock.has(q.id));
        if (!avail.length) break;
        const chs = [...new Set(avail.map(q => q.ch))];
        const w = chs.map(n => (wt[n] || 1) / (1 + 2 * (chUse[n] || 0)));
        let r = R() * w.reduce((a, b) => a + b, 0), pick = chs[0];
        for (let k = 0; k < chs.length; k++) { r -= w[k]; if (r <= 0) { pick = chs[k]; break; } }
        const inCh = avail.filter(q => q.ch === pick);
        const minUse = Math.min(...inCh.map(q => used.get(q.id) || 0));
        const best = inCh.filter(q => (used.get(q.id) || 0) === minUse);
        const q = best[Math.floor(R() * best.length)];
        qs.push(q.id); inMock.add(q.id); used.set(q.id, (used.get(q.id) || 0) + 1); chUse[q.ch] = (chUse[q.ch] || 0) + 1;
      }
      secs.push({part: s.part, title: s.title, instr: '', attempt: s.attempt || null, m: s.m, qs});
    }
    mocks.push({id: `${sid}-m${String(i).padStart(2, '0')}`, title: `Mock exam ${i}`, secs});
  }
  const byId = new Set(bank.map(q => q.id));
  if (byId.size !== bank.length) err(sid, 'duplicate ids');
  for (const m of mocks) for (const s of m.secs) for (const id of s.qs) if (!byId.has(id)) err(m.id, 'missing', id);
  for (const c of chapters) if (!bank.some(q => q.ch === c.n)) err(sid, 'chapter', c.n, 'has no questions');

  const data = {id: sid, chapters, bank, mocks, paper: {total: meta.paper.total, minutes: meta.paper.minutes, note: meta.paper.note}};
  fs.writeFileSync(path.join(ROOT, 'data', sid + '.json'), JSON.stringify(data));
  const kinds = {}; for (const q of bank) { const t = q.t || (q.ar ? 'ar' : TAG(q)); kinds[t] = (kinds[t] || 0) + 1; }
  const maxUse = Math.max(0, ...used.values());
  console.log(`${sid}: ${chapters.length} chapters, ${bank.length} questions`, JSON.stringify(kinds), `mocks ${mocks.length}, most reused question appears in ${maxUse} mocks`);
  return {meta, chapters, bank};
}

const all = JSON.parse(fs.readFileSync(path.join(ROOT, 'src', 'subjects.json'), 'utf8'));
const only = process.argv.slice(2);
for (const s of all) {
  const sd = path.join(ROOT, 'src', s.id);
  const has = fs.existsSync(path.join(sd, 'meta.json')) && fs.readdirSync(sd).some(f => /^\d\d\.json$/.test(f));
  if (!has) { s.ready = false; continue; }
  if (only.length && !only.includes(s.id)) { s.ready = fs.existsSync(path.join(ROOT, 'data', s.id + '.json')); continue; }
  const r = buildSubject(s.id);
  s.ready = !!r.bank.length && !s.draft;
}
fs.writeFileSync(path.join(ROOT, 'data', 'subjects.json'), JSON.stringify(all.map(({draft, ...s}) => s), null, 1));
if (errors) { console.error(errors + ' error(s)'); process.exit(1); }
console.log('OK');
