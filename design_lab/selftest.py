# -*- coding: utf-8 -*-
"""交互自检：注入脚本模拟点击筛选/搜索/展开/复制，把结果打印到页面顶部。"""
import io
import sys

src, dst, kind = sys.argv[1], sys.argv[2], sys.argv[3]

COMMON = (
    "var R=[];function log(s){R.push(s)}"
    "function vis(sel){return [].filter.call(document.querySelectorAll(sel),"
    "function(e){return e.style.display!=='none'}).length}"
)

CASES = {
    "v1": COMMON + """
log('items=' + document.querySelectorAll('details.item').length);
document.querySelector('.chip[data-tier="green"]').click();
log('green=' + vis('details.item'));
document.querySelector('.chip[data-tier="all"]').click();
log('all=' + vis('details.item'));
var q=document.getElementById('q'); q.value='edge';
q.dispatchEvent(new Event('input',{bubbles:true}));
log('searchEdge=' + vis('details.item'));
q.value=''; q.dispatchEvent(new Event('input',{bubbles:true}));
var d=document.querySelector('details.item');
d.querySelector('summary').click();
log('opened=' + document.querySelectorAll('details[open]').length);
var b=document.querySelector('.btn-copy, .copy[data-copy]');
log('copyBtn=' + (b? 'yes':'no'));
""",
    "v2": COMMON + """
log('items=' + document.querySelectorAll('details.it').length);
document.querySelector('.f[data-tier="yellow"]').click();
log('yellow=' + vis('details.it'));
log('cnt=' + document.getElementById('cnt').textContent);
document.querySelector('.f[data-tier="all"]').click();
var q=document.getElementById('q'); q.value='nvidia';
q.dispatchEvent(new Event('input',{bubbles:true}));
log('grepNvidia=' + vis('details.it'));
""",
    "v3": COMMON + """
log('rows=' + document.querySelectorAll('.row[data-go]').length);
log('panes=' + document.querySelectorAll('.pane').length);
document.querySelector('.row[data-go="5"]').click();
log('activePane=' + (document.querySelector('.pane.on')||{}).id);
document.querySelector('.tab[data-tier="red"]').click();
log('redRows=' + vis('.row[data-tier]'));
var q=document.getElementById('q'); q.value='npm';
q.dispatchEvent(new Event('input',{bubbles:true}));
log('qNpm=' + vis('.row[data-tier]'));
""",
    "v4": COMMON + """
log('items=' + document.querySelectorAll('details.it').length);
document.querySelector('.f[data-tier="green"]').click();
log('green=' + vis('details.it'));
document.querySelector('.f[data-tier="all"]').click();
var q=document.getElementById('q'); q.value='缓存';
q.dispatchEvent(new Event('input',{bubbles:true}));
log('qCache=' + vis('details.it'));
""",
}

script = ("<script>(function(){var NL=String.fromCharCode(10);" + CASES[kind] +
          "var d=document.createElement('div');"
          "d.style.cssText='position:fixed;left:0;top:0;right:0;z-index:99999;background:#fff;"
          "color:#000;font:11px/1.5 monospace;padding:8px;white-space:pre-wrap';"
          "d.textContent=R.join(NL);document.body.appendChild(d);})();</script>")

s = io.open(src, encoding='utf-8').read()
s = s.replace('</body>', script + '</body>')
io.open(dst, 'w', encoding='utf-8', newline='\n').write(s)
print('test ->', dst)
