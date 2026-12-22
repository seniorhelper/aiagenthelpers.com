// Content linter: node _build/lint.mjs [files]. Checks the fragment format in BRIEF.md.
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const dir = path.join(path.dirname(fileURLToPath(import.meta.url)), 'content');
const files = process.argv.length > 2 ? process.argv.slice(2) : fs.readdirSync(dir).filter(f => f.endsWith('.html')).map(f => path.join(dir, f));
const PAGES = new Set(('/ /ai-agent-setup/ /ai-agent-support/ /managed-ai-agents/ /ai-agent-security/ /ai-agent-integration/ /ai-consultant-for-small-business/ /ai-automation-services/ /ai-agent-training/ /ai-agent-cost/ /ai-receptionist-for-small-business/ /openclaw-setup/ /ai-agent-checkup/ /contact/ /about/ /privacy/ /terms/ /industries/ /guides/ ' +
  ['ai-for-hvac-companies','ai-for-law-firms','ai-for-accountants','ai-for-insurance-agents','ai-agents-for-real-estate','ai-for-dentists'].map(s => `/industries/${s}/`).join(' ') + ' ' +
  ['ai-agent-vs-chatbot','ai-agent-examples','how-to-set-up-an-ai-agent','why-ai-agents-fail','ai-agent-testing','prompt-injection','is-openclaw-safe','ai-policy-template'].map(s => `/guides/${s}/`).join(' ')).split(' '));
const words = s => s.replace(/<[^>]+>/g, ' ').trim().split(/\s+/).filter(Boolean).length;
let bad = 0;
for (let f of files) {
  if (!fs.existsSync(f)) f = path.join(dir, path.basename(f));
  const s = fs.readFileSync(f, 'utf8'), e = [], w = [];
  const m = s.match(/^\s*<!--meta\s*([\s\S]*?)-->/); let d;
  try { d = JSON.parse(m[1]); } catch (x) { console.log('FAIL', path.basename(f), 'meta JSON:', x.message); bad++; continue; }
  const body = s.slice(m.index + m[0].length);
  for (const k of ['path','type','title','desc','crumb','h1','answer','topic','cta_h','cta_p','faqs','related']) if (!d[k]) e.push('missing ' + k);
  if (e.length) { console.log('FAIL', path.basename(f), e.join('; ')); bad++; continue; }
  if (d.title.length > 60) e.push('title ' + d.title.length); if (d.desc.length > 155) e.push('desc ' + d.desc.length);
  const a = words(d.answer); if (a < 35 || a > 65) e.push('answer words ' + a);
  if (!PAGES.has(d.path)) e.push('path not in map');
  if (d.faqs.length < 5) e.push('faqs ' + d.faqs.length); if (d.related.length !== 3) e.push('related must be 3');
  for (const q of d.faqs) { const n = words(q.a); if (n < 30 || n > 125) w.push(`faq "${q.q.slice(0, 30)}" ${n} words`); }
  const n = words(body); if (n < 850) e.push('body words ' + n); if (n > 1900) w.push('long ' + n);
  if (/<h1|style=|<script|<img|<form|<button/i.test(body)) e.push('forbidden tag/style');
  if (!/<table|class="steps"/.test(body)) e.push('needs a table or steps');
  if (/<table/.test(body) && (body.match(/<table/g).length > (body.match(/class="tbl"/g) || []).length)) e.push('unwrapped table');
  const hs = [...body.matchAll(/<h([2-6])/g)].map(x => +x[1]); let p = 1; for (const h of hs) { if (h > p + 1) e.push('heading skip h' + p + '->h' + h); p = h; }
  const all = body + d.faqs.map(q => q.a).join(' ') + d.related.map(r => `<a href="${r[0]}">`).join('');
  let inn = 0; for (const [, h] of all.matchAll(/href="([^"]+)"/g)) { if (h.startsWith('/')) { inn++; if (!PAGES.has(h.split('#')[0])) e.push('bad link ' + h); } else if (!/^https:\/\//.test(h)) e.push('bad href ' + h); if (/\.html/.test(h) && h.startsWith('/')) e.push('.html link'); }
  for (const t of ['section','table','ol','ul','div','p','li','aside','a','pre','h2','h3']) { const o = (body.match(new RegExp(`<${t}[\\s>]`, 'g')) || []).length, c = (body.match(new RegExp(`</${t}>`, 'g')) || []).length; if (o !== c) e.push(`unbalanced <${t}> ${o}/${c}`); }
  const txt = (body + d.answer + JSON.stringify(d.faqs));
  if (/\[CONFIRM|lorem|TODO/i.test(txt)) e.push('placeholder'); if (/game-?changer|revolutioni|in today's|seamless|cutting-edge|unlock the|#1\b/i.test(txt)) e.push('hype words');
  const dash = (txt.match(/—/g) || []).length; if (dash > 3) w.push('em dashes ' + dash);
  if (e.length) bad++;
  console.log(e.length ? 'FAIL' : 'PASS', path.basename(f), n + 'w', 'in:' + inn, e.join('; '), w.length ? '| warn: ' + w.join('; ') : '');
}
process.exit(bad ? 1 : 0);
