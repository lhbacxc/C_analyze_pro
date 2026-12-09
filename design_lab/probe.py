# -*- coding: utf-8 -*-
"""给页面注入一个溢出探针，便于在无头浏览器里量出横向溢出元素。"""
import io
import sys

src, dst = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
probe = (
    "<script>(function(){"
    "var NL=String.fromCharCode(10);"
    "var w=window.innerWidth,out=['scrollW='+document.documentElement.scrollWidth"
    "+' innerW='+w],els=document.querySelectorAll('body *'),seen=0;"
    "for(var i=0;i<els.length&&seen<7;i++){var r=els[i].getBoundingClientRect();"
    "if(r.right>w+1){var e=els[i];var cn=(typeof e.className==='string')?e.className:'svg';"
    "out.push(e.tagName.toLowerCase()+'|'+cn+'|right='+Math.round(r.right)"
    "+'|w='+Math.round(r.width));seen++;}}"
    "var d=document.createElement('div');"
    "d.style.cssText='position:absolute;left:0;top:0;width:100%;z-index:99999;"
    "background:#fff;color:#000;font:10px monospace;padding:6px;white-space:pre-wrap';"
    "d.textContent=out.join(NL);"
    "document.body.insertBefore(d,document.body.firstChild);})();</script>"
)
s = s.replace('</body>', probe + '</body>')
io.open(dst, 'w', encoding='utf-8', newline='\n').write(s)
print('probe ->', dst)
