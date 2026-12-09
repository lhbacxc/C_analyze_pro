# -*- coding: utf-8 -*-
"""方案 1 · Aperture —— Linear / Vercel 式极简仪表盘（浅色为主，可切深色）。"""
from prep import e, fmt, SHARED_JS

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
:root{
  --bg:#fbfbfd; --bg-grad:radial-gradient(1100px 480px at 8% -12%, #eef0ff 0%, rgba(251,251,253,0) 62%);
  --panel:#ffffff; --panel-2:#f7f7fa; --ink:#14161a; --ink2:#5b6371; --ink3:#8b93a1;
  --line:rgba(20,22,26,.075); --line2:rgba(20,22,26,.14);
  --accent:#5b5bd6; --accent-ink:#4a4ac4; --accent-bg:rgba(91,91,214,.09);
  --green:#12915a; --green-bg:rgba(18,145,90,.1);
  --amber:#a8620a; --amber-bg:rgba(168,98,10,.1);
  --red:#c0392b;  --red-bg:rgba(192,57,43,.09);
  --seg-g:#2fbf71; --seg-y:#f0a72b; --seg-r:#e2594c; --seg-o:#d7dbe3;
  --track:#eef0f4;
  --shadow:0 1px 2px rgba(16,20,30,.04), 0 8px 24px -12px rgba(16,20,30,.12);
  --mono:"SF Mono",ui-monospace,"Cascadia Mono",Consolas,monospace;
  --radius:14px;
}
[data-theme="dark"]{
  --bg:#0b0c0f; --bg-grad:radial-gradient(1100px 480px at 8% -12%, #171a26 0%, rgba(11,12,15,0) 62%);
  --panel:#111319; --panel-2:#171a21; --ink:#eceef3; --ink2:#9aa3b2; --ink3:#6b7383;
  --line:rgba(255,255,255,.075); --line2:rgba(255,255,255,.14);
  --accent:#8b8bff; --accent-ink:#a5a5ff; --accent-bg:rgba(139,139,255,.12);
  --green:#3ecf8e; --green-bg:rgba(62,207,142,.12);
  --amber:#f0b429; --amber-bg:rgba(240,180,41,.12);
  --red:#ff7b72;  --red-bg:rgba(255,123,114,.12);
  --seg-g:#2fa96a; --seg-y:#c98a17; --seg-r:#c0453c; --seg-o:#2a2f3a;
  --track:#1a1e26;
  --shadow:0 1px 2px rgba(0,0,0,.4), 0 18px 40px -24px rgba(0,0,0,.8);
}
html{scroll-behavior:smooth;scroll-padding-top:84px}
body{
  margin:0; background:var(--bg-grad) no-repeat, var(--bg); color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI Variable Display","Segoe UI",
    "PingFang SC","Microsoft YaHei",system-ui,sans-serif;
  font-size:14px; line-height:1.6; -webkit-font-smoothing:antialiased;
  font-variant-numeric:tabular-nums;
}
::selection{background:var(--accent-bg);color:var(--ink)}
a{color:inherit}
/* ---------- 顶栏 ---------- */
.topbar{position:sticky;top:0;z-index:50;backdrop-filter:saturate(180%) blur(14px);
  -webkit-backdrop-filter:saturate(180%) blur(14px);
  background:color-mix(in srgb, var(--bg) 82%, transparent);
  border-bottom:1px solid var(--line)}
.topbar-in{max-width:1180px;margin:0 auto;padding:0 28px;height:60px;display:flex;align-items:center;gap:14px}
.brand{display:flex;align-items:center;gap:9px;font-weight:640;letter-spacing:-.01em}
.brand .mark{width:22px;height:22px;border-radius:7px;background:linear-gradient(145deg,var(--accent),#9b8cff);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.35);flex:0 0 auto}
.brand small{font-weight:450;color:var(--ink3);font-size:12px;letter-spacing:0}
.topbar .spacer{flex:1}
.tb-pill{display:inline-flex;align-items:center;gap:7px;font-size:12px;color:var(--ink2);
  background:var(--panel);border:1px solid var(--line2);border-radius:999px;padding:5px 11px}
.tb-pill i{width:6px;height:6px;border-radius:50%;background:var(--green);box-shadow:0 0 0 3px var(--green-bg)}
.tb-btn{appearance:none;font:inherit;font-size:12px;color:var(--ink2);background:var(--panel);
  border:1px solid var(--line2);border-radius:9px;padding:6px 11px;cursor:pointer;
  transition:background .18s,color .18s,border-color .18s,transform .12s}
.tb-btn:hover{color:var(--ink);border-color:var(--ink3)}
.tb-btn:active{transform:scale(.97)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
/* ---------- 骨架 ---------- */
.shell{max-width:1180px;margin:0 auto;padding:44px 28px 120px;display:grid;
  grid-template-columns:186px minmax(0,1fr);gap:56px;align-items:start}
.rail{position:sticky;top:92px}
.rail .rt{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink3);
  font-weight:600;margin:0 0 12px 11px}
.rail nav{display:flex;flex-direction:column;gap:1px}
.rail a{display:flex;align-items:center;gap:9px;text-decoration:none;color:var(--ink2);
  font-size:13px;padding:7px 11px;border-radius:8px;transition:background .16s,color .16s}
.rail a:hover{background:var(--panel-2);color:var(--ink)}
.rail a.on{background:var(--accent-bg);color:var(--accent-ink);font-weight:600}
.rail a b{font-family:var(--mono);font-size:10.5px;font-weight:500;color:var(--ink3);letter-spacing:0}
.rail a.on b{color:var(--accent-ink);opacity:.7}
.rail .div{height:1px;background:var(--line);margin:12px 11px}
.rail .note{font-size:11.5px;color:var(--ink3);line-height:1.55;padding:0 11px}
/* ---------- Hero ---------- */
.eyebrow{font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);
  font-weight:650;display:flex;align-items:center;gap:8px}
.eyebrow::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--line2),transparent)}
h1{font-size:clamp(26px,3.4vw,36px);line-height:1.18;letter-spacing:-.032em;font-weight:660;margin:14px 0 10px}
.sub{color:var(--ink2);font-size:13.5px;max-width:64ch;margin:0 0 26px}
.meta{display:flex;flex-wrap:wrap;gap:0 18px;color:var(--ink3);font-size:12px;margin-top:2px}
.meta span{display:inline-flex;align-items:center;gap:6px;position:relative}
.meta span+span::before{content:"";width:3px;height:3px;border-radius:50%;background:var(--line2);
  position:absolute;left:-11px}
/* 大数字 */
.hero{display:grid;grid-template-columns:1fr auto;gap:28px;align-items:end;margin-bottom:22px}
.bignum{display:flex;align-items:baseline;gap:10px;letter-spacing:-.045em}
.bignum .n{font-size:clamp(46px,6.4vw,68px);font-weight:640;line-height:.94;
  background:linear-gradient(170deg,var(--ink) 30%,var(--ink2));-webkit-background-clip:text;
  background-clip:text;color:transparent}
.bignum .u{font-size:15px;font-weight:600;color:var(--ink3);letter-spacing:0}
.bignum-cap{font-size:12px;color:var(--ink3);margin-top:8px;letter-spacing:.01em}
.deltas{display:flex;gap:26px;border-left:1px solid var(--line);padding-left:26px;
  padding-bottom:4px}
.delta .k{font-size:11px;color:var(--ink3);letter-spacing:.04em;margin-bottom:3px}
.delta .v{font-size:17px;font-weight:620;letter-spacing:-.02em}
/* 分段计量条 */
.meter{height:12px;border-radius:999px;background:var(--track);display:flex;overflow:hidden;
  gap:2px;padding:0}
.meter span{height:100%;transition:transform .2s ease, filter .2s ease;transform-origin:center}
.meter span:hover{filter:brightness(1.06) saturate(1.1)}
.meter span:first-child{border-radius:999px 0 0 999px}
.meter span:last-child{border-radius:0 999px 999px 0}
.m-g{background:var(--seg-g)} .m-y{background:var(--seg-y)} .m-r{background:var(--seg-r)} .m-o{background:var(--seg-o)}
.legend{display:flex;flex-wrap:wrap;gap:6px 22px;margin-top:16px}
.legend div{display:flex;align-items:center;gap:8px;font-size:12.5px;color:var(--ink2)}
.legend i{width:7px;height:7px;border-radius:2px;flex:0 0 7px}
.legend b{color:var(--ink);font-weight:620}
.legend .pct{color:var(--ink3);font-size:11.5px}
/* ---------- 区块 ---------- */
section{margin-top:52px}
.sec-h{display:flex;align-items:baseline;gap:12px;padding-bottom:12px;border-bottom:1px solid var(--line);
  margin-bottom:4px}
.sec-h .no{font-family:var(--mono);font-size:11px;color:var(--ink3);letter-spacing:.06em}
.sec-h h2{font-size:17px;font-weight:650;letter-spacing:-.018em;margin:0}
.sec-h .lead{font-size:12.5px;color:var(--ink3);margin-left:auto;text-align:right}
/* 排行 */
.rank-list{margin-top:6px}
.rank{display:grid;grid-template-columns:26px minmax(0,1fr) 190px 84px;align-items:center;
  gap:16px;padding:13px 8px;border-bottom:1px solid var(--line);border-radius:8px;
  transition:background .16s}
.rank:hover{background:var(--panel)}
.rank:last-child{border-bottom:none}
.rank .i{font-family:var(--mono);font-size:11px;color:var(--ink3)}
.rank .nm{font-weight:600;font-size:13.5px;display:flex;align-items:center;gap:8px;flex-wrap:wrap;
  letter-spacing:-.008em}
.rank .tp{font-size:10.5px;font-weight:600;color:var(--ink3);background:var(--panel-2);
  border:1px solid var(--line);border-radius:5px;padding:1px 6px;letter-spacing:.02em}
.rank .p{font-family:var(--mono);font-size:11px;color:var(--ink3);margin-top:3px;
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;user-select:text;cursor:text}
.rank .bar{height:6px;border-radius:999px;background:var(--track);overflow:hidden}
.rank .bar i{display:block;height:100%;border-radius:999px;
  background:linear-gradient(90deg,var(--accent),#8b8bff);opacity:.85}
.rank .sz{text-align:right;font-weight:640;font-size:13.5px;letter-spacing:-.015em}
/* 建议 */
.lede{font-size:15px;line-height:1.72;color:var(--ink);max-width:70ch;letter-spacing:-.006em;margin:20px 0 0}
.lede em{font-style:normal;background:linear-gradient(180deg,transparent 62%,var(--accent-bg) 62%);
  padding:0 2px;font-weight:600}
ol.steps-list{list-style:none;counter-reset:s;margin:24px 0 0;padding:0;
  display:grid;grid-template-columns:1fr 1fr;gap:2px 40px}
ol.steps-list li{counter-increment:s;position:relative;padding:11px 0 11px 32px;font-size:13px;
  color:var(--ink2);border-top:1px solid var(--line);line-height:1.6}
ol.steps-list li::before{content:counter(s,decimal-leading-zero);position:absolute;left:0;top:12px;
  font-family:var(--mono);font-size:11px;color:var(--accent);font-weight:600}
ol.steps-list li b{color:var(--ink);font-weight:620}
/* ---------- 过滤 ---------- */
.filters{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:20px 0 4px}
.chip{appearance:none;font:inherit;font-size:12.5px;color:var(--ink2);background:transparent;
  border:1px solid var(--line2);border-radius:999px;padding:6px 13px;cursor:pointer;
  transition:background .16s,color .16s,border-color .16s,transform .1s;display:inline-flex;
  align-items:center;gap:7px}
.chip:hover{color:var(--ink);background:var(--panel)}
.chip:active{transform:scale(.97)}
.chip[aria-pressed="true"]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.chip .c{font-family:var(--mono);font-size:10.5px;opacity:.65}
.search{margin-left:auto;position:relative}
.search input{font:inherit;font-size:12.5px;color:var(--ink);background:var(--panel);
  border:1px solid var(--line2);border-radius:999px;padding:7px 13px 7px 30px;width:230px;
  transition:border-color .16s,box-shadow .16s}
.search input::placeholder{color:var(--ink3)}
.search input:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-bg)}
.search svg{position:absolute;left:10px;top:50%;transform:translateY(-50%);color:var(--ink3)}
/* ---------- 项目卡 ---------- */
.tier-block{margin-top:34px}
.tier-h{display:flex;align-items:center;gap:10px;margin-bottom:12px}
.tier-h .dot{width:8px;height:8px;border-radius:50%;flex:0 0 8px}
.tier-h h3{font-size:14.5px;font-weight:640;margin:0;letter-spacing:-.012em}
.tier-h .sum{margin-left:auto;font-size:12.5px;color:var(--ink3)}
.tier-h .sum b{color:var(--ink);font-weight:640;font-size:13.5px}
.t-g .dot{background:var(--seg-g);box-shadow:0 0 0 4px var(--green-bg)}
.t-y .dot{background:var(--seg-y);box-shadow:0 0 0 4px var(--amber-bg)}
.t-r .dot{background:var(--seg-r);box-shadow:0 0 0 4px var(--red-bg)}
.tier-desc{font-size:12.5px;color:var(--ink3);margin:0 0 14px 18px}
details.item{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
  margin-bottom:8px;overflow:hidden;transition:box-shadow .2s,border-color .2s}
details.item:hover{border-color:var(--line2);box-shadow:var(--shadow)}
details.item[open]{border-color:var(--line2);box-shadow:var(--shadow)}
details.item>summary{list-style:none;cursor:pointer;padding:14px 18px;display:flex;
  align-items:center;gap:14px;transition:background .16s}
details.item>summary::-webkit-details-marker{display:none}
details.item>summary:hover{background:var(--panel-2)}
.sm{flex:1;min-width:0;overflow:hidden}
.sm-t{display:flex;align-items:center;gap:9px;flex-wrap:wrap;font-weight:620;font-size:13.8px;
  letter-spacing:-.01em}
.sm-t .tp{font-size:10.5px;font-weight:600;color:var(--ink3);background:var(--panel-2);
  border:1px solid var(--line);border-radius:5px;padding:1px 6px}
.sm-p{display:block;font-family:var(--mono);font-size:11px;color:var(--ink3);margin-top:4px;
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;user-select:text;cursor:text;
  max-width:100%}
.sm-r{display:flex;align-items:center;gap:12px;flex:0 0 auto}
.sm-s{font-weight:650;font-size:14px;letter-spacing:-.02em;white-space:nowrap}
.caret{width:16px;height:16px;color:var(--ink3);transition:transform .2s ease;flex:0 0 16px}
details[open] .caret{transform:rotate(90deg);color:var(--accent)}
.copy{appearance:none;font:inherit;font-family:var(--mono);font-size:10px;letter-spacing:.02em;
  color:var(--ink3);background:transparent;border:1px solid var(--line2);border-radius:6px;
  padding:3px 7px;cursor:pointer;transition:.16s;white-space:nowrap}
.copy:hover{color:var(--accent-ink);border-color:var(--accent);background:var(--accent-bg)}
.copy.copied{color:var(--green);border-color:var(--green)}
/* 展开体 */
.body{padding:4px 18px 20px;border-top:1px solid var(--line);
  display:grid;grid-template-columns:minmax(0,1fr) 250px;gap:28px;align-items:start}
.body p{margin:14px 0 0;font-size:13px;color:var(--ink2);line-height:1.68}
.kv{display:flex;gap:10px;font-size:12.5px;margin-top:10px;color:var(--ink2)}
.kv .k{color:var(--ink3);flex:0 0 62px;font-size:12px}
.warn{background:var(--amber-bg);border:1px solid color-mix(in srgb,var(--amber) 22%,transparent);
  border-radius:9px;padding:10px 12px;font-size:12.5px;color:var(--amber);margin-top:12px;line-height:1.6}
.info{background:var(--accent-bg);border:1px solid color-mix(in srgb,var(--accent) 22%,transparent);
  border-radius:9px;padding:10px 12px;font-size:12.5px;color:var(--accent-ink);margin-top:12px;line-height:1.6}
ul.todo{margin:12px 0 0;padding:0 0 0 2px;list-style:none;display:flex;flex-direction:column;gap:7px}
ul.todo li{position:relative;padding-left:20px;font-size:12.8px;color:var(--ink2);line-height:1.6}
ul.todo li::before{content:"";position:absolute;left:4px;top:8px;width:5px;height:5px;border-radius:50%;
  border:1.5px solid var(--line2)}
/* 内部构成 */
.brk{margin-top:18px;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:var(--panel-2)}
.brk-h{display:flex;justify-content:space-between;padding:8px 12px;font-size:11px;color:var(--ink3);
  letter-spacing:.06em;text-transform:uppercase;border-bottom:1px solid var(--line)}
.brk table{width:100%;border-collapse:collapse;font-size:12px}
.brk td{padding:6px 12px;border-bottom:1px solid var(--line);vertical-align:middle}
.brk tr:last-child td{border-bottom:none}
.brk tr:hover td{background:var(--panel)}
.brk td.nm{font-family:var(--mono);font-size:11.5px;color:var(--ink2);word-break:break-all;user-select:text}
.brk td.nm.l2{padding-left:26px;color:var(--ink3)}
.brk td.sz{text-align:right;font-weight:600;white-space:nowrap;font-size:11.5px}
.brk td.ic{width:16px;padding-right:0}
.brk .kdot{display:block;width:6px;height:6px;border-radius:2px;background:var(--line2)}
.brk .kdot.dir{background:var(--accent);opacity:.7}
/* 路径 */
.paths{margin-top:18px}
.paths .h{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink3);margin-bottom:7px}
.paths ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:5px}
.paths li{display:flex;align-items:center;gap:8px;font-family:var(--mono);font-size:11.5px;
  color:var(--ink2);background:var(--panel-2);border:1px solid var(--line);border-radius:7px;
  padding:6px 9px}
.paths li span{flex:1;min-width:0;word-break:break-all;user-select:text;cursor:text}
code.cmd{display:block;position:relative;margin-top:12px;font-family:var(--mono);font-size:12px;
  color:var(--ink);background:var(--panel-2);border:1px solid var(--line);border-radius:9px;
  padding:11px 74px 11px 13px;white-space:pre-wrap;word-break:break-all;line-height:1.55}
code.cmd .copy{position:absolute;right:9px;top:9px}
/* 侧栏操作 */
.aside{position:sticky;top:88px}
.aside .lbl{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink3);
  margin-bottom:9px}
.acts{display:flex;flex-direction:column;gap:7px}
.btn{appearance:none;font:inherit;font-size:12.5px;font-weight:600;border-radius:9px;padding:9px 13px;
  cursor:pointer;border:1px solid var(--line2);background:var(--panel);color:var(--ink);
  transition:background .16s,border-color .16s,transform .1s,box-shadow .16s;
  display:flex;align-items:center;justify-content:center;gap:7px;text-align:center}
.btn:hover{background:var(--panel-2);border-color:var(--ink3)}
.btn:active{transform:scale(.985)}
.btn.primary{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.btn.primary:hover{background:var(--accent);border-color:var(--accent);color:#fff}
.btn.danger{color:var(--red);border-color:color-mix(in srgb,var(--red) 30%,transparent);
  background:var(--red-bg)}
.btn.danger:hover{background:color-mix(in srgb,var(--red) 16%,transparent);border-color:var(--red)}
.btn.off{color:var(--ink3);border-style:dashed;background:transparent;cursor:help}
.btn.off:hover{background:transparent;border-color:var(--line2);color:var(--ink3)}
.aside .tip{font-size:11.5px;color:var(--ink3);line-height:1.6;margin-top:12px;
  padding-top:11px;border-top:1px solid var(--line)}
/* 长期 */
.lt-grid{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--line);
  border-radius:12px;overflow:hidden;margin-top:22px}
.lt-grid div{background:var(--bg);padding:15px 18px;font-size:12.8px;color:var(--ink2);line-height:1.65;
  display:flex;gap:11px;transition:background .16s}
.lt-grid div:hover{background:var(--panel)}
.lt-grid div i{font-family:var(--mono);font-size:10.5px;color:var(--ink3);font-style:normal;
  flex:0 0 auto;padding-top:2px}
footer{max-width:1180px;margin:0 auto;padding:0 28px 70px;color:var(--ink3);font-size:11.5px;
  line-height:1.75;border-top:1px solid var(--line);padding-top:20px}
/* toast */
#toast{position:fixed;left:50%;bottom:28px;transform:translate(-50%,16px);opacity:0;
  background:var(--ink);color:var(--bg);border-radius:10px;padding:11px 18px;font-size:12.5px;
  font-weight:500;box-shadow:0 16px 40px -12px rgba(0,0,0,.5);pointer-events:none;z-index:99;
  max-width:min(560px,86vw);transition:opacity .22s,transform .22s;line-height:1.5}
#toast.show{opacity:1;transform:translate(-50%,0)}
#toast.bad{background:var(--red);color:#fff}
/* 空状态 */
.empty{display:none;padding:48px 20px;text-align:center;color:var(--ink3);font-size:13px}
.empty.on{display:block}
@media (max-width:1080px){
  .shell{grid-template-columns:minmax(0,1fr);gap:0}
  .rail{display:none}
  .body{grid-template-columns:minmax(0,1fr)}
  .aside{position:static}
}
@media (max-width:760px){
  .topbar-in,.shell,footer{padding-left:18px;padding-right:18px}
  .hero{grid-template-columns:minmax(0,1fr);gap:20px;align-items:start}
  .deltas{gap:20px}
  .rank{grid-template-columns:22px minmax(0,1fr) 76px;gap:12px}
  .rank .bar{display:none}
  ol.steps-list{grid-template-columns:minmax(0,1fr)}
  .lt-grid{grid-template-columns:minmax(0,1fr)}
  .body{grid-template-columns:minmax(0,1fr)}
  .search{margin-left:0;width:100%}
  .search input{width:100%}
  .body{grid-template-columns:1fr}
}
@media (max-width:560px){
  .tb-pill{display:none}
  .brand small{display:none}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""

FOUC = r"""
(function(){
  try{
    var t = localStorage.getItem('ap-theme');
    if(!t) t = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', t);
  }catch(e){}
})();
"""

JS = r"""
(function(){
  var root = document.documentElement;
  var btn = document.getElementById('themebtn');
  function sync(){ btn.textContent = root.getAttribute('data-theme') === 'dark' ? '浅色' : '深色'; }
  sync();
  btn.addEventListener('click', function(){
    var n = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', n);
    try{ localStorage.setItem('ap-theme', n); }catch(e){}
    sync();
  });
  /* 过滤 */
  var q = document.getElementById('q');
  var chips = [].slice.call(document.querySelectorAll('.chip[data-tier]'));
  var cur = 'all';
  function apply(){
    var kw = (q.value || '').trim().toLowerCase();
    var shown = 0;
    [].slice.call(document.querySelectorAll('details.item')).forEach(function(el){
      var okT = cur === 'all' || el.getAttribute('data-tier') === cur;
      var okK = !kw || (el.getAttribute('data-kw') || '').indexOf(kw) > -1;
      var ok = okT && okK;
      el.style.display = ok ? '' : 'none';
      if(ok) shown++;
    });
    document.querySelectorAll('.tier-block').forEach(function(b){
      var any = [].slice.call(b.querySelectorAll('details.item')).some(function(el){
        return el.style.display !== 'none';
      });
      b.style.display = any ? '' : 'none';
    });
    document.getElementById('empty').classList.toggle('on', shown === 0);
  }
  chips.forEach(function(c){
    c.addEventListener('click', function(){
      cur = c.getAttribute('data-tier');
      chips.forEach(function(x){ x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
      apply();
    });
  });
  q.addEventListener('input', apply);
  /* 目录高亮 */
  var links = [].slice.call(document.querySelectorAll('.rail a[href^="#"]'));
  var secs = links.map(function(a){ return document.querySelector(a.getAttribute('href')); });
  var io = new IntersectionObserver(function(es){
    es.forEach(function(en){
      if(!en.isIntersecting) return;
      var i = secs.indexOf(en.target);
      if(i < 0) return;
      links.forEach(function(a, j){ a.classList.toggle('on', i === j); });
    });
  }, {rootMargin:'-15% 0px -70% 0px'});
  secs.forEach(function(s){ if(s) io.observe(s); });
})();
"""


def _pct(v, base):
    return max(0.0, min(100.0, v / base * 100)) if base else 0.0


def _rank(d):
    out = []
    mx = max([x["gb"] for x in d["top"]] + [1])
    for x in d["top"]:
        out.append(
            '<div class="rank"><span class="i">%02d</span>'
            '<div><div class="nm">%s<span class="tp">%s</span></div>'
            '<div class="p" title="%s">%s</div></div>'
            '<div class="bar"><i style="width:%.1f%%"></i></div>'
            '<div class="sz">%s</div></div>'
            % (x["rank"], e(x["name"]), e(x["type"]), e(x["path"]), e(x["path"]),
               x["gb"] / mx * 100, e(x["size"])))
    return "".join(out)


def _brk(it):
    if not it["breakdown"]:
        return ""
    rows = []
    for r in it["breakdown"]:
        rows.append('<tr><td class="ic"><i class="kdot %s"></i></td>'
                    '<td class="nm%s">%s</td><td class="sz">%s</td></tr>'
                    % (r["kind"], " l2" if r["level"] > 1 else "", e(r["name"]), e(r["size"])))
    return ('<div class="brk"><div class="brk-h"><span>内部构成 · 体积降序</span>'
            '<span>%d 项</span></div><table>%s</table></div>' % (len(rows), "".join(rows)))


def _paths(it):
    if len(it["paths"]) <= 1:
        return ""
    lis = "".join('<li><span>%s</span><button class="copy" data-copy="%s">复制</button></li>'
                  % (e(p), e(p)) for p in it["paths"])
    return '<div class="paths"><div class="h">涉及 %d 个位置</div><ul>%s</ul></div>' % (len(it["paths"]), lis)


def _cmds(it):
    out = []
    for c in it["cmds"]:
        if c.get("label"):
            out.append('<div class="kv" style="margin-top:14px"><span class="k">命令</span>'
                       '<span>%s</span></div>' % e(c["label"]))
        out.append('<code class="cmd"><button class="copy" data-copy="%s">复制</button>%s</code>'
                   % (e(c["cmd"]), e(c["cmd"])))
    return "".join(out)


def _item(it, tier):
    kw = e((it["title"] + " " + it["path"] + " " + it["type"] + " " + it["desc"]).lower())
    left = []
    if it["desc"]:
        left.append("<p>%s</p>" % e(it["desc"]))
    if it["close"]:
        left.append('<div class="kv"><span class="k">先关闭</span><span>%s</span></div>' % e(it["close"]))
    if it["risk"]:
        left.append('<div class="warn">%s</div>' % e(it["risk"]))
    if it["note"]:
        left.append('<div class="info">%s</div>' % e(it["note"]))
    if it["steps"]:
        left.append('<ul class="todo">%s</ul>'
                    % "".join("<li>%s</li>" % e(s) for s in it["steps"]))
    left.append(_brk(it))
    left.append(_paths(it))
    left.append(_cmds(it))

    acts = []
    if it["trash"]:
        acts.append('<button class="btn primary" data-demo="移到回收站（可还原）">移到回收站</button>')
    else:
        why = it["trash_note"] or "该目录混有用户数据或运行必需文件，没有已核实的安全删除路径。"
        acts.append('<button class="btn off" data-why="%s">移到回收站</button>' % e(why))
    if it["trash"] and tier == "green":
        acts.append('<button class="btn danger" data-demo="永久删除，立即释放空间">直接删除</button>')
    else:
        why = ("黄灯/红灯项含用户数据，只允许移入回收站（可还原）。" if it["trash"]
               else (it["trash_note"] or "没有已核实的安全删除路径。"))
        acts.append('<button class="btn off" data-why="%s">直接删除</button>' % e(why))
    if it["openable"]:
        acts.append('<button class="btn" data-demo="在资源管理器中定位">%s</button>' % e(it["open_label"]))
    else:
        acts.append('<button class="btn off" data-why="该路径无法在此报告中直接定位。">在资源管理器打开</button>')

    tip = ('「移到回收站」可还原，需清空回收站才真正释放；「直接删除」不可恢复。'
           '所有操作单次只作用于列出的路径。' if tier == "green"
           else '「打开」只定位查看，不会删除任何文件。')
    return (
        '<details class="item" data-tier="%s" data-kw="%s">'
        '<summary><svg class="caret" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
        '<path d="M6 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
        'stroke-linejoin="round"/></svg>'
        '<span class="sm"><span class="sm-t">%s<span class="tp">%s</span></span>'
        '<span class="sm-p" title="可拖选复制">%s</span></span>'
        '<span class="sm-r"><span class="sm-s">%s</span>'
        '<button class="copy" data-copy="%s" title="复制路径">复制</button></span></summary>'
        '<div class="body"><div>%s</div><div class="aside"><div class="lbl">操作</div>'
        '<div class="acts">%s</div><div class="tip">%s</div></div></div></details>'
        % (tier, kw, e(it["title"]), e(it["type"]), e(it["path"]), e(it["size"]),
           e("\n".join(it["paths"]) or it["path"]), "".join(left), "".join(acts), e(tip))
    )


def build(d):
    used = d["used"]
    segs = [
        ("m-g", d["green"], "可自动清理"),
        ("m-y", d["yellow"], "需人工判断"),
        ("m-r", d["red"], "谨慎清理"),
        ("m-o", d["other"], "系统及其他"),
    ]
    meter = "".join('<span class="%s" style="width:%.2f%%" title="%s %.1f GB"></span>'
                    % (c, _pct(v, used), n, v) for c, v, n in segs)
    legend = "".join(
        '<div><i style="background:var(--seg-%s)"></i>%s <b>%.1f GB</b>'
        '<span class="pct">%.0f%%</span></div>'
        % (c[-1], n, v, _pct(v, used)) for c, v, n in segs)

    rail = [('01', '总览', '#overview'), ('02', '占用排行', '#top'),
            ('03', '执行建议', '#advice'), ('04', '可自动清理', '#t-green'),
            ('05', '需人工判断', '#t-yellow'), ('06', '谨慎清理', '#t-red'),
            ('07', '长期建议', '#long')]
    rail_html = "".join('<a href="%s"><b>%s</b>%s</a>' % (h, n, t) for n, t, h in rail)

    tiers_html = []
    for t in d["tiers"]:
        if not t["items"]:
            continue
        cards = "".join(_item(it, t["key"]) for it in t["items"])
        tiers_html.append(
            '<div class="tier-block t-%s" id="t-%s">'
            '<div class="tier-h"><span class="dot"></span><h3>%s</h3>'
            '<span class="sum"><b>%s</b> · %d 项</span></div>'
            '<p class="tier-desc">%s</p>%s</div>'
            % (t["key"][0], t["key"], e(t["title"]), e(t["stat"]), len(t["items"]),
               e(t["desc"]), cards))

    prio = "".join("<li>%s</li>" % p for p in d["priority"])
    lt = "".join('<div><i>%02d</i><span>%s</span></div>' % (i + 1, e(x))
                 for i, x in enumerate(d["long_term"]))

    body = f"""
<header class="topbar"><div class="topbar-in">
  <div class="brand"><span class="mark"></span>Storage Analyzer<small>/ 报告</small></div>
  <span class="spacer"></span>
  <span class="tb-pill"><i></i>{e(d['disk_name'])} 盘 · 只读扫描</span>
  <button class="tb-btn" id="themebtn" type="button">深色</button>
</div></header>
<div class="shell">
  <aside class="rail"><p class="rt">目录</p><nav>{rail_html}</nav>
    <div class="div"></div>
    <p class="note">扫描只读取元信息，未改动任何文件。删除动作需你逐项确认。</p>
  </aside>
  <main>
    <section id="overview" style="margin-top:0">
      <div class="eyebrow">磁盘空间分析 · {e(d['generated_at'])}</div>
      <h1>{e(d['disk_name'])} 盘空间分析报告</h1>
      <p class="sub">{e(d['hostname'])} · {e(d['user'])} · {'管理员权限' if d['elevated'] else '普通权限'}。
        下面这份清单把每一处可回收的空间拆到可判断的粒度，并标注哪些能一键清、哪些需要你亲眼确认。</p>
      <div class="hero">
        <div>
          <div class="bignum"><span class="n">{d['used']:.1f}</span><span class="u">GB 已用</span></div>
          <div class="bignum-cap">总容量 {d['total']:.0f} GB · 剩余 {d['free']:.1f} GB · 已用 {d['used_pct']:.0f}%</div>
        </div>
        <div class="deltas">
          <div class="delta"><div class="k">可立刻释放</div><div class="v" style="color:var(--green)">{d['green_only']:.1f} GB</div></div>
          <div class="delta"><div class="k">连同判断项</div><div class="v">{d['releasable']:.1f} GB</div></div>
        </div>
      </div>
      <div class="meter">{meter}</div>
      <div class="legend">{legend}</div>
      <div class="meta" style="margin-top:18px">
        <span>扫描时间 {e(d['generated_at'])}</span>
        <span>{'管理员权限' if d['elevated'] else '普通权限 · %d 个目录未读取' % d['denied']}</span>
        <span>体积为扫描时刻估算</span>
      </div>
    </section>

    <section id="top">
      <div class="sec-h"><span class="no">02</span><h2>占用排行</h2>
        <span class="lead">按单项体量排序 · 前 {len(d['top'])} 名</span></div>
      <div class="rank-list">{_rank(d)}</div>
    </section>

    <section id="advice">
      <div class="sec-h"><span class="no">03</span><h2>执行建议</h2>
        <span class="lead">按收益/风险排序</span></div>
      <p class="lede">{d['overview']}</p>
      <ol class="steps-list">{prio}</ol>
    </section>

    <section id="tiers" style="margin-top:44px">
      <div class="sec-h"><span class="no">04—06</span><h2>逐项清单</h2>
        <span class="lead">{d['count']['green']} + {d['count']['yellow']} + {d['count']['red']} 项</span></div>
      <div class="filters">
        <button class="chip" data-tier="all" aria-pressed="true">全部 <span class="c">{sum(d['count'].values())}</span></button>
        <button class="chip" data-tier="green" aria-pressed="false">可自动清理 <span class="c">{d['count']['green']}</span></button>
        <button class="chip" data-tier="yellow" aria-pressed="false">需人工判断 <span class="c">{d['count']['yellow']}</span></button>
        <button class="chip" data-tier="red" aria-pressed="false">谨慎清理 <span class="c">{d['count']['red']}</span></button>
        <div class="search">
          <svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <circle cx="7" cy="7" r="4.6" stroke="currentColor" stroke-width="1.5"/>
            <path d="M10.4 10.4L14 14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
          <input id="q" type="search" placeholder="搜索名称、路径或类型" aria-label="搜索条目">
        </div>
      </div>
      {''.join(tiers_html)}
      <div class="empty" id="empty">没有匹配的条目 —— 换个关键词，或点「全部」。</div>
    </section>

    <section id="long">
      <div class="sec-h"><span class="no">07</span><h2>长期优化建议</h2>
        <span class="lead">把一次性清理变成习惯</span></div>
      <div class="lt-grid">{lt}</div>
    </section>
  </main>
</div>
<footer>报告由 storage-analyzer 生成 · 体积为扫描时刻估算值（系统文件、卷影副本、硬链接可能造成少量偏差）·
  删除前请确认路径 · 路径文字可直接拖选复制，也可点「复制」按钮。</footer>
<div id="toast"></div>
"""

    return (
        '<!DOCTYPE html><html lang="zh-CN" data-theme="light"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>方案 A · Aperture — C 盘空间分析</title>'
        '<script>' + FOUC + '</script><style>' + CSS + '</style></head><body>'
        + body + '<script>' + SHARED_JS + JS + '</script></body></html>'
    )
