#!/usr/bin/env python3
"""WCAG 2.2 AA contrast and target-size measurement for the ten ad-allowlisted articles, in headless Chrome.
Read-only. Text runs on a gradient, image or unmeasurable background are reported separately, never counted as passes.
Usage: python scripts/audit_ad_pages_a11y.py [--json out.json]"""
from __future__ import annotations
import json, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_cookie_consent_browser as T  # noqa: E402

PAGES = list(json.loads((HERE.parent / "data/ad_activation.json").read_text(encoding="utf-8"))["pages"])
JS = r"""
(function(){
 function parse(c){var m=c.match(/rgba?\(([^)]+)\)/);if(!m)return null;var p=m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};}
 function over(f,b){var a=f.a;return {r:f.r*a+b.r*(1-a),g:f.g*a+b.g*(1-a),b:f.b*a+b.b*(1-a),a:1};}
 function lum(c){function f(v){v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4);}return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b);}
 function ratio(a,b){var l1=lum(a),l2=lum(b);if(l1<l2){var t=l1;l1=l2;l2=t;}return (l1+0.05)/(l2+0.05);}
 function bgOf(el){var layers=[];var n=el;var unm=false;while(n&&n.nodeType===1){var s=getComputedStyle(n);if(s.backgroundImage&&s.backgroundImage!=='none')unm=true;var c=parse(s.backgroundColor);if(c&&c.a>0){layers.push(c);if(c.a>=1)break;}n=n.parentElement;}
  var base={r:255,g:255,b:255,a:1};for(var i=layers.length-1;i>=0;i--)base=over(layers[i],base);return {c:base,unm:unm};}
 var out=[],unm=[],seen=new Set();
 var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);var t;
 while(t=w.nextNode()){var txt=t.nodeValue.trim();if(!txt)continue;var el=t.parentElement;if(!el||seen.has(el))continue;
  var s=getComputedStyle(el);if(s.visibility==='hidden'||s.display==='none')continue;var r=el.getBoundingClientRect();if(r.width<1||r.height<1)continue;
  var tag=el.tagName;if(tag==='SCRIPT'||tag==='STYLE'||tag==='NOSCRIPT')continue;
  var anc=el,hid=false;while(anc){var cs=getComputedStyle(anc);if(cs.display==='none'||cs.visibility==='hidden'||anc.hidden||cs.opacity==='0'){hid=true;break;}anc=anc.parentElement;}if(hid)continue;
  seen.add(el);var fg=parse(s.color);var b=bgOf(el);var op=1;var a2=el;while(a2){op*=parseFloat(getComputedStyle(a2).opacity);a2=a2.parentElement;}
  var f=over({r:fg.r,g:fg.g,b:fg.b,a:fg.a*op},b.c);var size=parseFloat(s.fontSize);var bold=parseInt(s.fontWeight)>=700;var large=size>=24||(size>=18.66&&bold);
  var rt=ratio(f,b.c);var need=large?3:4.5;var rec={sel:el.tagName.toLowerCase()+(el.className&&typeof el.className==='string'?'.'+el.className.trim().split(/\s+/)[0]:''),fg:s.color,bg:'rgb('+Math.round(b.c.r)+','+Math.round(b.c.g)+','+Math.round(b.c.b)+')',op:op,ratio:Math.round(rt*100)/100,need:need,size:size,text:txt.slice(0,40)};
  if(b.unm)unm.push(rec);else if(rt<need)out.push(rec);}
 var small=[];document.querySelectorAll('a,button,input,select,summary,[role=button]').forEach(function(e){var cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden')return;var r=e.getBoundingClientRect();if(r.width<1||r.height<1)return;
  if((r.width<24||r.height<24)&&!(e.tagName==='A'&&cs.display==='inline')&&!e.closest('p,li,td,dd,span'))small.push({sel:e.tagName.toLowerCase()+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/)[0]:''),w:Math.round(r.width),h:Math.round(r.height),text:(e.textContent||'').trim().slice(0,30)});});
 var names=[];document.querySelectorAll('a,button').forEach(function(e){var cs=getComputedStyle(e);if(cs.display==='none')return;if(!(e.textContent||'').trim()&&!e.getAttribute('aria-label')&&!e.querySelector('img[alt]:not([alt=""])'))names.push(e.outerHTML.slice(0,80));});
 var imgs=[];document.querySelectorAll('img:not([alt])').forEach(function(e){imgs.push(e.src.slice(-40));});
 return {fail:out,unmeasured:unm.length,small:small,noname:names,noalt:imgs,h1:document.querySelectorAll('h1').length,lang:document.documentElement.lang,main:document.querySelectorAll('main,[role=main]').length};
})()
"""
def main() -> None:
    h = T.Harness(); res = {}
    try:
        for width in (1280, 390):
            for page in PAGES:
                tab = h.tab(cmp="clear", width=width)
                tab.goto(h.base + page, settle=3.0)
                res[f"{page}@{width}"] = tab.js(JS)
                h.close(tab)
    finally:
        h.stop()
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(res, indent=1), encoding="utf-8")
    for k, v in res.items():
        print(f"{k}: contrast_fail={len(v['fail'])} unmeasured={v['unmeasured']} small_targets={len(v['small'])} unnamed={len(v['noname'])} noalt={len(v['noalt'])} h1={v['h1']} lang={v['lang']} main={v['main']}")
    pairs = Counter((r["fg"], r["bg"], r["ratio"], r["sel"]) for v in res.values() for r in v["fail"])
    print("\nTop failing (fg, bg, ratio, selector):")
    for (fg, bg, ratio, sel), n in pairs.most_common(25):
        print(f"{n:4d}  {fg} on {bg} = {ratio}  {sel}")

if __name__ == "__main__":
    main()
