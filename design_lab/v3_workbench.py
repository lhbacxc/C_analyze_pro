# -*- coding: utf-8 -*-
"""方案 3 · Workbench —— 三栏主从工作台：左侧清单、中间详情、右侧操作。"""
from prep import e, SHARED_JS

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
:root{
  --bg:#0e1014; --panel:#13161b; --panel2:#181c22; --panel3:#1d222a;
  --ink:#eef1f5; --ink2:#a3acb9; --ink3:#6e7784; --ink4:#4a525d;
  --line:rgba(255,255,255,.065); --line2:rgba(255,255,255,.115);
  --g:#34d399; --y:#fbbf24; --r:#f87171; --b:#60a5fa;
  --g-bg:rgba(52,211,153,.12); --y-bg:rgba(251,191,36,.12); --r-bg:rgba(248,113,113,.12);
  --mono:"SF Mono","Cascadia Mono",ui-monospace,Consolas,monospace;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI Variable Text","Segoe UI","PingFang SC",
    "Microsoft YaHei",system-ui,sans-serif;
}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:13px;
  line-height:1.6;-webkit-font-smoothing:antialiased;font-variant-numeric:tabular-nums;
  overflow:hidden}
::selection{background:rgba(96,165,250,.35);color:#fff}
/* 顶栏 */
.appbar{height:54px;display:flex;align-items:center;gap:16px;padding:0 18px;
  border-bottom:1px solid var(--line);background:linear-gradient(180deg,#151920,#111419)}
.logo{display:flex;align-items:center;gap:9px;font-weight:620;font-size:13px;letter-spacing:-.01em}
.logo i{width:20px;height:20px;border-radius:6px;background:linear-gradient(150deg,#e9edf2,#9aa3b0);
  box-shadow:inset 0 1px 0 #fff}
.logo small{color:var(--ink3);font-weight:450;font-size:11.5px}
.appbar .vr{width:1px;height:20px;background:var(--line2)}
.diskchip{display:flex;align-items:center;gap:10px;font-size:12px;color:var(--ink2)}
.diskchip .ring{width:22px;height:22px;transform:rotate(-90deg)}
.diskchip b{color:var(--ink);font-weight:600}
.appbar .sp{flex:1}
.badge{font-size:10.5px;letter-spacing:.06em;color:var(--ink3);border:1px solid var(--line2);
  border-radius:5px;padding:3px 7px;text-transform:uppercase}
.badge.live{color:var(--g);border-color:rgba(52,211,153,.3);background:var(--g-bg)}
/* 主壳 */
.shell{display:grid;grid-template-columns:288px minmax(0,1fr);height:calc(100vh - 54px)}
/* 左栏 */
.list{display:flex;flex-direction:column;border-right:1px solid var(--line);background:var(--panel);
  min-height:0}
.lhead{padding:14px 14px 10px;border-bottom:1px solid var(--line);flex:0 0 auto}
.lhead .t{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:10px}
.lhead h2{font-size:12px;font-weight:600;letter-spacing:.04em;color:var(--ink2);margin:0;
  text-transform:uppercase}
.lhead .cnt{font-size:11px;color:var(--ink3)}
.tabs{display:flex;gap:2px;background:var(--bg);border:1px solid var(--line);border-radius:8px;
  padding:2px;margin-bottom:8px}
.tab{flex:1;appearance:none;font:inherit;font-size:11px;font-weight:550;color:var(--ink3);
  background:transparent;border:0;border-radius:6px;padding:5px 0;cursor:pointer;transition:.14s;
  display:flex;align-items:center;justify-content:center;gap:5px}
.tab:hover{color:var(--ink2)}
.tab[aria-selected="true"]{background:var(--panel3);color:var(--ink);box-shadow:0 1px 0 rgba(255,255,255,.05) inset}
.tab .n{font-size:10px;color:var(--ink4)}
.tab[aria-selected="true"] .n{color:var(--ink3)}
.srch{position:relative}
.srch input{width:100%;font:inherit;font-size:12px;color:var(--ink);background:var(--bg);
  border:1px solid var(--line);border-radius:7px;padding:6px 9px 6px 27px;transition:.15s}
.srch input::placeholder{color:var(--ink4)}
.srch input:focus{outline:none;border-color:rgba(96,165,250,.5);box-shadow:0 0 0 3px rgba(96,165,250,.12)}
.srch svg{position:absolute;left:9px;top:50%;transform:translateY(-50%);color:var(--ink4)}
.rows{overflow-y:auto;flex:1;min-height:0;padding:6px 6px 14px}
.glabel{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink4);
  padding:12px 9px 5px;display:flex;align-items:center;gap:7px}
.glabel i{width:5px;height:5px;border-radius:50%}
.glabel .s{margin-left:auto;letter-spacing:0;font-size:10px;text-transform:none}
.row{width:100%;appearance:none;font:inherit;text-align:left;background:transparent;border:0;
  border-radius:8px;padding:7px 9px 8px;cursor:pointer;color:var(--ink2);display:block;
  position:relative;transition:background .13s,color .13s}
.row:hover{background:rgba(255,255,255,.045);color:var(--ink)}
.row:focus-visible{outline:2px solid rgba(96,165,250,.65);outline-offset:-2px}
.row.on{background:var(--panel3);color:var(--ink)}
.row.on::before{content:"";position:absolute;left:0;top:7px;bottom:7px;width:2px;border-radius:2px;
  background:currentColor;opacity:.85}
.row .r1{display:flex;align-items:baseline;gap:7px}
.row .nm{flex:1;min-width:0;font-size:12.4px;font-weight:520;white-space:nowrap;overflow:hidden;
  text-overflow:ellipsis}
.row .sz{font-size:11px;color:var(--ink3);white-space:nowrap;font-variant-numeric:tabular-nums}
.row.on .sz{color:var(--ink2)}
.row .r2{display:flex;align-items:center;gap:6px;margin-top:2px}
.row .ty{font-size:10px;color:var(--ink4);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.row .mini{flex:1;height:2px;border-radius:2px;background:rgba(255,255,255,.09);overflow:hidden}
.row .mini i{display:block;height:100%;border-radius:2px;background:var(--ink3)}
.row.on .mini i{background:var(--ink3)}
.row.g.on::before{background:var(--g)} .row.y.on::before{background:var(--y)}
.row.r.on::before{background:var(--r)}
.row .dot{width:6px;height:6px;border-radius:50%;flex:0 0 6px}
.dot.g{background:var(--g)} .dot.y{background:var(--y)} .dot.r{background:var(--r)}
/* 详情 */
.detail{overflow-y:auto;min-height:0;position:relative}
.pane{display:none;padding:26px 34px 70px;max-width:1120px}
.pane.on{display:block}
.dgrid{display:grid;grid-template-columns:minmax(0,1fr) 226px;gap:34px;align-items:start}
.kicker{font-size:11px;color:var(--ink3);letter-spacing:.04em;display:flex;align-items:center;
  gap:8px;margin-bottom:8px}
.kicker .k1{color:var(--ink2)}
.pill{font-size:10px;font-weight:600;letter-spacing:.03em;padding:2px 7px;border-radius:5px;
  border:1px solid var(--line2);color:var(--ink3)}
.pill.g{color:var(--g);border-color:rgba(52,211,153,.32);background:var(--g-bg)}
.pill.y{color:var(--y);border-color:rgba(251,191,36,.32);background:var(--y-bg)}
.pill.r{color:var(--r);border-color:rgba(248,113,113,.32);background:var(--r-bg)}
h1{font-size:23px;font-weight:620;letter-spacing:-.022em;margin:0 0 4px;line-height:1.25;
  display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
h1 .sz{font-size:15px;font-weight:550;color:var(--ink2);letter-spacing:-.01em}
.pathrow{display:flex;align-items:center;gap:8px;margin-top:9px;padding:6px 8px 6px 10px;
  background:var(--panel);border:1px solid var(--line);border-radius:7px}
.pathrow span{font-family:var(--mono);font-size:11.5px;color:var(--ink2);flex:1;min-width:0;
  word-break:break-all;user-select:text;cursor:text}
.cp{appearance:none;font:inherit;font-family:var(--mono);font-size:9.5px;letter-spacing:.06em;
  color:var(--ink3);background:transparent;border:1px solid var(--line2);border-radius:5px;
  padding:2px 6px;cursor:pointer;transition:.14s;white-space:nowrap}
.cp:hover{color:var(--ink);border-color:var(--ink3);background:rgba(255,255,255,.05)}
.cp.copied{color:var(--g);border-color:rgba(52,211,153,.5)}
/* 区块 */
.blk{margin-top:24px;padding-top:16px;border-top:1px solid var(--line)}
.blk-h{font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink4);
  margin-bottom:9px;display:flex;align-items:center;gap:8px}
.blk-h::after{content:"";flex:1;height:1px;background:var(--line)}
.blk p{margin:0 0 9px;font-size:12.8px;color:var(--ink2);line-height:1.72;max-width:72ch}
.blk p:last-child{margin-bottom:0}
.kv{display:flex;gap:10px;font-size:12.3px;color:var(--ink2);margin-bottom:6px}
.kv .k{color:var(--ink4);flex:0 0 60px;font-size:11.5px}
.warn{background:var(--y-bg);border:1px solid rgba(251,191,36,.22);border-radius:8px;
  padding:9px 11px;font-size:12.2px;color:#eccb8b;line-height:1.65;margin-top:8px}
.info{background:rgba(96,165,250,.1);border:1px solid rgba(96,165,250,.22);border-radius:8px;
  padding:9px 11px;font-size:12.2px;color:#a9c8f5;line-height:1.65;margin-top:8px}
ul.todo{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:7px}
ul.todo li{position:relative;padding-left:19px;font-size:12.4px;color:var(--ink2);line-height:1.65}
ul.todo li::before{content:"";position:absolute;left:2px;top:7px;width:5px;height:5px;
  border-radius:50%;background:var(--ink4)}
/* 构成 */
.tbl{border:1px solid var(--line);border-radius:9px;overflow:hidden;background:var(--panel)}
.tbl .th2,.tbl .tr{display:grid;grid-template-columns:minmax(0,1fr) 84px;gap:12px;padding:7px 11px;
  align-items:center}
.tbl .th2{font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:var(--ink4);
  background:var(--panel2);border-bottom:1px solid var(--line)}
.tbl .tr{border-bottom:1px solid var(--line);transition:background .13s}
.tbl .tr:last-child{border-bottom:none}
.tbl .tr:hover{background:rgba(255,255,255,.025)}
.tbl .nm{font-family:var(--mono);font-size:11.2px;color:var(--ink2);word-break:break-all;
  display:flex;align-items:center;gap:7px;user-select:text}
.tbl .nm.l2{padding-left:18px;color:var(--ink3)}
.tbl .nm i{width:5px;height:5px;border-radius:1px;background:var(--ink4);flex:0 0 5px}
.tbl .nm i.dir{background:var(--b);opacity:.85}
.tbl .sz{text-align:right;font-size:11.2px;font-weight:550;white-space:nowrap}
/* 路径 */
.plist{display:flex;flex-direction:column;gap:4px}
.plist .pi{display:flex;align-items:center;gap:8px;font-family:var(--mono);font-size:11px;
  color:var(--ink2);background:var(--panel);border:1px solid var(--line);border-radius:6px;
  padding:5px 8px}
.plist .pi span{flex:1;min-width:0;word-break:break-all;user-select:text;cursor:text}
code.cmd{display:block;position:relative;margin-top:8px;font-family:var(--mono);font-size:11.5px;
  color:var(--ink);background:var(--panel2);border:1px solid var(--line);border-radius:8px;
  padding:9px 66px 9px 11px;white-space:pre-wrap;word-break:break-all;line-height:1.6}
code.cmd .cp{position:absolute;right:7px;top:7px}
/* 右操作栏 */
.rail{position:sticky;top:0;padding-top:4px}
.rail .lbl{font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink4);
  margin-bottom:8px}
.acts{display:flex;flex-direction:column;gap:6px}
.b{appearance:none;font:inherit;font-size:12.3px;font-weight:560;padding:9px 11px;cursor:pointer;
  border-radius:8px;border:1px solid var(--line2);background:var(--panel2);color:var(--ink);
  transition:.14s;display:flex;align-items:center;justify-content:space-between;gap:8px;
  text-align:left}
.b:hover{background:var(--panel3);border-color:var(--ink4)}
.b:active{transform:translateY(.5px)}
.b .k{font-family:var(--mono);font-size:9px;letter-spacing:.1em;color:var(--ink4)}
.b.pri{background:#eef1f5;border-color:#eef1f5;color:#0e1014}
.b.pri:hover{background:#fff;border-color:#fff}
.b.pri .k{color:rgba(14,16,20,.5)}
.b.dgr{background:transparent;border-color:rgba(248,113,113,.28);color:#fca5a5}
.b.dgr:hover{background:var(--r-bg);border-color:var(--r);color:#fecaca}
.b.off{background:transparent;border-style:dashed;color:var(--ink4);cursor:help}
.b.off:hover{background:transparent;border-color:var(--line2);color:var(--ink3)}
.rail .meta{margin-top:16px;padding-top:13px;border-top:1px solid var(--line);
  display:flex;flex-direction:column;gap:7px}
.rail .meta div{display:flex;justify-content:space-between;font-size:11.5px;color:var(--ink3)}
.rail .meta div b{color:var(--ink2);font-weight:550}
.rail .tip{font-size:11px;color:var(--ink4);line-height:1.65;margin-top:14px;
  padding-top:12px;border-top:1px solid var(--line)}
/* 总览页 */
.ov-hero{display:flex;align-items:flex-end;gap:26px;flex-wrap:wrap;margin-bottom:22px}
.ov-num{font-size:52px;font-weight:620;letter-spacing:-.045em;line-height:.92}
.ov-num small{font-size:14px;font-weight:550;color:var(--ink3);letter-spacing:0;margin-left:8px}
.ov-sub{font-size:12px;color:var(--ink3);line-height:1.7;padding-bottom:5px}
.ov-sub b{color:var(--ink2);font-weight:600}
.stack{height:10px;border-radius:5px;background:rgba(255,255,255,.06);display:flex;
  overflow:hidden;gap:2px;margin-bottom:12px}
.stack i{display:block;height:100%}
.stack i:first-child{border-radius:5px 0 0 5px}
.stack i:last-child{border-radius:0 5px 5px 0}
.lg{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:11.5px;color:var(--ink2)}
.lg span{display:flex;align-items:center;gap:7px}
.lg i{width:7px;height:7px;border-radius:2px}
.lg b{color:var(--ink);font-weight:600}
.kpi{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--line);
  border-radius:10px;overflow:hidden;background:var(--panel);margin-top:22px}
.kpi > div{padding:13px 14px;border-right:1px solid var(--line)}
.kpi > div:last-child{border-right:none}
.kpi .k{font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:var(--ink4);
  margin-bottom:4px}
.kpi .v{font-size:18px;font-weight:600;letter-spacing:-.02em}
.kpi .v small{font-size:11px;color:var(--ink3);font-weight:500;margin-left:4px}
ol.pri{margin:0;padding:0;list-style:none;counter-reset:p;display:flex;flex-direction:column;gap:0}
ol.pri li{counter-increment:p;display:grid;grid-template-columns:26px minmax(0,1fr);gap:10px;
  padding:9px 0;border-bottom:1px solid var(--line);font-size:12.5px;color:var(--ink2);
  line-height:1.65}
ol.pri li:last-child{border-bottom:none}
ol.pri li::before{content:counter(p);font-size:10.5px;color:var(--ink4);font-family:var(--mono);
  padding-top:2px}
ol.pri li b{color:var(--ink);font-weight:600}
.lt{display:flex;flex-direction:column}
.lt div{padding:8px 0;border-bottom:1px solid var(--line);font-size:12.4px;color:var(--ink2);
  line-height:1.65;display:flex;gap:10px}
.lt div:last-child{border-bottom:none}
.lt div i{font-family:var(--mono);font-size:10px;color:var(--ink4);font-style:normal;flex:0 0 auto;
  padding-top:2px}
/* 空态 */
.empty{display:none;padding:60px 20px;text-align:center}
.empty.on{display:block}
.empty .ic{width:34px;height:34px;margin:0 auto 12px;border-radius:9px;background:var(--panel2);
  border:1px solid var(--line2);display:flex;align-items:center;justify-content:center;
  color:var(--ink4);font-size:15px}
.empty p{margin:0;font-size:12.5px;color:var(--ink3)}
.empty .hint{font-size:11.5px;color:var(--ink4);margin-top:5px}
/* 滚动条 */
::-webkit-scrollbar{width:9px;height:9px}
::-webkit-scrollbar-thumb{background:rgba(255,255,255,.1);border-radius:6px;
  border:2px solid transparent;background-clip:padding-box}
::-webkit-scrollbar-thumb:hover{background:rgba(255,255,255,.18);background-clip:padding-box}
::-webkit-scrollbar-track{background:transparent}
:focus-visible{outline:2px solid rgba(96,165,250,.7);outline-offset:2px}
#toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,14px);opacity:0;
  background:#eef1f5;color:#0e1014;border-radius:9px;padding:9px 16px;font-size:12px;
  font-weight:520;box-shadow:0 20px 50px -16px #000;pointer-events:none;z-index:99;
  max-width:min(540px,88vw);line-height:1.55;transition:.2s}
#toast.show{opacity:1;transform:translate(-50%,0)}
#toast.bad{background:var(--r);color:#1a0707}
@media (max-width:1000px){
  body{overflow:auto}
  .appbar{height:auto;padding:10px 14px;flex-wrap:wrap;gap:10px}
  .appbar .badge:not(.live){display:none}
  .appbar .vr{display:none}
  .logo small{display:none}
  .shell{grid-template-columns:minmax(0,1fr);height:auto}
  .list{border-right:none;border-bottom:1px solid var(--line)}
  .rows{max-height:34vh}
  .detail{overflow:visible}
  .dgrid{grid-template-columns:minmax(0,1fr)}
  .rail{position:static;order:2}
  .kpi{grid-template-columns:1fr 1fr}
  .pane{padding:20px 18px 60px}
  h1{font-size:19px}
}
@media (max-width:640px){
  .diskchip{display:none}
  .appbar{gap:8px;padding:8px 12px}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

JS = r"""
(function(){
  var panes = [].slice.call(document.querySelectorAll('.pane'));
  var rows = [].slice.call(document.querySelectorAll('.row[data-go]'));
  var detail = document.getElementById('detail');
  var tabs = [].slice.call(document.querySelectorAll('.tab[data-tier]'));
  var q = document.getElementById('q');
  var cur = 'all';

  function show(id, push){
    var found = false;
    panes.forEach(function(p){
      var on = p.id === 'p-' + id;
      p.classList.toggle('on', on);
      if(on) found = true;
    });
    if(!found) return;
    rows.forEach(function(r){ r.classList.toggle('on', r.getAttribute('data-go') === id); });
    detail.scrollTop = 0;
    if(push && history.replaceState){ history.replaceState(null, '', '#' + id); }
    var active = rows.filter(function(r){ return r.getAttribute('data-go') === id; })[0];
    if(active && active.scrollIntoView){ active.scrollIntoView({block:'nearest'}); }
  }

  rows.forEach(function(r){
    r.addEventListener('click', function(){ show(r.getAttribute('data-go'), true); });
  });

  function apply(){
    var kw = (q.value || '').trim().toLowerCase();
    var n = 0;
    rows.forEach(function(r){
      var tier = r.getAttribute('data-tier');
      var okT = cur === 'all' || tier === cur || tier === 'ov';
      var okK = !kw || (r.getAttribute('data-kw') || '').indexOf(kw) > -1;
      var ok = okT && okK;
      r.style.display = ok ? '' : 'none';
      if(ok && tier !== 'ov') n++;
    });
    document.querySelectorAll('.glabel').forEach(function(g){
      var t = g.getAttribute('data-for');
      var any = rows.some(function(r){
        return r.getAttribute('data-tier') === t && r.style.display !== 'none'; });
      g.style.display = any ? '' : 'none';
    });
    document.getElementById('cnt').textContent = n;
    document.getElementById('empty').classList.toggle('on', n === 0);
  }
  tabs.forEach(function(t){
    t.addEventListener('click', function(){
      cur = t.getAttribute('data-tier');
      tabs.forEach(function(x){ x.setAttribute('aria-selected', x === t ? 'true' : 'false'); });
      apply();
      var first = rows.filter(function(r){
        return r.getAttribute('data-tier') === cur && r.style.display !== 'none'; })[0];
      if(cur !== 'all' && first) show(first.getAttribute('data-go'), true);
    });
  });
  q.addEventListener('input', apply);

  document.addEventListener('keydown', function(ev){
    if(ev.target.tagName === 'INPUT') return;
    if(ev.key !== 'j' && ev.key !== 'k' && ev.key !== 'ArrowDown' && ev.key !== 'ArrowUp') return;
    var vis = rows.filter(function(r){ return r.style.display !== 'none'; });
    var i = vis.findIndex(function(r){ return r.classList.contains('on'); });
    var next = (ev.key === 'j' || ev.key === 'ArrowDown') ? i + 1 : i - 1;
    if(next < 0) next = 0;
    if(next >= vis.length) next = vis.length - 1;
    if(vis[next]){ ev.preventDefault(); show(vis[next].getAttribute('data-go'), true); }
  });

  var h = (location.hash || '').replace('#', '');
  if(h){ show(h, false); }
})();
"""


def _item_pane(it, tier, idx):
    kw = (it["title"] + " " + it["path"] + " " + it["type"] + " " + it["desc"]).lower()
    left = []
    if it["desc"]:
        left.append('<div class="blk"><div class="blk-h">说明</div><p>%s</p>%s%s</div>'
                    % (e(it["desc"]),
                       ('<div class="kv"><span class="k">先关闭</span><span>%s</span></div>' % e(it["close"]))
                       if it["close"] else "",
                       ('<div class="warn">%s</div>' % e(it["risk"])) if it["risk"] else ""))
    elif it["risk"]:
        left.append('<div class="blk"><div class="blk-h">风险</div><div class="warn">%s</div></div>'
                    % e(it["risk"]))
    if it["note"]:
        left.append('<div class="blk"><div class="blk-h">提示</div><div class="info">%s</div></div>'
                    % e(it["note"]))
    if it["steps"]:
        left.append('<div class="blk"><div class="blk-h">正确做法</div><ul class="todo">%s</ul></div>'
                    % "".join("<li>%s</li>" % e(s) for s in it["steps"]))
    if it["breakdown"]:
        rows = "".join(
            '<div class="tr"><div class="nm%s"><i class="%s"></i>%s</div>'
            '<div class="sz">%s</div></div>'
            % (" l2" if r["level"] > 1 else "", r["kind"], e(r["name"]), e(r["size"]))
            for r in it["breakdown"])
        left.append('<div class="blk"><div class="blk-h">内部构成 · 体积降序 · %d 项</div>'
                    '<div class="tbl"><div class="th2"><span>名称</span>'
                    '<span style="text-align:right">体积</span></div>%s</div></div>'
                    % (len(it["breakdown"]), rows))
    if len(it["paths"]) > 1:
        lis = "".join('<div class="pi"><span>%s</span><button class="cp" data-copy="%s">复制</button></div>'
                      % (e(p), e(p)) for p in it["paths"])
        left.append('<div class="blk"><div class="blk-h">涉及 %d 个位置</div>'
                    '<div class="plist">%s</div></div>' % (len(it["paths"]), lis))
    for c in it["cmds"]:
        if c.get("label"):
            left.append('<div class="blk"><div class="blk-h">%s</div>'
                        '<code class="cmd"><button class="cp" data-copy="%s">复制</button>%s</code></div>'
                        % (e(c["label"]), e(c["cmd"]), e(c["cmd"])))
        else:
            left.append('<div class="blk"><code class="cmd">'
                        '<button class="cp" data-copy="%s">复制</button>%s</code></div>'
                        % (e(c["cmd"]), e(c["cmd"])))

    acts = []
    if it["trash"]:
        acts.append('<button class="b pri" data-demo="移到回收站"><span>移到回收站</span>'
                    '<span class="k">RECYCLE</span></button>')
    else:
        why = it["trash_note"] or "该目录混有用户数据或运行必需文件，没有已核实的安全删除路径。"
        acts.append('<button class="b off" data-why="%s"><span>移到回收站</span>'
                    '<span class="k">N/A</span></button>' % e(why))
    if it["trash"] and tier == "green":
        acts.append('<button class="b dgr" data-demo="永久删除"><span>直接删除</span>'
                    '<span class="k">RM</span></button>')
    else:
        why = ("黄灯/红灯项含用户数据，只允许移入回收站（可还原）。" if it["trash"]
               else (it["trash_note"] or "没有已核实的安全删除路径。"))
        acts.append('<button class="b off" data-why="%s"><span>直接删除</span>'
                    '<span class="k">N/A</span></button>' % e(why))
    if it["openable"]:
        acts.append('<button class="b" data-demo="在资源管理器中定位"><span>%s</span>'
                    '<span class="k">OPEN</span></button>' % e(it["open_label"]))
    else:
        acts.append('<button class="b off" data-why="该路径无法在此报告中直接定位。">'
                    '<span>在资源管理器打开</span><span class="k">N/A</span></button>')

    tip = ('可还原，需清空回收站才真正释放；直接删除立即释放且不可恢复。'
           if tier == "green" else '「打开」只定位查看，不会删除任何文件。')
    tiername = {"green": "可自动清理", "yellow": "需人工判断", "red": "谨慎清理"}[tier]

    return (
        '<section class="pane" id="p-%d"><div class="dgrid"><div>'
        '<div class="kicker"><span class="pill %s">%s</span>'
        '<span class="k1">%s</span><span>·</span><span>第 %02d 项</span></div>'
        '<h1>%s<span class="sz">%s</span></h1>'
        '<div class="pathrow"><span>%s</span>'
        '<button class="cp" data-copy="%s">复制路径</button></div>'
        '%s</div>'
        '<div class="rail"><div class="lbl">操作</div><div class="acts">%s</div>'
        '<div class="meta"><div><span>类别</span><b>%s</b></div>'
        '<div><span>体积</span><b>%s</b></div>'
        '<div><span>路径数</span><b>%d</b></div></div>'
        '<div class="tip">%s</div></div>'
        '</div></section>'
        % (idx, tier[0] if tier != "yellow" else "y", tiername, e(it["type"] or "—"), idx,
           e(it["title"]), e(it["size"]), e(it["path"]),
           e("\n".join(it["paths"]) or it["path"]), "".join(left), "".join(acts),
           e(it["type"] or "—"), e(it["size"]), len(it["paths"]), e(tip)))


def _overview_pane(d):
    used = d["used"]
    pct = lambda v: max(0.0, min(100.0, v / used * 100)) if used else 0.0
    segs = [("--g", d["green"], "可自动清理"), ("--y", d["yellow"], "需人工判断"),
            ("--r", d["red"], "谨慎清理"), ("rgba(255,255,255,.14)", d["other"], "系统及其他")]
    stack = "".join('<i style="width:%.2f%%;background:%s"></i>' % (pct(v), c) for c, v, _ in segs)
    lg = "".join('<span><i style="background:%s"></i>%s <b>%.1f GB</b></span>' % (c, n, v)
                 for c, v, n in segs)
    pri = "".join("<li><span>%s</span></li>" % p for p in d["priority"])
    lt = "".join('<div><i>%02d</i><span>%s</span></div>' % (i + 1, e(x))
                 for i, x in enumerate(d["long_term"]))
    return (
        '<section class="pane on" id="p-overview"><div class="dgrid"><div>'
        '<div class="kicker"><span class="pill">总览</span>'
        '<span class="k1">%s 盘 · %s</span><span>·</span><span>%s</span></div>'
        '<div class="ov-hero"><div class="ov-num">%.1f<small>GB 已用</small></div>'
        '<div class="ov-sub">总容量 <b>%.0f GB</b> · 可用 <b>%.1f GB</b><br>'
        '已用 <b>%.0f%%</b> · 可释放 <b>%.1f GB</b>（含判断项）</div></div>'
        '<div class="stack">%s</div><div class="lg">%s</div>'
        '<div class="kpi">'
        '<div><div class="k">总容量</div><div class="v">%.0f<small>GB</small></div></div>'
        '<div><div class="k">可用</div><div class="v">%.1f<small>GB</small></div></div>'
        '<div><div class="k">可立刻释放</div><div class="v" style="color:var(--g)">%.1f<small>GB</small></div></div>'
        '<div><div class="k">最多可释放</div><div class="v">%.1f<small>GB</small></div></div>'
        '</div>'
        '<div class="blk"><div class="blk-h">执行建议 · 按收益/风险排序</div><p>%s</p>'
        '<ol class="pri" style="margin-top:10px">%s</ol></div>'
        '<div class="blk"><div class="blk-h">长期优化建议</div><div class="lt">%s</div></div>'
        '</div><div class="rail"><div class="lbl">本次扫描</div>'
        '<div class="meta" style="margin-top:0;padding-top:0;border-top:none">'
        '<div><span>主机</span><b>%s</b></div>'
        '<div><span>用户</span><b>%s</b></div>'
        '<div><span>权限</span><b>%s</b></div>'
        '<div><span>未读取目录</span><b>%d</b></div>'
        '<div><span>时间</span><b>%s</b></div></div>'
        '<div class="tip">扫描全程只读。右侧清单里每一项都能单独展开查看，'
        '选中后用 J / K 键上下切换。</div></div></div></section>'
        % (e(d["disk_name"]), e(d["hostname"]), e(d["generated_at"]),
           d["used"], d["total"], d["free"], d["used_pct"], d["releasable"],
           stack, lg, d["total"], d["free"], d["green_only"], d["releasable"],
           d["overview"], pri, lt,
           e(d["hostname"]), e(d["user"]), "管理员" if d["elevated"] else "普通用户",
           d["denied"], e(d["generated_at"])))


def build(d):
    mx = max([x["gb"] for x in d["top"]] + [1])
    rows = ['<button class="row ov on" data-go="overview" data-tier="ov" data-kw="总览 overview">'
            '<div class="r1"><span class="nm">总览</span>'
            '<span class="sz">%.1f GB</span></div>'
            '<div class="r2"><span class="ty">磁盘 / 建议 / 长期</span>'
            '<span class="mini"><i style="width:100%%"></i></span></div></button>'
            % d["used"]]
    panes = [_overview_pane(d)]
    labels = {"green": "可自动清理", "yellow": "需人工判断", "red": "谨慎清理"}
    idx = 0
    for t in d["tiers"]:
        if not t["items"]:
            continue
        rows.append('<div class="glabel" data-for="%s"><i class="dot %s"></i>%s'
                    '<span class="s">%s</span></div>'
                    % (t["key"], t["key"][0], e(labels[t["key"]]), e(t["stat"])))
        for it in t["items"]:
            idx += 1
            kw = e((it["title"] + " " + it["path"] + " " + it["type"] + " " + it["desc"]).lower())
            rows.append(
                '<button class="row %s" data-go="%d" data-tier="%s" data-kw="%s">'
                '<div class="r1"><span class="nm">%s</span><span class="sz">%s</span></div>'
                '<div class="r2"><span class="ty">%s</span>'
                '<span class="mini"><i style="width:%.0f%%"></i></span></div></button>'
                % (t["key"][0], idx, t["key"], kw, e(it["title"]), e(it["size"]),
                   e(it["type"] or "—"), it["gb"] / mx * 100))
            panes.append(_item_pane(it, t["key"], idx))

    body = f"""
<div class="appbar">
  <div class="logo"><i></i>Storage Analyzer<small>/ 空间报告</small></div>
  <span class="vr"></span>
  <div class="diskchip">
    <svg class="ring" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
      <circle cx="12" cy="12" r="9" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="3"/>
      <circle cx="12" cy="12" r="9" fill="none" stroke="#60a5fa" stroke-width="3"
        stroke-linecap="round" stroke-dasharray="{d['used_pct']/100*56.55:.2f} 56.55"/>
    </svg>
    <span><b>{e(d['disk_name'])}</b> {d['used']:.0f} / {d['total']:.0f} GB</span>
  </div>
  <span class="sp"></span>
  <span class="badge live">只读扫描</span>
  <span class="badge">{'管理员' if d['elevated'] else '普通权限'}</span>
  <span class="badge">{e(d['generated_at'])}</span>
</div>
<div class="shell">
  <aside class="list">
    <div class="lhead">
      <div class="t"><h2>清单</h2><span class="cnt"><b id="cnt">{sum(d['count'].values())}</b> 项</span></div>
      <div class="tabs" role="tablist">
        <button class="tab" data-tier="all" aria-selected="true">全部</button>
        <button class="tab" data-tier="green" aria-selected="false">自动<span class="n">{d['count']['green']}</span></button>
        <button class="tab" data-tier="yellow" aria-selected="false">判断<span class="n">{d['count']['yellow']}</span></button>
        <button class="tab" data-tier="red" aria-selected="false">谨慎<span class="n">{d['count']['red']}</span></button>
      </div>
      <div class="srch">
        <svg width="13" height="13" viewBox="0 0 16 16" fill="none" aria-hidden="true">
          <circle cx="7" cy="7" r="4.5" stroke="currentColor" stroke-width="1.6"/>
          <path d="M10.4 10.4L14 14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
        </svg>
        <input id="q" type="search" placeholder="搜索名称 / 路径 / 类型" aria-label="搜索条目">
      </div>
    </div>
    <div class="rows" id="rows">{''.join(rows)}</div>
    <div class="empty" id="empty"><div class="ic">∅</div><p>没有匹配的条目</p>
      <p class="hint">清空关键词，或切回「全部」</p></div>
  </aside>
  <main class="detail" id="detail">{''.join(panes)}</main>
</div>
<div id="toast"></div>
"""
    return ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>方案 C · Workbench — C 盘空间分析</title><style>' + CSS + '</style></head><body>'
            + body + '<script>' + SHARED_JS + JS + '</script></body></html>')
