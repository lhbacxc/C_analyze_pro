# -*- coding: utf-8 -*-
"""报告页自检：注入脚本模拟筛选 / 搜索 / 切换 / 点击不可用按钮，把结果打印在页面顶部。

用法：python _selftest_report.py <report.html> <out.html>
"""
import io
import sys

src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()

TEST = r"""
<script>(function(){
  var NL = String.fromCharCode(10), R = [];
  function log(s){ R.push(s); }
  function vis(sel){ return [].filter.call(document.querySelectorAll(sel), function(x){
    return x.offsetParent !== null; }).length; }

  log('rows=' + document.querySelectorAll('.row[data-go]').length);
  log('panes=' + document.querySelectorAll('.pane').length);
  log('notes=' + document.querySelectorAll('.note').length);

  // 默认应是总览
  log('active=' + (document.querySelector('.pane.on') || {}).id);

  // 点第三个条目
  var r3 = document.querySelectorAll('.row[data-go]')[3];
  r3.click();
  log('afterClick=' + (document.querySelector('.pane.on') || {}).id);

  // 筛选：可自动清理
  document.querySelector('.tab[data-tier="green"]').click();
  log('greenRows=' + vis('.row[data-tier]'));
  log('cnt=' + document.getElementById('cnt').textContent);

  // 搜索
  var q = document.getElementById('q');
  q.value = 'edge'; q.dispatchEvent(new Event('input', {bubbles:true}));
  log('searchEdge=' + vis('.row[data-tier]'));
  q.value = ''; q.dispatchEvent(new Event('input', {bubbles:true}));

  // 回到全部，点一个不可用按钮，看 toast 是否给出原因
  document.querySelector('.tab[data-tier="all"]').click();
  var off = document.querySelector('.b.off');
  log('offBtn=' + (off ? off.textContent.trim() : 'none'));
  if(off){ off.click(); }
  var t = document.getElementById('toast');
  log('toast=' + (t && t.className.indexOf('show') >= 0 ? 'shown' : 'hidden'));
  log('toastText=' + (t ? t.textContent.slice(0, 16) : ''));
  var d = document.createElement('div');
  d.style.cssText = 'position:fixed;left:0;top:0;right:0;z-index:99999;background:#fff;' +
    'color:#000;font:12px/1.6 monospace;padding:8px;white-space:pre-wrap';
  d.textContent = R.join(NL);
  document.body.appendChild(d);
})();</script>
"""

io.open(dst, 'w', encoding='utf-8').write(s.replace('</body>', TEST + '</body>'))
print('selftest ->', dst)
