"""Custom web UI for the fork-I project (AI Quiz & Question Paper Generator).
Served by the n8n main workflow through Respond to Webhook. Apple-like light glass, responsive, no emoji/icons on buttons."""
import json as _json
from ui_b import page

N8N = "https://n8n.saizul.com"
API = N8N + "/webhook/quiz-generator-api"
REPO = "https://github.com/saizul/n8n-ai-quiz-question-paper-generator"

SAMPLES = [
    {"label": "Water cycle (English)", "title": "Chapter test: The water cycle", "level": "Class 6, General Science", "text":
     "Water moves between the sea, the air and the land all the time. This movement is called the water cycle. The Sun gives the energy that drives the water cycle.\n"
     "When the Sun heats a river or the sea, some liquid water turns into an invisible gas called water vapour. This change is called evaporation. Plants also release water vapour from tiny holes in their leaves, and this is called transpiration.\n"
     "Warm air carries the vapour upward. High above the ground the air is colder, so the vapour cools and turns back into tiny drops of water. This change is called condensation. Millions of these drops float together and form a cloud.\n"
     "The drops join and grow heavier. When they are too heavy to float, they fall as rain, snow or hail. All of these are called precipitation.\n"
     "Some of the rain flows over the land into rivers, and this is called runoff. Some of it soaks into the soil and becomes groundwater. People reach groundwater with wells and tube wells. In the end most of the water returns to the sea, and the cycle starts again."},
    {"label": "Photosynthesis (Bangla)", "title": "অধ্যায় পরীক্ষা: সালোকসংশ্লেষণ", "level": "সপ্তম শ্রেণি, বিজ্ঞান", "text":
     "সবুজ উদ্ভিদ নিজের খাদ্য নিজেই তৈরি করে। যে প্রক্রিয়ায় উদ্ভিদ সূর্যের আলো ব্যবহার করে খাদ্য তৈরি করে তাকে সালোকসংশ্লেষণ বলে। এই কাজ প্রধানত গাছের পাতায় ঘটে।\n"
     "পাতার কোষের যে ছোট অংশে এই খাদ্য তৈরি হয় তার নাম ক্লোরোপ্লাস্ট। ক্লোরোপ্লাস্টের ভেতরের সবুজ রঞ্জকের নাম ক্লোরোফিল। ক্লোরোফিল সূর্যের আলো থেকে শক্তি শোষণ করে।\n"
     "উদ্ভিদ মূলের সাহায্যে মাটি থেকে পানি নেয়। পাতার ছোট ছিদ্র দিয়ে বাতাসের কার্বন ডাই-অক্সাইড ভেতরে ঢোকে। এই ছিদ্রগুলোকে পত্ররন্ধ্র বলে।\n"
     "আলোর শক্তিতে পানি ও কার্বন ডাই-অক্সাইড থেকে গ্লুকোজ তৈরি হয়। এ সময় উপজাত হিসেবে অক্সিজেন বের হয়। মানুষ ও অন্যান্য প্রাণী শ্বাস নেওয়ার জন্য এই অক্সিজেন ব্যবহার করে।\n"
     "উদ্ভিদ বাড়তি গ্লুকোজকে শ্বেতসার হিসেবে জমা রাখে। আলো না থাকলে সালোকসংশ্লেষণ বন্ধ থাকে।"},
    {"label": "Staff training (fictional shop)", "title": "Staff quiz: Return and refund policy", "level": "New sales staff, Meghna Mart (fictional)", "text":
     "Meghna Mart accepts returns within 7 days of delivery. The customer must show the invoice or the order number. A product can be returned only if it is unused and still in its original box.\n"
     "Food items and cosmetics cannot be returned after the seal is opened. A damaged product must be reported within 24 hours with a photo.\n"
     "The branch manager approves every refund above 5,000 taka. Smaller refunds can be approved by the shift supervisor. Refunds for card payments go back to the same card and take up to 10 working days. Cash orders are refunded by mobile wallet.\n"
     "The delivery charge is refunded only when the shop made the mistake. Staff must write the reason for each return in the return register before the end of the shift. If a customer is angry, the staff member should listen first and call the supervisor when the discussion takes longer than five minutes."},
    {"label": "Local history (fictional town)", "title": "Class test: The story of Nodipur", "level": "Class 8, reading practice", "text":
     "Nodipur is a fictional river town used in this exercise. The town began as a small ferry stop in 1794. A trader named Kasem Bepari built the first warehouse there in 1802.\n"
     "The town grew because boats could carry rice and jute to larger markets. In 1861 a flood destroyed the old market, and the people moved the shops to the higher east bank. The new market opened on a Tuesday, and Tuesday is still the weekly market day.\n"
     "The first school opened in 1889 with 32 students and two teachers. The railway reached the town in 1911. After that, traders used trains more than boats, and the ferry stop lost its importance.\n"
     "A bridge replaced the ferry in 1987. Today the old warehouse is a small museum, and visitors can see a wooden boat that is 18 metres long."},
]

EXTRA_CSS = r"""
#out{min-width:0}.card,.tbl{min-width:0;max-width:100%}
textarea{min-height:230px;font-size:13.5px}
.samples{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0 14px}
.row3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}.row2,.row3{margin-top:14px}
.fict{margin:0 0 12px;padding:10px 14px;border-radius:14px;background:#fff8e6;border:1px solid #f3d995;color:#6b4e00;font-size:13px;line-height:1.5}
.fb{margin:0 0 12px;padding:10px 14px;border-radius:14px;background:#f1efff;border:1px solid #d9d4fb;color:#3d379b;font-size:13px}
.hd{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}.hd h3{margin:0}
.seg{display:inline-flex;background:#eef1f6;border-radius:12px;padding:3px;gap:2px}.seg button{border:0;background:transparent;padding:7px 13px;font-size:12.5px;border-radius:10px;box-shadow:none}
.seg button.on{background:#fff;box-shadow:0 3px 10px -5px rgba(16,40,90,.4);color:var(--blue)}
.tools{display:flex;gap:6px;flex-wrap:wrap}
.ph{text-align:center;padding:14px 0 12px;border-bottom:1px solid var(--line);margin-bottom:6px}.ph b{display:block;font-size:19px;color:var(--ink);letter-spacing:-.02em;margin:2px 0 4px}.ph span{font-size:13px;color:var(--mute)}
.sec{display:flex;justify-content:space-between;gap:10px;margin:18px 0 4px;font-weight:700;color:var(--ink);font-size:14.5px}.sec span:last-child{color:var(--mute);font-weight:600;white-space:nowrap}
.q{display:grid;grid-template-columns:26px minmax(0,1fr) auto;gap:6px;padding:10px 0;border-top:1px solid #eef2f7;font-size:14.5px;line-height:1.55;color:var(--ink)}
.q .m{color:var(--mute);font-size:12.5px;white-space:nowrap}
.op{display:grid;grid-template-columns:1fr 1fr;gap:4px 16px;margin-top:6px;font-size:14px;color:var(--ink2)}
.op span{padding:4px 8px;border-radius:9px;overflow-wrap:anywhere}
.show .op .r{background:#e6f6ec;color:#17733f;font-weight:650}
.an{display:none;margin-top:6px;font-size:13.5px;color:#17733f}.show .an{display:block}
@media(max-width:560px){.op{grid-template-columns:1fr}.row3{gap:8px}}
.ck{list-style:none;margin:0;padding:0;font-size:14px}.ck li{padding:7px 0;border-top:1px solid #eef2f7;display:flex;justify-content:space-between;gap:10px;color:var(--ink)}.ck li:first-child{border:0}
.ck b{font-size:12px;white-space:nowrap}.ok{color:#17733f}.no{color:#a8262b}
.kb{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:8px}.kb div{background:#f3f7ff;border-radius:12px;padding:8px;text-align:center;font-size:12.5px;color:var(--mute)}.kb b{display:block;font-size:18px;color:var(--ink)}
.src{font-size:14px;line-height:1.85;color:#8a97aa}.src mark{background:#e3efff;color:var(--ink);border-radius:6px;padding:2px 4px}.src sup{font-size:10.5px;font-weight:700;color:var(--blue);margin-left:2px}
.kx th{white-space:nowrap}.kx td{font-size:13px;line-height:1.5}.kx .qt{color:var(--mute);font-size:12.5px;margin-top:3px}
.kpi .v{font-size:23px}
#print{display:none}
@media print{
 body *{visibility:hidden}.wrap{display:none}html,body{background:#fff!important}
 #print,#print *{visibility:visible}#print{display:block;color:#111;font-size:13px;line-height:1.5}
 #print .ph{border-bottom:1.5px solid #111}#print .ph b{font-size:20px;color:#111}#print .ph span,#print .sec,#print .sec span,#print .q,#print .q .m,#print .op{color:#111}
 #print .nm{display:flex;justify-content:space-between;margin:10px 0 0;font-size:12.5px}#print .q{break-inside:avoid;border-top:0;padding:6px 0}#print .op{grid-template-columns:1fr 1fr}
 #print .sec{break-after:avoid}#print .ln{border-bottom:1px dotted #888;height:24px}#print table{font-size:11.5px}#print td{border-top:1px solid #ccc;padding:5px;color:#111}#print th{color:#111;background:none;padding:5px}
}
"""

BODY = r"""<div class="wrap">
<div class="top"><span class="kick">LIVE n8n DEMO · 4 CONNECTED WORKFLOWS</span><span class="brand">by <a href="https://saizul.com/" target="_blank" rel="noopener">Saizul Amin</a></span></div>
<h1>AI Quiz &amp; Question Paper Generator</h1>
<p class="lead">Paste a chapter or training notes in English or Bangla. AI picks the facts and writes the questions, a second AI call solves them without seeing the answers, and code checks every quote against your text, balances the answer key, splits the marks exactly and builds Set A and Set B with an answer key and a CSV file.</p>
<p class="bn">অধ্যায় বা নোট দিন: MCQ, সত্য/মিথ্যা ও সংক্ষিপ্ত প্রশ্ন, দুই সেট প্রশ্নপত্র আর উত্তরমালা তৈরি পাবেন। ব্যবহারের আগে শিক্ষক একবার পড়ে নেবেন।</p>
<div class="flow"><span>Chapter</span><i>→</i><span class="ai">SW1 · Facts (AI) + quote check (code)</span><i>→</i><span class="ai">SW2 · Questions (AI) + guard (code) + blind check (AI)</span><i>→</i><span class="ai">SW3 · Marks, sets, key (code)</span><i>→</i><span>Printable paper</span></div>
<div class="grid">
<div class="glass panel">
<label for="txt">Chapter or notes</label><textarea id="txt" maxlength="6000" placeholder="Paste at least five full sentences"></textarea>
<div class="hint">250 to 5,000 characters, English or Bangla. Phone numbers, emails and links are masked before the AI reads the text. Paste only text you are allowed to use.</div>
<div class="samples" id="samples"></div>
<label for="title">Exam title</label><input id="title" maxlength="80">
<div class="row2"><div><label for="level">Class or group</label><input id="level" maxlength="60"></div><div><label for="org">Institution</label><input id="org" maxlength="60" value="Demo Learning Centre (fictional)"></div></div>
<div class="row3"><div><label for="mcq">MCQ</label><input id="mcq" type="number" min="0" max="10" value="6"></div><div><label for="tf">True/false</label><input id="tf" type="number" min="0" max="5" value="3"></div><div><label for="short">Short</label><input id="short" type="number" min="0" max="5" value="2"></div></div>
<div class="row2"><div><label for="marks">Total marks</label><input id="marks" type="number" min="3" max="100" value="20"></div><div><label for="dif">Difficulty</label><select id="dif"><option>Balanced</option><option>Easy</option><option>Hard</option></select></div></div>
<div class="btns"><button id="go" class="primary">Make the question paper</button><button id="clear">Clear</button></div>
</div>
<div id="out"><div class="glass empty"><b>Your question paper appears here</b>Pick a sample or paste your own chapter, then press Make the question paper.</div></div>
</div>
__FOOT__
</div>
<div id="print"></div>"""

JS = r"""
const API = '__API__';
const SAMPLES = __SAMPLES__;
$('#samples').innerHTML = SAMPLES.map((s, i) => '<button class="sm" data-i="' + i + '">Sample: ' + esc(s.label) + '</button>').join('');
const load = i => { const s = SAMPLES[i]; $('#txt').value = s.text; $('#title').value = s.title; $('#level').value = s.level; };
document.querySelectorAll('#samples button').forEach(b => b.onclick = () => load(+b.dataset.i));
$('#clear').onclick = () => { ['#txt', '#title', '#level'].forEach(k => { $(k).value = ''; }); };
$('#go').onclick = async () => {
  const btn = $('#go'); if (!$('#txt').value.trim()) load(0);
  btn.disabled = true; btn.textContent = 'Working…';
  const timer = runSteps(['Cleaning the text and masking contact details', 'SW1 · Picking facts', 'SW1 · Checking every quote against the text', 'SW2 · Writing questions', 'SW2 · Rejecting weak questions, solving them blind', 'SW3 · Splitting marks, building Set A and Set B', 'SW3 · Writing explanations']);
  try { const j = await callApi(API, { text: $('#txt').value, title: $('#title').value, level: $('#level').value, org: $('#org').value, mcq: $('#mcq').value, tf: $('#tf').value, short: $('#short').value, marks: $('#marks').value, difficulty: $('#dif').value }); clearInterval(timer); render(j.result || j); }
  catch (e) { clearInterval(timer); $('#out').innerHTML = '<div class="err">' + esc(e.message) + '</div>'; }
  btn.disabled = false; btn.textContent = 'Make the question paper';
};
function render(r){
  const bn = r.language === 'Bangla', D = v => bn ? String(v).replace(/\d/g, d => '০১২৩৪৫৬৭৮৯'[d]) : String(v), Q = Object.fromEntries(r.questions.map(q => [q.id, q]));
  const T = bn ? { mcq: 'সঠিক উত্তরটি বেছে নাও', tf: 'সত্য হলে "সত্য", মিথ্যা হলে "মিথ্যা" লেখো', short: 'সংক্ষেপে উত্তর দাও', set: 'সেট', marks: 'পূর্ণমান', name: 'নাম', roll: 'রোল', True: 'সত্য', False: 'মিথ্যা', key: 'উত্তরমালা' } : { mcq: 'Choose the correct answer', tf: 'Write True or False', short: 'Answer in one or two sentences', set: 'Set', marks: 'Total marks', name: 'Name', roll: 'Roll', True: 'True', False: 'False', key: 'Answer key' };
  const L = bn ? 'কখগঘ' : 'ABCD', let_ = k => L['ABCD'.indexOf(k)], keyOf = i => i.options ? let_(i.key) : T[i.key] || i.key;
  const head = k => '<div class="ph"><span>' + esc(r.org) + '</span><b>' + esc(r.title) + '</b><span>' + esc(r.level) + ' · ' + T.set + ' ' + k + ' · ' + T.marks + ' ' + D(r.marks) + '</span></div>';
  const paper = (k, pr) => head(k) + (pr ? '<div class="nm"><span>' + T.name + ': ______________________________</span><span>' + T.roll + ': ____________</span></div>' : '') + r.sets[k].map(s => '<div class="sec"><span>' + T[s.type] + '</span><span>' + D(s.marks) + '</span></div>' + s.items.map(i => '<div class="q"><span>' + D(i.no) + '.</span><div>' + esc(i.q) + (i.options ? '<div class="op">' + i.options.map((o, j) => '<span' + ('ABCD'[j] === i.key ? ' class="r"' : '') + '>' + L[j] + '. ' + esc(o) + '</span>').join('') + '</div>' : (pr ? (s.type === 'short' ? '<div class="ln"></div><div class="ln"></div>' : '') : '<div class="an">' + esc(T[i.key] || i.key) + (Q[i.id].fix ? ' · ' + esc(Q[i.id].fix) : '') + '</div>')) + '</div><span class="m">' + D(i.marks) + '</span></div>').join('')).join('');
  const nB = Object.fromEntries(r.sets.B.flatMap(s => s.items).map(i => [i.id, i]));
  const keyT = '<table class="kx"><tr><th>Set A</th><th>Set B</th><th>Answer and explanation</th></tr>' + r.sets.A.flatMap(s => s.items).map(i => { const q = Q[i.id], b = nB[i.id], c = x => D(x.no) + (x.options ? ' · <b>' + let_(x.key) + '</b>' : ''); return '<tr><td style="white-space:nowrap">' + c(i) + '</td><td style="white-space:nowrap">' + c(b) + '</td><td><b>' + esc(T[q.answer] || q.answer) + '</b>' + (q.fix ? ' <span class="muted">(' + esc(q.fix) + ')</span>' : '') + '<br>' + esc(q.exp) + (q.exp.includes(q.quote) ? '' : '<div class="qt">Source: ' + esc(q.quote) + '</div>') + '</td></tr>'; }).join('') + '</table>';
  const passed = r.checks.filter(c => c.ok).length, dc = ['easy', 'medium', 'hard'].map(d => r.questions.filter(q => q.diff === d).length), used = {}; r.questions.forEach(q => (used[q.si] = used[q.si] || []).push(q.id));
  const noA = Object.fromEntries(r.sets.A.flatMap(s => s.items).map(i => [i.id, i.no])), cov = Object.keys(used).length;
  let h = '<div class="fict"><b>Draft for a teacher to review.</b> Code checks the structure and the source of each answer. It cannot judge whether a question is good or fair, so read the paper before you use it.</div>';
  if (arr(r.fallbacks).length) h += '<div class="fb"><b>The free AI was busy.</b> ' + esc(r.fallbacks.join(' · ')) + '</div>';
  h += '<div class="kpis"><div class="kpi"><div class="v">' + r.questions.length + '</div><div class="l">Questions</div></div><div class="kpi"><div class="v">' + r.marks + '</div><div class="l">Total marks</div></div><div class="kpi"><div class="v">' + passed + ' of ' + r.checks.length + '</div><div class="l">Checks passed</div></div><div class="kpi"><div class="v">' + r.guard.dropped.length + '</div><div class="l">Questions rejected</div></div></div>';
  if (arr(r.notes).length) h += '<p class="small muted">' + esc(r.notes.join(' · ')) + '</p>';
  h += '<div class="card" id="paper"><div class="hd"><div class="seg"><button data-s="A" class="on">Set A</button><button data-s="B">Set B</button></div><div class="tools"><button class="sm" id="ans">Show answers</button><button class="sm" id="pp">Print this set</button></div></div><div id="pbody"></div></div>';
  h += '<div class="two" id="checks"><div class="card"><h3>Checks done in code</h3><ul class="ck">' + r.checks.map(c => '<li><span>' + esc(c.t) + '</span><b class="' + (c.ok ? 'ok">Passed' : 'no">Failed') + '</b></li>').join('') + '</ul></div>' +
    '<div class="card"><h3>Answer key balance</h3>' + ['A', 'B'].map(k => '<div class="small muted" style="margin-top:8px">Set ' + k + ', MCQ answers per letter</div><div class="kb">' + r.key_count[k].map((n, i) => '<div><b>' + n + '</b>' + L[i] + '</div>').join('') + '</div>').join('') + '<p class="small muted" style="margin:12px 0 0">Difficulty, as labelled by the AI: ' + dc[0] + ' easy, ' + dc[1] + ' medium, ' + dc[2] + ' hard' + (r.guard.blind_checked ? ' · ' + r.guard.blind_checked + ' questions solved blind by a second AI call' : '') + (r.guard.rule_filled ? ' · ' + r.guard.rule_filled + ' written by a rule' : '') + '</p></div></div>';
  h += '<div class="card" id="key"><div class="hd"><h3>Answer key <small>both sets, explanations by AI</small></h3><div class="tools"><button class="sm" id="pk">Print key</button><button class="sm" id="cc">Copy CSV</button><button class="sm" id="dc">Download CSV</button></div></div><div class="tbl" style="margin-top:12px">' + keyT + '</div></div>';
  h += '<div class="card" id="source"><h3>Where the questions come from <small>' + cov + ' of ' + r.sentences.length + ' sentences used, numbers are Set A</small></h3><div class="src">' + r.sentences.map((s, i) => used[i] ? '<mark>' + esc(s) + '</mark><sup>' + used[i].map(x => noA[x]).join(', ') + '</sup>' : esc(s)).join(' ') + '</div></div>';
  if (r.guard.dropped.length || r.guard.quotes_rejected) h += '<div class="card" id="guard"><h3>Rejected by the checks</h3>' + (r.guard.quotes_rejected ? '<p class="small" style="margin:0 0 6px">' + r.guard.quotes_rejected + ' facts removed because the quote was not found in the text.</p>' : '') + '<ul class="clean small">' + r.guard.dropped.map(d => '<li>' + esc(d.q) + ' <b>' + esc(d.type + ': ' + d.why) + '</b></li>').join('') + '</ul></div>';
  h += '<p class="small muted">Engine: ' + esc(arr(r.models).join(', ') || 'rules only') + ' · processed in ' + esc(r.seconds) + ' s.</p>';
  $('#out').innerHTML = h; let cur = 'A';
  const show = k => { cur = k; $('#pbody').innerHTML = paper(k); document.querySelectorAll('.seg button').forEach(b => b.classList.toggle('on', b.dataset.s === k)); }; show('A');
  document.querySelectorAll('.seg button').forEach(b => b.onclick = () => show(b.dataset.s));
  $('#ans').onclick = e => { const on = $('#pbody').classList.toggle('show'); e.target.textContent = on ? 'Hide answers' : 'Show answers'; };
  const pr = x => { $('#print').innerHTML = x; window.print(); };
  $('#pp').onclick = () => pr(paper(cur, true)); $('#pk').onclick = () => pr('<div class="ph"><span>' + esc(r.org) + '</span><b>' + esc(r.title) + ' · ' + T.key + '</b><span>' + esc(r.level) + '</span></div>' + keyT);
  $('#cc').onclick = e => copyText(r.csv, e.target);
  $('#dc').onclick = () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + r.csv], { type: 'text/csv;charset=utf-8' })); a.download = 'question-paper.csv'; document.body.appendChild(a); a.click(); a.remove(); };
}
"""


def page_html(api=API, repo=REPO):
    return page("AI Quiz & Question Paper Generator · live n8n demo · Saizul Amin",
                "Live n8n demo: turn a chapter or training notes in English or Bangla into MCQ, true/false and short questions with Set A, Set B, exact marks, an answer key and a CSV file.",
                EXTRA_CSS, BODY, JS.replace("__API__", api).replace("__SAMPLES__", _json.dumps(SAMPLES, ensure_ascii=False)), repo)
