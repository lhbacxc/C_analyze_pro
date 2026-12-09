# -*- coding: utf-8 -*-
"""方案 E · Studio —— C 的分栏工作台 + D 的环形图，暖纸底色、蓝墨强调、放大字号。

第三轮（第二轮评审后）：
- P0 手机列表末行裁切 → 列表高度取整行倍数 + 更宽渐隐
- P0「先关闭 …」被拉成两段 → kv 改内联，读成一句话
- P1 1920 孤字行 → text-wrap:pretty + 去掉各处不一致的行长上限，统一由栏宽定
- P1 行缺档位标识 / 选中色随档位变 → 行首常驻档位色条，选中改为中性白卡
- P1 满环写 71% → 环形图加入「可用」空槽，环 = 整盘构成
- P1 834 首屏没有环图 → 总览改 grid areas，窄屏把环图提到正文之前
- P1 手机筛选三种形态 → 统一胶囊底 + 计数紧跟
- P1 危险动作没形状 → 40px ghost 描边按钮
- P1「不会丢失」用了警示色 → 按文案语义区分 info / warn
- P2 顶栏 212 与正文 211.8 不一致 → 统一一位小数
- P2 体积重复三次 → 详情右栏去掉体积行
"""
import math
import os as _os

from prep import e, SHARED_JS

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
  overflow:hidden}
::selection{background:rgba(53,85,138,.18)}
/* ---------- 顶栏 ---------- */
.appbar{background:var(--surface);border-bottom:1px solid var(--line);position:relative;z-index:5}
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
.stamp{display:flex;align-items:center;gap:7px;font-size:12px;color:var(--ink3);white-space:nowrap}
/* ---------- 主壳 ---------- */
.shell{display:grid;grid-template-columns:330px minmax(0,1fr);height:calc(100vh - 62px);
  max-width:1440px;margin:0 auto;width:100%}
/* ---------- 左栏 ---------- */
.list{display:flex;flex-direction:column;border-right:1px solid var(--line);
  background:var(--surface2);min-height:0;position:relative}
.lhead{padding:20px 16px 14px;border-bottom:1px solid var(--line);flex:0 0 auto}
.lhead .t{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:12px}
.lhead h2{font-size:13px;font-weight:640;letter-spacing:.05em;color:var(--ink2);margin:0}
.lhead .cnt{font-size:13px;color:var(--ink3)}
.lhead .cnt b{color:var(--ink);font-weight:620}
.mobsum{display:none;margin:2px 0 14px;padding:14px 16px;background:var(--surface);
  border:1px solid var(--line);border-radius:10px}
.mobsum .r1{display:flex;align-items:baseline;justify-content:space-between;gap:12px}
.mobsum .n{font-size:28px;font-weight:660;letter-spacing:-.03em;line-height:1.1}
.mobsum .n small{font-size:13px;font-weight:560;color:var(--ink3);margin-left:4px;letter-spacing:0}
.mobsum .p{font-size:13px;color:var(--ink3);white-space:nowrap}
.mobsum .p b{color:var(--ink);font-weight:620}
.mobsum .r2{font-size:13px;color:var(--ink2);margin-top:4px}
.mobsum .r2 b{color:var(--g);font-weight:620}
.tabs{display:flex;gap:4px;background:var(--surface3);border-radius:9px;padding:3px;margin-bottom:11px}
.tab{flex:1 1 auto;appearance:none;font:inherit;font-size:12.5px;font-weight:560;color:var(--ink2);
  background:transparent;border:0;border-radius:7px;padding:7px 3px;cursor:pointer;
  transition:.15s;display:flex;align-items:center;justify-content:center;gap:6px;
  white-space:nowrap;min-width:0}
.tab:hover{background:rgba(255,255,255,.6);color:var(--ink)}
.tab[aria-selected="true"]{background:var(--surface);color:var(--ink);
  box-shadow:0 1px 2px rgba(32,30,26,.14), 0 0 0 1px rgba(32,30,26,.07)}
.tab .n{font-size:12px;color:var(--ink3);font-weight:500;margin-left:auto;min-width:16px;
  text-align:right;font-variant-numeric:tabular-nums}
.tab[data-tier="all"] .n{display:none}
.tab[aria-selected="true"] .n{color:var(--acc)}
.srch{position:relative}
.srch input{width:100%;font:inherit;font-size:14px;color:var(--ink);background:var(--surface);
  border:1px solid var(--line2);border-radius:8px;padding:8px 11px 8px 32px;transition:.15s}
.srch input::placeholder{color:var(--ink4)}
.srch input:focus{outline:none;border-color:rgba(53,85,138,.55);box-shadow:0 0 0 3px var(--acc-soft)}
.srch svg{position:absolute;left:10px;top:50%;transform:translateY(-50%);color:var(--ink3)}
.rows{overflow-y:auto;flex:1;min-height:0;padding:8px 9px 20px;scrollbar-width:thin}
.glabel{font-size:12px;letter-spacing:.06em;color:var(--ink3);
  padding:16px 10px 7px;display:flex;align-items:center;gap:8px;font-weight:580}
.glabel i{width:7px;height:7px;border-radius:50%;flex:0 0 7px}
.glabel .s{margin-left:auto;letter-spacing:0;font-size:12px}
.row{width:100%;appearance:none;font:inherit;text-align:left;background:transparent;border:0;
  border-radius:9px;padding:9px 11px 9px 16px;cursor:pointer;color:var(--ink2);display:block;
  position:relative;transition:background .13s,box-shadow .13s}
.row::after{content:"";position:absolute;left:0;top:10px;bottom:10px;width:4px;
  border-radius:0 4px 4px 0;background:var(--ink4);opacity:1;transition:width .13s}
.row.s-ov::after{display:none}
.row.g::after{background:var(--g)} .row.y::after{background:var(--y)}
.row.r::after{background:var(--r)}
.row:hover{background:rgba(255,255,255,.78);color:var(--ink)}
.row:hover::after{opacity:1}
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
/* ---------- 详情 ---------- */
.detail{overflow-y:auto;min-height:0;background:var(--surface)}
.pane{display:none;padding:26px 44px 80px}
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
  word-break:break-all;user-select:text;cursor:text}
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
  display:flex;align-items:center;gap:8px;user-select:text}
.tbl .nm.l2{padding-left:20px;color:var(--ink3)}
.tbl .nm i{width:6px;height:6px;border-radius:1px;background:var(--ink4);flex:0 0 6px}
.tbl .nm i.dir{background:var(--acc);opacity:.7}
.tbl .sz{text-align:right;font-size:13px;font-weight:560;white-space:nowrap}
/* 路径：共同前缀 + 差异段 */
.pfxcap{display:flex;align-items:center;gap:9px;font-family:var(--mono);font-size:12px;
  color:var(--ink2);margin-bottom:9px;word-break:break-all}
.pfxcap span{flex:1;min-width:0;user-select:text;cursor:text}
.pfxcap em{font-style:normal;font-size:12px;color:var(--ink4);white-space:nowrap;flex:0 0 auto;
  letter-spacing:.06em}
.plist{border:1px solid var(--line);border-radius:8px;overflow:hidden;background:var(--surface2)}
.plist .pi{display:flex;align-items:center;gap:10px;font-family:var(--mono);font-size:13px;
  color:var(--ink);padding:7px 13px;border-bottom:1px solid var(--line)}
.plist .pi:last-child{border-bottom:none}
.plist .pi:hover{background:var(--surface)}
.plist .pi span{flex:1;min-width:0;word-break:break-all;user-select:text;cursor:text}
.plist .pi .cp{opacity:.5;transition:opacity .15s}
.plist .pi:hover .cp,.plist .pi:focus-within .cp{opacity:1}
@media (hover:none){.plist .pi .cp{opacity:.75}}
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
.acts .b{height:44px}
.b{appearance:none;font:inherit;font-size:15px;font-weight:580;cursor:pointer;border-radius:9px;
  border:1px solid var(--line2);background:var(--surface);color:var(--ink);transition:.15s;
  text-align:center;box-shadow:var(--shadow-sm);padding:0 14px;height:44px;
  display:flex;align-items:center;justify-content:center}
.b:hover{background:var(--surface2);border-color:var(--ink4)}
.b:active{transform:translateY(.5px);box-shadow:none}
.b.pri{background:var(--ink);border-color:var(--ink);color:#f8f5ee;
  box-shadow:0 1px 2px rgba(32,30,26,.28), inset 0 1px 0 rgba(255,255,255,.12)}
.b.pri:hover{background:#37332c;border-color:#37332c}
.b.sec{height:44px;background:transparent;box-shadow:none;font-size:14px}
.b.ter{height:44px;background:transparent;border:1px solid rgba(155,44,34,.55);
  box-shadow:none;color:var(--r);font-size:14px}
.dgrzone{margin-top:18px;padding-top:14px;border-top:1px solid var(--line)}
.dgrnote{font-size:12px;color:var(--ink3);margin-bottom:8px;letter-spacing:.02em}
.b.ter:hover{background:var(--r-soft);border-color:var(--r)}
.b.off{height:44px;background:transparent;border-style:dashed;color:var(--ink4);cursor:help;
  box-shadow:none;font-size:14px}
.b.off:hover{background:transparent;border-color:var(--line2);color:var(--ink3)}
.rail .meta{margin-top:22px;padding-top:16px;border-top:1px solid var(--line);
  display:flex;flex-direction:column;gap:9px}
.rail .meta div{display:flex;justify-content:space-between;gap:10px;font-size:13px;color:var(--ink3)}
.rail .meta div b{color:var(--ink2);font-weight:560;text-align:right}
.rail .tip{font-size:13px;color:var(--ink3);line-height:1.72;margin-top:18px;
  padding-top:14px;border-top:1px solid var(--line)}
/* ---------- 总览 ---------- */
.ov{display:grid;grid-template-columns:minmax(0,1fr) 272px;
  grid-template-areas:"head rail" "body rail";gap:0 48px;align-items:start}
.ov-head{grid-area:head}
.ov-rail{grid-area:rail}
.ov-body{grid-area:body;padding-top:34px}
.ov-rail .rail .lbl{margin-top:30px;padding-top:16px;border-top:1px solid var(--line)}
.ov-rail .rail .meta{margin-top:10px;padding-top:0;border-top:none}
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
/* 环形图 */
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
.dl .v{font-variant-numeric:tabular-nums}
.dl i{width:12px;height:12px;border-radius:2px;display:block;box-shadow:inset 0 0 0 1px rgba(32,30,26,.12)}
.dl .v{font-size:13px;font-weight:600;color:var(--ink);text-align:right;white-space:nowrap}
.dl div.free{color:var(--ink2)}
.dl div.free i{background:var(--track);box-shadow:inset 0 0 0 1px rgba(32,30,26,.18)}
.dl div.free .v{color:var(--ink);font-weight:600}
.dl-note{font-size:12px;line-height:1.65;color:var(--ink3);margin:12px 0 0;max-width:34em}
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
.expand{display:none;appearance:none;font:inherit;font-size:14px;font-weight:560;
  color:var(--ink);background:var(--surface);border:1px solid var(--line2);border-radius:8px;
  height:44px;margin:0 9px 10px;cursor:pointer}
.expand:hover{background:var(--surface2)}
.list.full .rows{max-height:none;-webkit-mask-image:none;mask-image:none}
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
  .ov-rail .rail .lbl{margin-top:22px;padding-top:14px}
  .ov-rail .rail .meta{flex-direction:row;flex-wrap:wrap;gap:4px 20px;margin-top:6px}
  .ov-rail .rail .meta div{flex:0 0 auto;gap:6px}
  .ov-rail .rail .tip{display:none}
  .ov-body{padding-top:30px}
  .fig{flex-direction:row;align-items:center;gap:38px}
  .dl{margin-top:0;max-width:340px;flex:1}
  .rail{position:static;order:0;margin:22px 0 6px;padding:0}
  .acts{flex-direction:row;flex-wrap:wrap}
  .acts .b{flex:1 1 150px}
  .dgrzone{flex:1 0 100%;margin-top:10px;padding-top:0;border-top:none}
  .tab{padding:7px 4px;font-size:12px}
  .rows{-webkit-mask-image:linear-gradient(180deg,#000 calc(100% - 32px),transparent);
    mask-image:linear-gradient(180deg,#000 calc(100% - 32px),transparent)}
}
@media (max-width:760px){
  html,body{overflow:auto;overflow-x:hidden}
  .shell{grid-template-columns:minmax(0,1fr);height:auto}
  .list{border-right:none;border-bottom:1px solid var(--line)}
  .expand{display:block}
  .mobsum{display:block}
  .rows{max-height:330px;overflow-y:auto;
    -webkit-mask-image:linear-gradient(180deg,#000 calc(100% - 40px),transparent);
    mask-image:linear-gradient(180deg,#000 calc(100% - 40px),transparent)}
  .detail{overflow:visible}
  .appbar{height:auto;padding:11px 16px;flex-wrap:wrap;gap:10px;row-gap:8px}
  .appbar .vr,.diskchip,.stamp{display:none}
  .appbar .badge:not(.live){display:none}
  .logo small{display:none}
  .tabs{display:flex}
  .tab{padding:8px 6px}
  .big .n{font-size:56px}
  .strip{margin-top:22px;padding-top:16px}
  .strip > div{padding:0 14px}
  h1{font-size:22px}
  .pane{padding:20px 18px 56px}
  .kv{display:block}
  .kv .k{display:block;margin-bottom:2px}
  .donut{width:176px;height:176px}
  .fig{width:100%;flex-direction:column;align-items:center}
  .dl{max-width:none;margin-top:16px}
  .dl{width:100%}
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
    if(push && history.replaceState){ try{ history.replaceState(null, '', '#' + id); }catch(e){} }
    var active = rows.filter(function(r){ return r.getAttribute('data-go') === id; })[0];
    if(active && active.scrollIntoView){ active.scrollIntoView({block:'nearest'}); }
    /* 窄屏是上下堆叠：选中后把详情滚到视口，避免用户还要手动往下翻 */
    if(push && window.innerWidth <= 760){
      var pane = document.getElementById('p-' + id);
      if(pane && pane.scrollIntoView){ pane.scrollIntoView({behavior:'smooth', block:'start'}); }
    }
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

  var ex = document.getElementById('expand');
  if(ex){
    ex.addEventListener('click', function(){
      document.querySelector('.list').classList.add('full');
      ex.style.display = 'none';
    });
  }

  var h = (location.hash || '').replace('#', '');
  if(h){ show(h, false); }
})();
"""

ICON_INFO = ('<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
             '<circle cx="8" cy="8" r="6.6" stroke="currentColor" stroke-width="1.4"/>'
             '<path d="M8 7.2v4" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/>'
             '<circle cx="8" cy="5" r=".9" fill="currentColor"/></svg>')
ICON_CHECK = ('<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
              '<circle cx="8" cy="8" r="6.6" stroke="currentColor" stroke-width="1.4"/>'
              '<path d="M5.2 8.2l2 2 3.6-3.9" stroke="currentColor" stroke-width="1.5" '
              'stroke-linecap="round" stroke-linejoin="round"/></svg>')
ICON_WARN = ('<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
             '<path d="M8 2.4l5.6 10.2H2.4L8 2.4z" stroke="currentColor" stroke-width="1.4" '
             'stroke-linejoin="round"/><path d="M8 6.4v3.2" stroke="currentColor" '
             'stroke-width="1.4" stroke-linecap="round"/><circle cx="8" cy="11.2" r=".85" '
             'fill="currentColor"/></svg>')

BAD_WORDS = ("不可恢复", "会丢失", "无法恢复", "风险", "注意", "务必", "不建议", "误删",
             "失效", "会掉", "将丢失")


SAFE_WORDS = ("不会丢失", "不影响", "不会删除", "无需", "不会影响", "不用关闭")


def _note(text):
    """按文案语义选 info / warn：先认「不会…」这类安抚句，再认风险词。"""
    if any(w in text for w in SAFE_WORDS):
        return '<div class="info">%s%s</div>' % (ICON_CHECK, e(text))
    if any(w in text for w in BAD_WORDS):
        return '<div class="warn">%s%s</div>' % (ICON_WARN, e(text))
    return '<div class="info">%s%s</div>' % (ICON_CHECK, e(text))


def _donut(segs, size=200, stroke=24):
    """segs 的分数之和 = 整盘容量，剩余部分用空槽表示。"""
    r = (size - stroke) / 2.0
    c = 2 * math.pi * r
    cx = cy = size / 2.0
    gap = 5.0
    parts = ['<svg viewBox="0 0 %d %d" width="%d" height="%d" aria-hidden="true">'
             % (size, size, size, size)]
    parts.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" '
                 'stroke="rgba(32,30,26,.04)" stroke-width="%d"/>' % (cx, cy, r, stroke))
    for rr in (r + stroke / 2.0 - 0.5, r - stroke / 2.0 + 0.5):
        parts.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" '
                     'stroke="rgba(32,30,26,.22)" stroke-width="1"/>' % (cx, cy, rr))
    off = 0.0
    for color, frac in segs:
        ln = max(0.0, frac * c - gap)
        if frac > 0:
            ln = max(ln, 7.0)
        if ln <= 0.4:
            off += frac * c
            continue
        parts.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" '
                     'stroke-width="%d" stroke-dasharray="%.2f %.2f" '
                     'stroke-dashoffset="%.2f" transform="rotate(-90 %.2f %.2f)"/>'
                     % (cx, cy, r, color, stroke, ln, c - ln, -off, cx, cy))
        off += frac * c
    parts.append('</svg>')
    return "".join(parts)


def _paths_block(paths):
    paths = [p for p in paths if p]
    if not paths:
        return ""
    prefix = ""
    if len(paths) > 1:
        pre = _os.path.commonprefix(paths)
        cut = pre.rfind("\\")
        if cut >= 17:
            prefix = pre[:cut + 1]
    tails = [p[len(prefix):] if prefix else p for p in paths]
    head = ""
    if prefix:
        head = ('<div class="pfxcap"><em>共同前缀</em><span>%s</span>'
                '<button class="cp" data-copy="%s">复制</button></div>'
                % (e(prefix), e(prefix)))

    def row(t, full):
        return ('<div class="pi"><span title="%s">%s</span>'
                '<button class="cp" data-copy="%s">复制</button></div>'
                % (e(full), e(t), e(full)))
    shown = tails[:4]
    rest = tails[4:]
    body = "".join(row(t, paths[i]) for i, t in enumerate(shown))
    more = ""
    if rest:
        more = ('<details class="more"><summary>展开其余 %d 个位置</summary>'
                '<div class="plist" style="margin-top:8px;border-radius:8px">%s</div></details>'
                % (len(rest), "".join(row(t, paths[4 + i]) for i, t in enumerate(rest))))
    label = "涉及 %d 个位置" % len(paths)
    return ('<div class="blk"><div class="blk-h">%s</div>%s'
            '<div class="plist">%s</div>%s</div>'
            % (label, head, body, more))


def _item_pane(it, tier, idx):
    left = []
    if it["desc"]:
        left.append('<div class="blk"><div class="blk-h">说明</div><p>%s</p>%s%s</div>'
                    % (e(it["desc"]),
                       ('<div class="kv"><span class="k">先关闭</span><span><b>%s</b></span></div>'
                        % e(it["close"])) if it["close"] else "",
                       _note(it["risk"]) if it["risk"] else ""))
    elif it["risk"]:
        left.append('<div class="blk"><div class="blk-h">风险</div>%s</div>' % _note(it["risk"]))
    if it["note"]:
        left.append('<div class="blk"><div class="blk-h">提示</div>'
                    '<div class="info">%s%s</div></div>' % (ICON_INFO, e(it["note"])))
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
    left.append(_paths_block(it["paths"]))
    for c in it["cmds"]:
        if c.get("label"):
            left.append('<div class="blk"><div class="blk-h">%s</div>'
                        '<div class="cmdbox"><button class="cp" data-copy="%s">复制</button>'
                        '<code class="cmd">%s</code></div></div>'
                        % (e(_norm(c["label"])), e(c["cmd"]), e(c["cmd"])))
        else:
            left.append('<div class="blk"><div class="cmdbox">'
                        '<button class="cp" data-copy="%s">复制</button>'
                        '<code class="cmd">%s</code></div></div>'
                        % (e(c["cmd"]), e(c["cmd"])))

    acts = []
    if it["trash"]:
        acts.append('<button class="b pri" data-demo="移到回收站">移到回收站</button>')
    else:
        why = it["trash_note"] or "该目录混有用户数据或运行必需文件，没有已核实的安全删除路径。"
        acts.append('<button class="b off" data-why="%s">移到回收站</button>' % e(why))
    if it["openable"]:
        acts.append('<button class="b sec" data-demo="在资源管理器中定位">%s</button>'
                    % e(it["open_label"]))
    else:
        acts.append('<button class="b off" data-why="该路径无法在此报告中直接定位。">'
                    '在资源管理器打开</button>')
    if it["trash"] and tier == "green":
        acts.append('<div class="dgrzone"><div class="dgrnote">不可恢复 · 删除后无法还原</div>'
                    '<button class="b ter" data-demo="永久删除">直接删除，立即释放</button></div>')
    else:
        why = ("黄灯/红灯项含用户数据，只允许移入回收站（可还原）。" if it["trash"]
               else (it["trash_note"] or "没有已核实的安全删除路径。"))
        acts.append('<div class="dgrzone"><button class="b off" data-why="%s">直接删除</button></div>'
                    % e(why))

    tip = ('「移到回收站」可还原，需清空回收站才真正释放。'
           if tier == "green" else '「打开」只定位查看，不会删除任何文件。')
    tiername = {"green": "可自动清理", "yellow": "需人工判断", "red": "谨慎清理"}[tier]

    return (
        '<section class="pane" id="p-%d"><div class="dgrid">'
        '<div class="pane-head">'
        '<div class="kicker"><span class="pill %s">%s</span>'
        '<span class="k1">%s</span><span>·</span><span>第 %02d 项</span></div>'
        '<h1>%s<span class="sz">%s</span></h1>'
        '<div class="pathrow"><span>%s</span>'
        '<button class="cp" data-copy="%s">复制路径</button></div>'
        '</div>'
        '<div class="rail"><div class="lbl">操作</div><div class="acts">%s</div>'
        '<div class="tip" style="margin-top:12px;padding-top:0;border-top:none">%s</div>'
        '<div class="meta"><div><span>类别</span><b>%s</b></div>'
        '<div><span>路径数</span><b>%d</b></div></div></div>'
        '<div class="pane-body">%s</div>'
        '</div></section>'
        % (idx, tier[0] if tier != "yellow" else "y", tiername, e(it["type"] or "—"), idx,
           e(it["title"]), e(it["size"]), e(it["path"]),
           e("\n".join(it["paths"]) or it["path"]), "".join(acts),
           e(tip), e(it["type"] or "—"), len(it["paths"]), "".join(left)))


def _lede(d):
    """首屏结论：只说「谁最大 + 怎么办」，不重复 hero 已给出的数字。"""
    top = d.get("top") or []
    if not top:
        return _norm(d.get("overview") or "")
    head = "最大占用是 %s（%s）" % (e(top[0]["name"]), e(top[0]["size"]))
    if len(top) > 1:
        head += "，其次是 %s（%s）" % (e(top[1]["name"]), e(top[1]["size"]))
    return (head + "。这两处通常都不该整体删除 —— 真正能回收的，"
            "是其中标注为「可自动清理」的那部分。")


def _norm(t):
    return (str(t).replace("绿灯", "绿色档").replace("黄灯", "琥珀档").replace("红灯", "红色档")
            .replace("Powershell", "PowerShell").replace("powershell", "PowerShell"))


def _overview_pane(d):
    total = d["total"]
    frac = lambda v: (v / total) if total else 0.0
    segs = [("var(--g)", frac(d["green"])), ("var(--y)", frac(d["yellow"])),
            ("var(--r)", frac(d["red"])), ("var(--stone)", frac(d["other"]))]
    svg = _donut(segs)
    legend = "".join(
        '<div><i style="background:%s"></i><span>%s</span><span class="v">%.1f GB</span></div>'
        % (c, n, v)
        for c, n, v in [("var(--g)", "可自动清理", d["green"]),
                        ("var(--y)", "需人工判断", d["yellow"]),
                        ("var(--r)", "谨慎清理", d["red"]),
                        ("var(--stone)", "系统及其他", d["other"])])
    legend += ('<div class="free"><i></i><span>磁盘可用</span>'
               '<span class="v">%.1f GB</span></div>' % d["free"])
    pri = "".join("<li><span>%s</span></li>" % _norm(p) for p in d["priority"])
    lt = "".join('<div><i>%02d</i><span>%s</span></div>' % (i + 1, e(_norm(x)))
                 for i, x in enumerate(d["long_term"]))
    return (
        '<section class="pane on" id="p-overview"><div class="ov">'
        '<div class="ov-head">'
        '<div class="kicker"><span class="pill">总览</span>'
        '<span class="k1">%s 盘 · %s</span><span>·</span><span>%s</span></div>'
        '<div class="hero"><div class="lbl">可释放空间 · 含需人工判断</div>'
        '<div class="big"><span class="n">%.1f</span><span class="u">GB</span></div>'
        '<div class="bigsub">其中 <b>%.1f GB</b> 可一键释放；另有 %.1f GB 谨慎项'
        '<span class="note-inline">不计入此数</span>，需按正规流程卸载</div></div>'
        '<div class="usageline">已用 <b>%.1f</b> / %.0f GB · 可用 <b>%.1f GB</b></div>'
        '</div>'
        '<div class="ov-rail">'
        '<div class="fig"><div class="donut">%s<div class="hole">'
        '<span class="p">%.0f%%</span><span class="l">已用</span></div></div>'
        '<div class="dl">%s</div></div>'
        '<p class="dl-note">「系统及其他」= 已用总量扣除前三档，含系统文件、程序本体与用户数据。</p>'
        '<div class="rail"><div class="lbl">本次扫描</div>'
        '<div class="meta">'
        '<div><span>主机</span><b>%s</b></div>'
        '<div><span>用户</span><b>%s</b></div>'
        '<div><span>权限</span><b>%s</b></div>'
        '<div><span>未读取目录</span><b>%d 个</b></div></div>'
        '<div class="tip">扫描全程只读。左侧清单每一项都能单独打开；选中后用 J / K 键上下切换。</div>'
        '</div></div>'
        '<div class="ov-body">'
        '<div class="blk" style="margin-top:0"><div class="blk-h">执行建议 · 按收益与风险排序</div>'
        '<p>%s</p><ol class="pri" style="margin-top:12px">%s</ol></div>'
        '<div class="blk"><div class="blk-h">长期优化建议</div><div class="lt">%s</div></div>'
        '</div>'
        '</div></section>'
        % (e(d["disk_name"]), e(d["hostname"]), e(d["generated_at"]),
           d["releasable"], d["green_only"], d["red"],
           d["used"], d["total"], d["free"],
           svg, d["used_pct"], legend,
           e(d["hostname"]), e(d["user"]), "管理员" if d["elevated"] else "普通用户",
           d["denied"],
           _lede(d), pri, lt))


def build(d):
    rows = ['<button class="row s-ov on" data-go="overview" data-tier="ov" data-kw="总览 overview">'
            '<div class="r1"><span class="nm">总览</span>'
            '<span class="sz">%.1f GB</span></div>'
            '<span class="ty">已用 %.0f%% · %d 项 · 三档风险</span></button>'
            % (d["releasable"], d["used_pct"], sum(d["count"].values()))]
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
                '<span class="ty">%s</span></button>'
                % (t["key"][0], idx, t["key"], kw, e(it["title"]), e(it["size"]),
                   e(it["type"] or "—")))
            panes.append(_item_pane(it, t["key"], idx))

    body = f"""
<div class="appbar"><div class="appbar-in">
  <div class="logo"><i></i>Storage Analyzer<small>/ 空间报告</small></div>
  <span class="vr"></span>
  <div class="diskchip">
    <span><b>{e(d['disk_name'])}</b> {d['used']:.1f} / {d['total']:.0f} GB
      <em>已用 {d['used_pct']:.0f}%</em></span>
  </div>
  <span class="sp"></span>
  <span class="badge live">只读扫描</span>
  <span class="badge">{'管理员' if d['elevated'] else '普通权限'}</span>
  <span class="stamp">{e(d['generated_at'])}</span>
</div></div>
<div class="shell">
  <aside class="list">
    <div class="lhead">
      <div class="t"><h2>清单</h2><span class="cnt"><b id="cnt">{sum(d['count'].values())}</b> 项</span></div>
      <div class="tabs" role="tablist">
        <button class="tab" data-tier="all" aria-selected="true">全部</button>
        <button class="tab" data-tier="green" aria-selected="false">可自动清理</button>
        <button class="tab" data-tier="yellow" aria-selected="false">需人工判断</button>
        <button class="tab" data-tier="red" aria-selected="false">谨慎清理</button>
      </div>
      <div class="srch">
        <svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">
          <circle cx="7" cy="7" r="4.5" stroke="currentColor" stroke-width="1.6"/>
          <path d="M10.4 10.4L14 14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
        </svg>
        <input id="q" type="search" placeholder="搜索名称 / 路径 / 类型" aria-label="搜索条目">
      </div>
    </div>
    <div class="rows" id="rows">{''.join(rows)}</div>
    <button class="expand" id="expand">展开全部 {sum(d['count'].values())} 项</button>
    <div class="empty" id="empty"><div class="ic">∅</div><p>没有匹配的条目</p>
      <p class="hint">清空关键词，或切回「全部」</p></div>
  </aside>
  <main class="detail" id="detail">{''.join(panes)}</main>
</div>
<div id="toast"></div>
"""
    return ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>方案 E · Studio — C 盘空间分析</title><style>' + CSS + '</style></head><body>'
            + body + '<script>' + SHARED_JS + JS + '</script></body></html>')
