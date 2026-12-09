# -*- coding: utf-8 -*-
"""报告样式与前端脚本（暖纸底色 · 三栏工作台）。

两个运行形态共用同一套 HTML：
  live    由 server.py 提供，helper 为空（相对路径调 /api/*）
  static  由 build_report.py 生成的本地副本；若关联了正在运行的服务，
          helper 为 http://127.0.0.1:<port>，按钮同样可点；否则按钮虚线化并说明原因。
"""

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
:root{
  --bg:#f1eee7; --surface:#fcfbf8; --surface2:#f7f4ed; --surface3:#ece7db;
  --ink:#201e1a; --ink2:#56504a; --ink3:#6f685c; --ink4:#94897a;
  --line:rgba(32,30,26,.09); --line2:rgba(32,30,26,.17);
  --acc:#35558a; --acc2:#2a4674; --acc-soft:rgba(53,85,138,.10);
  --g:#3f6b3d; --y:#96690f; --r:#9b2c22; --stone:#a2947a; --track:#dcd1bb;
  --g-soft:rgba(63,107,61,.11); --y-soft:rgba(150,105,15,.13); --r-soft:rgba(160,58,41,.10);
  --warn-bg:#f5eddb;
  --mono:"SF Mono","Cascadia Mono",ui-monospace,Consolas,monospace;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI Variable Text","Segoe UI","PingFang SC",
    "Microsoft YaHei",system-ui,sans-serif;
  --shadow-sm:0 1px 2px rgba(32,30,26,.06);
}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:15px;
  line-height:1.65;-webkit-font-smoothing:antialiased;font-variant-numeric:tabular-nums;
  overflow:hidden;display:flex;flex-direction:column;height:100vh}
::selection{background:rgba(53,85,138,.18)}
/* ---------- 顶栏 ---------- */
.appbar{flex:0 0 auto;background:var(--surface);border-bottom:1px solid var(--line);
  position:relative;z-index:5}
.appbar-in{max-width:1440px;margin:0 auto;height:62px;display:flex;align-items:center;gap:18px;
  padding:0 44px 0 16px}
.logo{display:flex;align-items:center;gap:11px;font-weight:640;font-size:15px;letter-spacing:-.01em;
  white-space:nowrap}
.logo i{width:25px;height:25px;border-radius:7px;background:linear-gradient(150deg,#4a443a,#24211c);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.28), 0 1px 2px rgba(32,30,26,.22);flex:0 0 auto}
.logo small{color:var(--ink3);font-weight:450;font-size:13px}
.appbar .vr{width:1px;height:22px;background:var(--line2);flex:0 0 auto}
.diskchip{display:flex;align-items:center;gap:11px;font-size:14px;color:var(--ink2);
  white-space:nowrap}
.diskchip b{color:var(--ink);font-weight:620}
.diskchip em{font-style:normal;color:var(--ink3);margin-left:8px}
.appbar .sp{flex:1;min-width:0}
.badge{font-size:12px;letter-spacing:.02em;color:var(--ink3);white-space:nowrap;
  display:inline-flex;align-items:center;gap:6px}
.badge.live{color:var(--g);font-weight:560}
.badge.live::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--g);
  box-shadow:0 0 0 3px rgba(63,107,61,.14)}
.stamp{font-size:12px;color:var(--ink3);white-space:nowrap}
/* ---------- 顶部提示条 ---------- */
.notes{flex:0 0 auto;background:var(--surface);border-bottom:1px solid var(--line)}
.notes .in{max-width:1440px;margin:0 auto;padding:0 44px 0 16px}
.note{display:flex;gap:9px;align-items:flex-start;font-size:13px;line-height:1.6;
  padding:9px 0;border-top:1px solid var(--line)}
.notes .in > .note:first-child{border-top:none}
.note .dot{width:6px;height:6px;border-radius:50%;flex:0 0 6px;margin-top:7px}
.note.n-ok{color:#33502f}
.note.n-ok .dot{background:var(--g)}
.note.n-warn{color:#6f4d09}
.note.n-warn .dot{background:var(--y)}
/* ---------- 主壳 ---------- */
.shell{flex:1;min-height:0;display:grid;grid-template-columns:330px minmax(0,1fr);
  max-width:1440px;margin:0 auto;width:100%}
/* ---------- 左栏 ---------- */
.list{display:flex;flex-direction:column;border-right:1px solid var(--line);
  background:var(--surface2);min-height:0;position:relative}
.lhead{padding:20px 16px 14px;border-bottom:1px solid var(--line);flex:0 0 auto}
.lhead .t{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:12px}
.lhead h2{font-size:13px;font-weight:640;letter-spacing:.05em;color:var(--ink2);margin:0}
.lhead .cnt{font-size:13px;color:var(--ink3)}
.lhead .cnt b{color:var(--ink);font-weight:620}
.tabs{display:flex;gap:4px;background:var(--surface3);border-radius:9px;padding:3px;margin-bottom:11px}
.tab{flex:1 1 auto;appearance:none;font:inherit;font-size:12.5px;font-weight:560;color:var(--ink2);
  background:transparent;border:0;border-radius:7px;padding:7px 3px;cursor:pointer;
  transition:.15s;display:flex;align-items:center;justify-content:center;gap:6px;
  white-space:nowrap;min-width:0}
.tab:hover{background:rgba(255,255,255,.6);color:var(--ink)}
.tab:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.tab[aria-selected="true"]{background:var(--surface);color:var(--ink);
  box-shadow:0 1px 2px rgba(32,30,26,.14), 0 0 0 1px rgba(32,30,26,.07)}
.srch{position:relative}
.srch input{width:100%;font:inherit;font-size:14px;color:var(--ink);background:var(--surface);
  border:1px solid var(--line2);border-radius:8px;padding:8px 11px 8px 32px;transition:.15s}
.srch input::placeholder{color:var(--ink4)}
.srch input:focus{outline:none;border-color:rgba(53,85,138,.55);box-shadow:0 0 0 3px var(--acc-soft)}
.srch svg{position:absolute;left:10px;top:50%;transform:translateY(-50%);color:var(--ink3)}
.rows{overflow-y:auto;flex:1;min-height:0;padding:8px 9px;scrollbar-width:thin}
.glabel{font-size:12px;letter-spacing:.06em;color:var(--ink3);
  padding:16px 10px 7px;display:flex;align-items:center;gap:8px;font-weight:580}
.glabel i{width:7px;height:7px;border-radius:50%;flex:0 0 7px}
.glabel .s{margin-left:auto;letter-spacing:0;font-size:12px}
.row{width:100%;appearance:none;font:inherit;text-align:left;background:transparent;border:0;
  border-radius:9px;padding:9px 11px 9px 16px;cursor:pointer;color:var(--ink2);display:block;
  position:relative;transition:background .13s,box-shadow .13s}
.row::after{content:"";position:absolute;left:0;top:10px;bottom:10px;width:4px;
  border-radius:0 4px 4px 0;background:var(--ink4);transition:width .13s}
.row.g::after{background:var(--g)} .row.y::after{background:var(--y)}
.row.r::after{background:var(--r)}
.row.s-ov::after{display:none}
.row:hover{background:rgba(255,255,255,.78);color:var(--ink)}
.row:focus-visible{outline:2px solid var(--acc);outline-offset:-2px}
.row.on{background:var(--surface);color:var(--ink);
  box-shadow:0 1px 2px rgba(32,30,26,.09), 0 0 0 1px rgba(32,30,26,.08)}
.row.on::after{width:5px}
.row .r1{display:flex;align-items:baseline;gap:9px}
.row .nm{flex:1;min-width:0;font-size:15px;font-weight:580;white-space:nowrap;overflow:hidden;
  text-overflow:ellipsis;letter-spacing:-.006em;padding-right:14px}
.row .sz{font-size:13px;color:var(--ink3);white-space:nowrap;font-weight:500;flex:0 0 auto;
  min-width:58px;text-align:right}
.row.on .sz{color:var(--ink2)}
.row .ty{display:block;font-size:13px;color:var(--ink3);margin-top:2px;white-space:nowrap;
  overflow:hidden;text-overflow:ellipsis}
.dot{width:7px;height:7px;border-radius:50%;flex:0 0 7px}
.dot.g{background:var(--g)} .dot.y{background:var(--y)} .dot.r{background:var(--r)}
.expand{display:none;appearance:none;font:inherit;font-size:14px;font-weight:560;
  color:var(--ink);background:var(--surface);border:1px solid var(--line2);border-radius:8px;
  height:44px;margin:0 9px 10px;cursor:pointer}
.expand:hover{background:var(--surface2)}
.list.full .rows{max-height:none;-webkit-mask-image:none;mask-image:none}
/* ---------- 详情 ---------- */
.detail{overflow-y:auto;min-height:0;background:var(--surface)}
.pane{display:none;padding:26px 44px 80px;max-width:1180px;margin:0 auto}
.pane.on{display:block}
.dgrid{display:grid;grid-template-columns:minmax(0,1fr) 272px;
  grid-template-areas:"head rail" "body rail";gap:0 48px;align-items:start}
.pane-head{grid-area:head}
.pane-body{grid-area:body}
.dgrid .rail{grid-area:rail}
.kicker{font-size:13px;color:var(--ink3);display:flex;align-items:center;gap:9px;margin-bottom:10px;
  flex-wrap:wrap}
.kicker .k1{color:var(--ink2)}
.pill{font-size:12px;font-weight:600;letter-spacing:.02em;padding:2px 9px;border-radius:5px;
  border:1px solid var(--line2);color:var(--ink3)}
.pill:not(.g):not(.y):not(.r){border:0;padding:0;color:var(--ink2)}
.pill.g{color:var(--g);border-color:rgba(63,107,61,.32);background:var(--g-soft)}
.pill.y{color:var(--y);border-color:rgba(150,105,15,.32);background:var(--y-soft)}
.pill.r{color:var(--r);border-color:rgba(160,58,41,.3);background:var(--r-soft)}
h1{font-size:28px;font-weight:640;letter-spacing:-.025em;margin:0 0 6px;line-height:1.3;
  display:flex;align-items:center;gap:12px;flex-wrap:wrap}
h1 .sz{font-size:16px;font-weight:550;color:var(--ink3);letter-spacing:-.01em}
.pathrow{display:flex;align-items:center;gap:10px;margin-top:13px;padding:9px 10px 9px 13px;
  background:var(--surface2);border:1px solid var(--line);border-radius:8px}
.pathrow span{font-family:var(--mono);font-size:13px;color:var(--ink2);flex:1;min-width:0;
  word-break:break-all;user-select:text;-webkit-user-select:text;cursor:text}
.cp{appearance:none;font:inherit;font-size:12px;letter-spacing:.02em;
  color:var(--ink3);background:var(--surface);border:1px solid var(--line2);border-radius:6px;
  padding:3px 9px;cursor:pointer;transition:.15s;white-space:nowrap;flex:0 0 auto}
.cp:hover{color:var(--acc);border-color:rgba(53,85,138,.5);background:var(--acc-soft)}
.cp.copied{color:var(--g);border-color:rgba(63,107,61,.5);background:var(--g-soft)}
/* 区块 */
.blk{margin-top:26px;padding-top:18px;border-top:1px solid var(--line)}
.blk-h{font-size:12px;letter-spacing:.11em;color:var(--ink3);
  margin-bottom:11px;display:flex;align-items:center;gap:10px;font-weight:600}
.blk-h::after{content:"";flex:1;height:1px;background:var(--line)}
.blk p{margin:0 0 11px;font-size:15px;color:var(--ink2);line-height:1.78;text-wrap:pretty}
.blk p:last-child{margin-bottom:0}
.kv{display:flex;gap:8px;font-size:15px;color:var(--ink2);margin-bottom:9px;line-height:1.7;
  align-items:baseline;flex-wrap:wrap}
.kv .k{color:var(--ink3);font-size:14px;flex:0 0 auto}
.kv b{color:var(--ink);font-weight:600}
.warn,.info{position:relative;border-radius:9px;padding:12px 15px 12px 42px;font-size:14px;
  line-height:1.72;margin-top:12px}
.warn{background:var(--warn-bg);border:1px solid rgba(150,105,15,.22);color:#6f4d09}
.info{background:rgba(63,107,61,.07);border:1px solid rgba(63,107,61,.2);color:#33502f}
.warn::before,.info::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;
  border-radius:9px 0 0 9px}
.warn::before{background:var(--y)} .info::before{background:var(--g)}
.warn svg,.info svg{position:absolute;left:15px;top:14px;opacity:.9}
ul.todo{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:9px}
ul.todo li{position:relative;padding-left:22px;font-size:15px;color:var(--ink2);line-height:1.72}
ul.todo li::before{content:"";position:absolute;left:3px;top:10px;width:6px;height:6px;
  border-radius:50%;background:var(--ink4)}
/* 构成表 */
.tbl{border:1px solid var(--line);border-radius:10px;overflow:hidden;background:var(--surface2)}
.tbl .th2,.tbl .tr{display:grid;grid-template-columns:minmax(0,1fr) 96px;gap:14px;
  padding:9px 14px;align-items:center}
.tbl .th2{font-size:12px;letter-spacing:.07em;color:var(--ink3);
  background:var(--surface3);border-bottom:1px solid var(--line);font-weight:600}
.tbl .tr{border-bottom:1px solid var(--line);transition:background .13s}
.tbl .tr:last-child{border-bottom:none}
.tbl .tr:hover{background:var(--surface)}
.tbl .nm{font-family:var(--mono);font-size:13px;color:var(--ink2);word-break:break-all;
  display:flex;align-items:center;gap:8px;user-select:text;-webkit-user-select:text}
.tbl .nm.l2{padding-left:20px;color:var(--ink3)}
.tbl .nm i{width:6px;height:6px;border-radius:1px;background:var(--ink4);flex:0 0 6px}
.tbl .nm i.dir{background:var(--acc);opacity:.7}
.tbl .sz{text-align:right;font-size:13px;font-weight:560;white-space:nowrap}
/* 占用排行 */
.rank{display:flex;flex-direction:column}
.rank .rk{display:grid;grid-template-columns:24px minmax(0,1fr) 118px 78px;gap:12px;
  align-items:center;padding:9px 0;border-bottom:1px solid var(--line)}
.rank .rk:last-child{border-bottom:none}
.rank .i{font-family:var(--mono);font-size:12px;color:var(--ink4)}
.rank .nm{font-size:14.5px;font-weight:580;letter-spacing:-.006em;display:flex;align-items:baseline;
  gap:8px;flex-wrap:wrap}
.rank .ty{font-size:12px;color:var(--ink3);font-weight:400}
.rank .p{display:block;font-family:var(--mono);font-size:11.5px;color:var(--ink3);margin-top:2px;
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;user-select:text;-webkit-user-select:text;
  cursor:text;max-width:100%}
.rank .bar{height:4px;border-radius:2px;background:rgba(32,30,26,.07);overflow:hidden}
.rank .bar i{display:block;height:100%;border-radius:2px;background:var(--ink3);opacity:.8}
.rank .sz{text-align:right;font-size:13.5px;font-weight:600;white-space:nowrap}
/* 路径：共同前缀 + 差异段 */
.pfxcap{display:flex;align-items:center;gap:9px;font-family:var(--mono);font-size:12px;
  color:var(--ink2);margin-bottom:9px;word-break:break-all}
.pfxcap span{flex:1;min-width:0;user-select:text;-webkit-user-select:text;cursor:text}
.pfxcap em{font-style:normal;font-size:12px;color:var(--ink4);white-space:nowrap;flex:0 0 auto;
  letter-spacing:.06em}
.plist{border:1px solid var(--line);border-radius:8px;overflow:hidden;background:var(--surface2)}
.plist .pi{display:flex;align-items:center;gap:10px;font-family:var(--mono);font-size:13px;
  color:var(--ink);padding:7px 13px;border-bottom:1px solid var(--line)}
.plist .pi:last-child{border-bottom:none}
.plist .pi:hover{background:var(--surface)}
.plist .pi span{flex:1;min-width:0;word-break:break-all;user-select:text;-webkit-user-select:text;
  cursor:text}
.plist .pi .cp{opacity:.5;transition:opacity .15s}
.plist .pi:hover .cp,.plist .pi:focus-within .cp{opacity:1}
details.more{margin-top:8px}
details.more > summary{list-style:none;cursor:pointer;font-size:14px;color:var(--acc);
  padding:6px 2px;display:inline-flex;align-items:center;gap:7px}
details.more > summary::-webkit-details-marker{display:none}
details.more > summary:hover{text-decoration:underline}
details.more > summary::before{content:"";width:0;height:0;flex:0 0 auto;
  border-left:5px solid currentColor;border-top:4px solid transparent;
  border-bottom:4px solid transparent;transition:transform .16s}
details.more[open] > summary::before{transform:rotate(90deg);opacity:.55}
details.more[open] > summary{color:var(--ink3)}
.cmdbox{position:relative;margin-top:9px}
.cmdbox .cp{position:absolute;right:9px;top:9px;z-index:2;background:var(--surface)}
code.cmd{display:block;font-family:var(--mono);font-size:13px;color:var(--ink);
  background:var(--surface2);border:1px solid var(--line);border-radius:9px;
  padding:11px 68px 11px 13px;white-space:pre-wrap;word-break:normal;
  overflow-wrap:anywhere;line-height:1.65;max-height:132px;overflow:auto}
/* 右栏 */
.rail{position:sticky;top:0;padding-top:0}
.rail .lbl{font-size:12px;letter-spacing:.11em;color:var(--ink3);
  margin-bottom:11px;font-weight:600}
.acts{display:flex;flex-direction:column;gap:8px}
.b{appearance:none;font:inherit;font-size:15px;font-weight:580;cursor:pointer;border-radius:9px;
  border:1px solid var(--line2);background:var(--surface);color:var(--ink);transition:.15s;
  text-align:center;box-shadow:var(--shadow-sm);padding:0 14px;height:44px;
  display:flex;align-items:center;justify-content:center}
.b:hover{background:var(--surface2);border-color:var(--ink4)}
.b:active{transform:translateY(.5px);box-shadow:none}
.b:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.b.pri{background:var(--ink);border-color:var(--ink);color:#f8f5ee;
  box-shadow:0 1px 2px rgba(32,30,26,.28), inset 0 1px 0 rgba(255,255,255,.12)}
.b.pri:hover{background:#37332c;border-color:#37332c}
.b.sec{height:44px;background:transparent;box-shadow:none;font-size:14px}
.b.ter{height:44px;background:transparent;border:1px solid rgba(155,44,34,.55);
  box-shadow:none;color:var(--r);font-size:14px}
.b.ter:hover{background:var(--r-soft);border-color:var(--r)}
.b.off{height:44px;background:transparent;border-style:dashed;color:var(--ink4);cursor:help;
  box-shadow:none;font-size:14px}
.b.off:hover{background:transparent;border-color:var(--line2);color:var(--ink3)}
.dgrzone{margin-top:18px;padding-top:14px;border-top:1px solid var(--line)}
.dgrnote{font-size:12px;color:var(--ink3);margin-bottom:8px;letter-spacing:.02em}
.rail .meta{margin-top:22px;padding-top:16px;border-top:1px solid var(--line);
  display:flex;flex-direction:column;gap:9px}
.rail .meta div{display:flex;justify-content:space-between;gap:10px;font-size:13px;color:var(--ink3)}
.rail .meta div b{color:var(--ink2);font-weight:560;text-align:right}
.rail .tip{font-size:13px;color:var(--ink3);line-height:1.72;margin-top:12px}
/* ---------- 总览 ---------- */
.ov{display:grid;grid-template-columns:minmax(0,1fr) 272px;
  grid-template-areas:"head rail" "body rail";gap:0 48px;align-items:start}
.ov-head{grid-area:head}
.ov-rail{grid-area:rail}
.ov-body{grid-area:body;padding-top:34px}
.hero .lbl{font-size:12px;letter-spacing:.11em;color:var(--ink3);font-weight:600;
  margin-bottom:6px}
.big{display:flex;align-items:baseline;gap:10px;letter-spacing:-.045em}
.big .n{font-size:68px;font-weight:660;line-height:.92}
.big .u{font-size:16px;font-weight:560;color:var(--ink3);letter-spacing:0}
.bigsub{font-size:15px;color:var(--ink2);margin-top:10px;text-wrap:pretty}
.bigsub b{color:var(--g);font-weight:640}
.note-inline{color:var(--ink3);border-bottom:1px dotted var(--line2);padding-bottom:1px}
.usageline{margin-top:20px;padding-top:18px;border-top:1px solid var(--line);
  font-size:14px;color:var(--ink3)}
.usageline b{color:var(--ink);font-weight:600;font-size:15px;letter-spacing:-.01em}
.fig{display:flex;flex-direction:column;align-items:center;width:100%}
.donut{position:relative;width:200px;height:200px}
.donut .hole{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;
  justify-content:center;gap:2px}
.donut .hole .p{font-size:34px;font-weight:660;letter-spacing:-.035em;line-height:1}
.donut .hole .l{font-size:12px;letter-spacing:.1em;color:var(--ink3);font-weight:560}
.dl{width:100%;max-width:352px;margin-top:18px;display:flex;flex-direction:column}
.dl div{display:grid;grid-template-columns:13px minmax(0,1fr) auto;gap:10px;align-items:center;
  font-size:13px;color:var(--ink2);padding:6px 0}
.dl div > span{white-space:nowrap}
.dl i{width:12px;height:12px;border-radius:2px;display:block;box-shadow:inset 0 0 0 1px rgba(32,30,26,.12)}
.dl .v{font-size:13px;font-weight:600;color:var(--ink);text-align:right;white-space:nowrap;
  font-variant-numeric:tabular-nums}
.dl div.free{color:var(--ink2)}
.dl div.free i{background:var(--track);box-shadow:inset 0 0 0 1px rgba(32,30,26,.18)}
.dl-note{font-size:12px;line-height:1.65;color:var(--ink3);margin:12px 0 0;max-width:34em}
.ov-rail .rail .lbl{margin-top:30px;padding-top:16px;border-top:1px solid var(--line)}
.ov-rail .rail .meta{margin-top:10px;padding-top:0;border-top:none}
/* 建议列表 */
ol.pri{margin:0;padding:0;list-style:none;counter-reset:p;display:flex;flex-direction:column}
ol.pri li{counter-increment:p;display:grid;grid-template-columns:22px minmax(0,1fr);gap:14px;
  padding:11px 0;border-bottom:1px solid var(--line);font-size:15px;color:var(--ink2);
  line-height:1.72}
ol.pri li:last-child{border-bottom:none}
ol.pri li::before{content:counter(p);font-size:13px;color:var(--ink3);font-family:var(--mono);
  padding-top:3px;font-weight:600;text-align:right}
ol.pri li > span{text-wrap:pretty}
ol.pri li b{color:var(--ink);font-weight:600}
@media (min-width:1001px){
  ol.pri li{display:block;position:relative;padding-left:0}
  ol.pri li::before{position:absolute;right:calc(100% + 16px);top:11px;padding-top:0}
  ol.pri li > span{display:block}
}
.lt{display:flex;flex-direction:column}
.lt div{padding:10px 0;border-bottom:1px solid var(--line);font-size:15px;color:var(--ink2);
  line-height:1.72;display:flex;gap:13px;text-wrap:pretty}
.lt div:last-child{border-bottom:none}
.lt div i{font-family:var(--mono);font-size:12px;color:var(--ink4);font-style:normal;
  flex:0 0 auto;padding-top:3px}
/* 空态 */
.empty{display:none;padding:64px 24px;text-align:center}
.empty.on{display:block}
.empty .ic{width:40px;height:40px;margin:0 auto 14px;border-radius:11px;background:var(--surface3);
  display:flex;align-items:center;justify-content:center;color:var(--ink3);font-size:17px}
.empty p{margin:0;font-size:15px;color:var(--ink2)}
.empty .hint{font-size:14px;color:var(--ink3);margin-top:6px}
/* 滚动条 */
::-webkit-scrollbar{width:11px;height:11px}
::-webkit-scrollbar-thumb{background:rgba(32,30,26,.17);border-radius:8px;
  border:3px solid transparent;background-clip:padding-box}
::-webkit-scrollbar-thumb:hover{background:rgba(32,30,26,.28);background-clip:padding-box}
::-webkit-scrollbar-track{background:transparent}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
#toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,14px);opacity:0;
  background:#2a2723;color:#f7f4ed;border-radius:10px;padding:11px 18px;font-size:14px;
  font-weight:520;box-shadow:0 20px 50px -18px rgba(32,30,26,.6);pointer-events:none;z-index:99;
  max-width:min(560px,88vw);line-height:1.6;transition:.2s}
#toast.show{opacity:1;transform:translate(-50%,0)}
#toast.bad{background:var(--r);color:#fff}
/* ---------- 响应式 ---------- */
@media (min-width:1600px){
  .shell{grid-template-columns:392px minmax(0,1fr)}
}
@media (max-width:1180px){
  .pane{padding:24px 30px 70px}
  .dgrid,.ov{grid-template-columns:minmax(0,1fr) 250px;gap:0 34px}
}
@media (max-width:1000px){
  .shell{grid-template-columns:300px minmax(0,1fr)}
  .pane{padding:24px 24px 64px}
  .dgrid{grid-template-columns:minmax(0,1fr);grid-template-areas:"head" "rail" "body"}
  .ov{grid-template-columns:minmax(0,1fr);grid-template-areas:"head" "rail" "body";gap:0}
  .ov-rail{margin-top:30px}
  .ov-body{padding-top:30px}
  .ov-rail .rail .meta{flex-direction:row;flex-wrap:wrap;gap:4px 20px;margin-top:6px}
  .ov-rail .rail .meta div{flex:0 0 auto;gap:6px}
  .ov-rail .rail .tip{display:none}
  .fig{flex-direction:row;align-items:center;gap:38px}
  .dl{margin-top:0;max-width:340px;flex:1}
  .rail{position:static;order:0;margin:22px 0 6px;padding:0}
  .acts{flex-direction:row;flex-wrap:wrap}
  .acts .b{flex:1 1 150px}
  .dgrzone{flex:1 0 100%;margin-top:10px;padding-top:0;border-top:none}
  .tab{padding:7px 4px;font-size:12px}
  .rows{-webkit-mask-image:linear-gradient(180deg,#000 calc(100% - 32px),transparent);
    mask-image:linear-gradient(180deg,#000 calc(100% - 32px),transparent)}
  .rank .rk{grid-template-columns:20px minmax(0,1fr) 78px}
  .rank .bar{display:none}
}
@media (max-width:760px){
  html,body{overflow:auto;overflow-x:hidden;height:auto}
  body{display:block}
  .shell{grid-template-columns:minmax(0,1fr);height:auto}
  .appbar-in{padding:11px 16px;height:auto;flex-wrap:wrap;gap:10px;row-gap:8px}
  .appbar .vr,.diskchip,.stamp{display:none}
  .appbar .badge:not(.live){display:none}
  .logo small{display:none}
  .notes .in{padding:0 16px}
  .list{border-right:none;border-bottom:1px solid var(--line)}
  .expand{display:block}
  .rows{max-height:330px;overflow-y:auto;
    -webkit-mask-image:linear-gradient(180deg,#000 calc(100% - 40px),transparent);
    mask-image:linear-gradient(180deg,#000 calc(100% - 40px),transparent)}
  .detail{overflow:visible}
  .tabs{display:flex}
  .tab{padding:8px 6px}
  .big .n{font-size:56px}
  .usageline{margin-top:18px;padding-top:14px}
  h1{font-size:22px}
  .pane{padding:20px 18px 56px}
  .kv{display:block}
  .kv .k{display:block;margin-bottom:2px}
  .donut{width:176px;height:176px}
  .fig{width:100%;flex-direction:column;align-items:center}
  .dl{max-width:none;margin-top:16px}
}
@media (hover:none){.plist .pi .cp{opacity:.75}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

JS = r"""
const TOKEN = "__TOKEN__";
const HELPER = "__HELPER__";          // "" = 同源（服务模式）；否则为 http://127.0.0.1:<port>
function api(ep){ return (HELPER || '') + ep; }
function toast(msg, bad){
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.className = 'show' + (bad ? ' bad' : '');
  clearTimeout(window.__tt);
  window.__tt = setTimeout(function(){ t.className = ''; }, bad ? 5200 : 3600);
}
function copyText(txt, btn){
  function done(){
    if(!btn){ toast('已复制'); return; }
    const o = btn.textContent;
    btn.textContent = '已复制'; btn.classList.add('copied');
    clearTimeout(btn.__t);
    btn.__t = setTimeout(function(){ btn.textContent = o; btn.classList.remove('copied'); }, 1300);
  }
  function fallback(){
    const ta = document.createElement('textarea');
    ta.value = txt; ta.style.position = 'fixed'; ta.style.left = '-9999px';
    document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); done(); }
    catch(e){ toast('复制失败，请手动选中文本复制', true); }
    document.body.removeChild(ta);
  }
  if(navigator.clipboard && window.isSecureContext){
    navigator.clipboard.writeText(txt).then(done).catch(fallback);
  } else { fallback(); }
}
async function post(ep, body){
  let r;
  try{
    r = await fetch(api(ep), {method:'POST',
      headers:{'Content-Type':'application/json','X-Token':TOKEN},
      body: JSON.stringify(body)});
  }catch(e){
    throw new Error('本地服务未运行（' + (HELPER||'同源服务') + '）——双击目录里的「启动报告.cmd」拉起服务后重试');
  }
  let j = {};
  try { j = await r.json(); } catch(e){}
  if(!r.ok || j.ok === false) throw new Error(j.error || ('HTTP '+r.status));
  return j;
}
/* 页面内的筛选与主从切换 */
(function(){
  var panes = [].slice.call(document.querySelectorAll('.pane'));
  var rows = [].slice.call(document.querySelectorAll('.row[data-go]'));
  var detail = document.getElementById('detail');
  var tabs = [].slice.call(document.querySelectorAll('.tab[data-tier]'));
  var q = document.getElementById('q');
  var cur = 'all';

  window.showPane = function(id, push){
    var found = false;
    panes.forEach(function(p){
      var on = p.id === 'p-' + id;
      p.classList.toggle('on', on);
      if(on) found = true;
    });
    if(!found) return;
    rows.forEach(function(r){ r.classList.toggle('on', r.getAttribute('data-go') === id); });
    if(detail) detail.scrollTop = 0;
    if(push && history.replaceState){ try{ history.replaceState(null, '', '#' + id); }catch(e){} }
    var active = rows.filter(function(r){ return r.getAttribute('data-go') === id; })[0];
    if(active && active.scrollIntoView){ active.scrollIntoView({block:'nearest'}); }
    /* 窄屏是上下堆叠：选中后把详情滚到视口，避免用户还要手动往下翻 */
    if(push && window.innerWidth <= 760){
      var pane = document.getElementById('p-' + id);
      if(pane && pane.scrollIntoView){ pane.scrollIntoView({behavior:'smooth', block:'start'}); }
    }
  };

  rows.forEach(function(r){
    r.addEventListener('click', function(){ window.showPane(r.getAttribute('data-go'), true); });
  });

  function apply(){
    if(!q) return;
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
    var cnt = document.getElementById('cnt');
    if(cnt) cnt.textContent = n;
    var empty = document.getElementById('empty');
    if(empty) empty.classList.toggle('on', n === 0);
  }
  tabs.forEach(function(t){
    t.addEventListener('click', function(){
      cur = t.getAttribute('data-tier');
      tabs.forEach(function(x){ x.setAttribute('aria-selected', x === t ? 'true' : 'false'); });
      apply();
      var first = rows.filter(function(r){
        return r.getAttribute('data-tier') === cur && r.style.display !== 'none'; })[0];
      if(cur !== 'all' && first) window.showPane(first.getAttribute('data-go'), true);
    });
  });
  if(q) q.addEventListener('input', apply);

  document.addEventListener('keydown', function(ev){
    if(ev.target.tagName === 'INPUT') return;
    if(ev.key !== 'j' && ev.key !== 'k' && ev.key !== 'ArrowDown' && ev.key !== 'ArrowUp') return;
    var vis = rows.filter(function(r){ return r.style.display !== 'none'; });
    var i = vis.findIndex(function(r){ return r.classList.contains('on'); });
    var next = (ev.key === 'j' || ev.key === 'ArrowDown') ? i + 1 : i - 1;
    if(next < 0) next = 0;
    if(next >= vis.length) next = vis.length - 1;
    if(vis[next]){ ev.preventDefault(); window.showPane(vis[next].getAttribute('data-go'), true); }
  });

  var ex = document.getElementById('expand');
  if(ex){
    ex.addEventListener('click', function(){
      document.querySelector('.list').classList.add('full');
      ex.style.display = 'none';
    });
  }

  var h = (location.hash || '').replace('#', '');
  if(h){ window.showPane(h, false); }
})();

async function act(kind, paths, label, btn){
  if(!Array.isArray(paths)) paths = [paths];
  if(!paths.length){ toast('这项没有已验证的安全路径，请按步骤手动处理', true); return; }
  let tip = '';
  if(kind==='trash') tip = '移入回收站（可还原）：\n\n' + paths.join('\n') + '\n\n继续？';
  if(kind==='rm') tip = '⚠️ 直接删除、不可恢复：\n\n' + paths.join('\n') + '\n\n确定继续？';
  if(!confirm(tip)) return;
  if(btn) btn.disabled = true;
  try{
    const j = await post('/api/'+kind, {paths});
    toast((label||'') + ' 完成：' + (j.count||paths.length) + ' 项' + (j.freed? '，释放 '+j.freed : ''));
  }catch(e){ toast('失败：'+e.message, true); }
  finally { if(btn) btn.disabled = false; }
}
async function openPath(p, btn){
  if(btn) btn.disabled = true;
  try{ await post('/api/open', {paths:[p]}); toast('已在资源管理器中打开'); }
  catch(e){ toast('打开失败：'+e.message, true); }
  finally { if(btn) btn.disabled = false; }
}
/* 统一委托：复制 / 三个操作按钮 */
document.addEventListener('click', function(ev){
  const pick = (sel) => ev.target.closest ? ev.target.closest(sel) : null;
  const cp = pick('[data-copy]');
  if(cp){ ev.preventDefault(); copyText(cp.getAttribute('data-copy'), cp); return; }
  const b = pick('button.b');
  if(!b) return;
  ev.preventDefault();
  if(b.dataset.why){ toast(b.dataset.why, true); return; }
  if(b.dataset.act){
    let ps = [];
    try { ps = JSON.parse(b.dataset.paths || '[]'); } catch(e){}
    act(b.dataset.act, ps, b.dataset.label, b);
  } else if(b.dataset.open){
    let ps = [];
    try { ps = JSON.parse(b.dataset.open || '[]'); } catch(e){}
    openPath(ps[0], b);
  }
}, true);
"""


def render_js(token, helper):
    """把 token / helper 注入脚本（JSON 编码，避免引号与转义问题）。"""
    import json
    inner = lambda v: json.dumps(v or "")[1:-1]
    return JS.replace("__TOKEN__", inner(token)).replace("__HELPER__", inner(helper))
