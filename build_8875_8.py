"""Build UI-only Dash 8875.8. Use Python 3.12.14 in the private 8875 repository.
Run build_8875_4.py then build_8875_6.py and build_8875_7.py in order. Output dist-8875-8/worker.js.
Only the presentation assets and release markers change. No production reads or writes.
Tenorite uses the existing authenticated UI asset. Keep the original for rollback.
"""
from pathlib import Path
import sys,json,hashlib,gzip,base64
root=Path(__file__).resolve().parent
sha=lambda data:hashlib.sha256(data).hexdigest()
baseline='b8efd0e9780dc8730d24c21dc761d472fb6b0818f8b1d80d1d9fc95cfa5e313e'
expected='2e695537709bf4ae32a5f4938f2ab271d9d8d770150e1fe39a51fd73a9f030cf'
def check(ok,msg):
 if not ok:raise ValueError(msg)
def once(s,a,b):
 check(s.count(a)==1,'Pola acuan berubah '+a[:46]);return s.replace(a,b,1)
def decode_tools(text):
 files=json.JSONDecoder().raw_decode(text.split('const toolFiles=',1)[1])[0]
 blocks=[base64.b64decode(''.join(json.JSONDecoder().raw_decode(s)[0])) for s in text.split('const toolBytes=[',1)[1].split('function(){return ')[1:]]
 check(len(blocks)==max(e[1]for e in files.values())+1,'Jumlah aset tidak sesuai')
 return files,blocks
def body(key,files,blocks):
 mime,i,gz=files[key]
 return gzip.decompress(blocks[i])if gz else blocks[i]
def fn(b):
 s=base64.b64encode(b).decode()
 return 'function(){return [\n'+',\n'.join('"'+s[i:i+16000]+'"'for i in range(0,len(s),16000))+'\n].join("")}'
changes={
'/fitur/tampilan/menu.css':r'''@media screen{
#hubLauncher.vOrb,#hubMenu.vDrawer .hubTitle #hubClose{width:50px;height:50px;min-width:50px;display:grid;place-items:center;background:#ffffffa8;backdrop-filter:blur(10px);border-radius:15px;overflow:hidden;border:1px solid #ffffffcc;padding:0;box-shadow:inset 0 1px 1px #fffe,0 2px 4px #23446f1e,0 8px 15px -5px #2045714a;cursor:pointer;box-sizing:border-box}
#hubLauncher.vOrb{left:12px;top:8px;z-index:135}
#hubLauncher.vOrb img,#hubMenu.vDrawer .hubTitle #hubClose img{height:24px;width:24px;object-fit:contain;display:block}
#hubLauncher.vOrb span{display:none}
#hubLauncher.vOrb[aria-expanded=true]{opacity:0}
#hubMenu.vDrawer[open]{position:fixed;inset:var(--menuY,0px) auto auto var(--menuX,0px)!important;display:flex;flex-direction:column;gap:0;width:min(300px,100vw);height:max-content;max-width:100vw;max-height:calc(100dvh - var(--menuY,0px));padding:10px 12px 12px;margin:0;box-sizing:border-box;background:transparent;border:none;box-shadow:none;backdrop-filter:none;overflow:hidden;overscroll-behavior:contain;--from:-38px;border-radius:0;font-family:Tenorite,"Source Sans 3",system-ui,sans-serif}
#hubMenu.vDrawer::backdrop{background:rgba(27,49,78,.055);backdrop-filter:none}
#hubMenu.vDrawer .hubTitle{display:flex;background:none;border:0;padding:0;min-height:50px;flex:none;align-items:center;justify-content:flex-start;margin:0 0 5px}
#hubMenu.vDrawer .hubTitle #hubClose{margin:0;position:relative;inset:auto;background:#ffffffd6;touch-action:none;user-select:none}
#hubMenu.vDrawer .hubList{display:flex;flex-direction:column;gap:9px;align-items:stretch;overflow-y:auto;overflow-x:hidden;scrollbar-width:none;overscroll-behavior:contain;padding:5px 11px 14px;margin:0 -10px;flex:0 1 auto;background:none;max-height:none;min-height:0}
#hubMenu.vDrawer .hubList section,#hubMenu.vDrawer .hubList section.hubExtras{display:flex;flex-direction:column;gap:9px;flex:none;border:0;padding:0;margin:0;background:none}
#hubMenu.vDrawer .hubList section:not(.vOn)>a{display:none}
#hubMenu.vDrawer .hubList :is(a,button.vGroup),#hubMenu.vDrawer :is(.hubTools,.hubPref){display:flex;flex:none;align-items:center;height:50px;padding:0 15px;gap:12px;background:linear-gradient(150deg,#ffffffc7,#f4faff96);border-radius:15px;border:1px solid #ffffffbf;box-shadow:inset 0 1px 1px #fff,0 2px 4px #23446f18,0 8px 15px -5px #20457136;backdrop-filter:blur(10px) saturate(1.09);font:600 16px/1.15 Tenorite,"Source Sans 3",system-ui,sans-serif;color:#192f49;cursor:pointer;width:100%;box-sizing:border-box;transition:background .17s,transform .17s;animation:vArrival .28s cubic-bezier(.2,.72,.27,1) backwards;animation-delay:var(--delay,0ms)}
#hubMenu.vDrawer .hubList .vGroup{height:40px!important;font-size:14px!important;background:linear-gradient(145deg,#f4fbffec,#dceeffed)!important;color:#324966!important}
#hubMenu.vDrawer .hubList .vGroup:after{content:"";width:7px;height:7px;transform:rotate(45deg);border-right:1.6px solid;border-bottom:1.6px solid;margin:-3px 4px 0 auto}
#hubMenu.vDrawer .hubList .vGroup[aria-expanded=true]:after{transform:rotate(225deg);margin-top:4px}
#hubMenu.vDrawer .hubList a:hover,#hubMenu.vDrawer .hubList .vGroup:hover{background:#fff!important;color:#a91d32!important;transform:translateX(2px)}
#hubMenu.vDrawer .hubList a[aria-current=page]{background:linear-gradient(135deg,#dc1839f2,#b5183bef)!important;color:white!important;box-shadow:inset 0 1px 2px #ffffff91,0 6px 12px -4px #96213b65;border-color:#ffffff77}
#hubMenu.vDrawer .hubList :is(a,button) svg{width:19px;height:19px;color:inherit;flex:none}
#hubMenu.vDrawer .hubTools{display:grid;grid-template-columns:repeat(auto-fit,minmax(78px,1fr));height:auto;margin-top:5px;padding:6px;gap:4px}
#hubMenu.vDrawer .hubTools button{font:600 13px/1.2 Tenorite,"Source Sans 3",sans-serif;justify-content:center;padding:8px 2px;white-space:normal;flex-direction:column;min-height:44px;gap:4px}
#hubMenu.vDrawer .hubPref{font-size:14px;margin-top:6px;height:42px}
#hubMenu.vDrawer button:focus-visible,#hubMenu.vDrawer a:focus-visible{outline:2px solid #b51a37;outline-offset:2px}
#hubMenu.vDrawer.vExit .hubList :is(a,button){animation:vLeave .2s ease-in forwards;animation-delay:var(--reverse,0s)}
@keyframes vArrival{from{opacity:0;transform:translateX(var(--from)) scale(.94)}to{opacity:1;transform:none}}
@keyframes vLeave{from{opacity:1}to{opacity:0;transform:translateX(var(--from)) scale(.95)}}
@media(max-width:820px){#hubMenu.vDrawer[open]{width:min(274px,100vw)}#hubLauncher.vOrb{left:9px;top:7px;width:46px;min-width:46px;height:46px}}
@media(max-height:600px){#hubMenu.vDrawer .hubList :is(a,button.vGroup){height:40px;font-size:14px}#hubMenu.vDrawer .hubList,#hubMenu.vDrawer .hubList section{gap:6px}#hubMenu.vDrawer .hubTitle{min-height:44px}#hubMenu.vDrawer .hubTitle #hubClose{min-width:42px;width:42px;height:42px}}
@media(prefers-reduced-motion:reduce){#hubLauncher.vOrb:after,#hubMenu.vDrawer *{animation:none!important;transition:none!important}}
}
@media screen{
#hubLauncher.vOrb{overflow:visible;box-shadow:none;background:transparent;border:0;backdrop-filter:none;isolation:isolate;transition:none;touch-action:none}
#hubLauncher.vOrb:after{content:none}
#hubLauncher.vOrb .vFace{display:grid;position:absolute;inset:0;place-items:center;overflow:hidden;pointer-events:none;border-radius:30%;background:linear-gradient(145deg,#ffffff47,transparent 54%,#ffffff15),rgba(255,255,255,.50);box-shadow:inset 0 0 0 1px #ffffffda,0 2px 4px #23446f18,0 8px 15px -5px #2045714a;backdrop-filter:blur(10px)}
#hubLauncher.vOrb .vFace img{width:24px;height:24px;filter:drop-shadow(0 0 1px #fff8)}
#hubLauncher.vOrb .vFace:before{content:"";position:absolute;width:23.16px;height:24px;z-index:1;background:#fff;clip-path:polygon(39.455% 34.254%,83.636% 30.877%,55.273% 45.482%,60.227% 62.018%,15.636% 65.395%,44.318% 50.658%)}
#hubLauncher.vOrb .vFace:after,#hubLauncher.vOrb:before{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;animation:vCut 6s ease-in-out infinite;mask:linear-gradient(110deg,black 48%,transparent 53%) 100% 50%/260% 100% no-repeat;background:url(media/white.webp) center/27.8px 27.8px no-repeat,linear-gradient(145deg,#ffffff47,transparent 54%,#ffffff15),rgba(218,9,41,.94);box-shadow:inset 0 0 0 1px #ffffff90;border-radius:inherit}
#hubLauncher.vOrb:before{content:none}
#hubLauncher.vOrb .vFace .vGleam{position:absolute;inset:0;z-index:3;animation:vLight 6s ease-in-out infinite;background:linear-gradient(110deg,transparent 46.8%,#fff1ec12 48%,#ffffff36 49.3%,#ffffffdc 49.92% 50.08%,#eafaff36 50.7%,#eafaff12 52%,transparent 53.2%) 100% 50%/260% 100% no-repeat;mask:linear-gradient(#0006,#000 32%,#000d 57%,#0004)}
#hubLauncher.vOrb.vStill .vFace:after,#hubLauncher.vOrb.vStill .vGleam{display:none}
@keyframes vCut{0%,8%,92%,100%{mask-position:100% 50%}42%,58%{mask-position:0% 50%}}
@keyframes vLight{0%,8%,92%,100%{background-position:100% 50%}42%,58%{background-position:0% 50%}}
.vRunway{position:fixed;inset:0;z-index:134;contain:strict;overflow:hidden;pointer-events:none!important}
.vRunway[hidden]{display:none!important}
.vRunway canvas,.vRunway .vCourier{display:block;position:absolute;left:0;top:0;pointer-events:none;width:100px;height:110px}
.vRunway .vCourier{width:40px;height:40px;overflow:hidden;box-shadow:inset 0 0 0 1px #ffffffed,0 4px 9px #28385241;background:#fffc url(media/kurir.svg) center 4px/24px auto no-repeat;z-index:1}
#hubMenu.vDrawer .vMotionBar{display:flex;gap:6px;flex:none;margin-top:6px}
#hubMenu.vDrawer .vMotionBar button{border:1px solid #ffffffdd;border-radius:12px;font:600 13px/1.1 Tenorite,"Source Sans 3",system-ui,sans-serif;color:#243d57;background:#fffffff0;min-height:38px;cursor:pointer;display:flex;justify-content:center;flex:1;align-items:center;white-space:normal;padding:3px 4px}
#hubMenu.vDrawer .vMotionBar button:hover,#hubMenu.vDrawer .vMotionBar button[aria-pressed=true]{background:#fff0f5;color:#a31935}
#hubMenu.vDrawer .vMotionBar button:disabled{color:#526177;cursor:default}
#hubMenu.vDrawer .hubList{touch-action:pan-y;overscroll-behavior:contain}
html.vLocked,html.vLocked body{overflow:hidden!important;overscroll-behavior:none!important}
@media (max-height:420px){#hubMenu.vDrawer .vMotionBar{display:none}}
@media (prefers-reduced-motion:reduce){#hubLauncher.vOrb .vFace:after,#hubLauncher.vOrb .vGleam,.vRunway{display:none}}
}

@media screen {
#hubMenu.vDrawer .hubTitle #hubClose:active{cursor:grabbing}
#hubMenu.vDrawer .hubList section{min-width:0}
#hubMenu.vDrawer .hubList a{overflow-wrap:anywhere;white-space:normal;text-align:left}
#hubMenu.vDrawer .hubList .vGroup svg{fill:none;stroke:currentColor;stroke-width:1.7;stroke-linejoin:round}
#hubMenu.vDrawer .hubTools{flex:none}
#hubMenu.vDrawer[open]{padding-top:max(8px,env(safe-area-inset-top));padding-bottom:max(8px,env(safe-area-inset-bottom))}
}
@media screen and (max-height:340px){
 #hubMenu.vDrawer[open]{overflow-y:auto}
 #hubMenu.vDrawer .hubList{min-height:86px}
}

@media screen {html.vSky.vKeepGutter{scrollbar-gutter:stable!important}}
@media screen {
 #hubLauncher.vOrb,#hubMenu.vDrawer .hubTitle #hubClose{width:42px;height:42px;min-width:42px;border-radius:12px}
 #hubLauncher.vOrb{left:11px;top:6px}
 #hubMenu.vDrawer[open]{padding-top:max(6px,env(safe-area-inset-top))}
 #hubMenu.vDrawer .hubTitle{min-height:42px;margin:0 0 2px}
 #hubMenu.vDrawer .hubList,#hubMenu.vDrawer .hubList section,#hubMenu.vDrawer .hubList section.hubExtras{gap:6px}
 #hubMenu.vDrawer .hubList :is(a,button.vGroup),#hubMenu.vDrawer .hubPref{height:auto;min-height:39px;gap:10px;padding:6px 12px;border-radius:12px;font-size:14px;line-height:1.15;text-align:left}
 #hubMenu.vDrawer .hubList .vGroup{height:auto!important;min-height:34px;font-size:13px!important}
 #hubMenu.vDrawer .hubList :is(a,button) svg{width:17px;height:17px}
 #hubMenu.vDrawer .hubTools{padding:4px 6px;gap:4px;margin-top:3px;border-radius:12px}
 #hubMenu.vDrawer .hubTools button{min-height:36px;font-size:12px;padding:4px;gap:4px}
 #hubMenu.vDrawer .vMotionBar button{min-height:34px;font-size:12px}
}
@media screen and (max-width:820px) {
 #hubLauncher.vOrb{left:8px}
 #hubMenu.vDrawer .hubList a{min-height:41px}
 #hubMenu.vDrawer .hubList .vGroup{min-height:38px}
}
/* Dash 8875.8. Two floating banks keep the four module tabs stationary. */
@media screen{
 #hubMenu.vDrawer[open]{width:min(448px,100vw);padding-inline:10px}
 #hubMenu.vDrawer .hubList{display:grid;grid-template-columns:minmax(0,43fr) minmax(0,57fr);grid-template-rows:minmax(0,1fr);padding:5px 2px 8px;align-items:start;gap:9px;margin:0;overflow:hidden}
 #hubMenu.vDrawer [data-module=tools]{--tone:#6b3caa;--ink:#54248e;--wash:#f0e9ff;--edge:#d5c1f7}
 #hubMenu.vDrawer [data-module=procurement]{--tone:#1759b2;--ink:#104b99;--wash:#e4efff;--edge:#accdf6}
 #hubMenu.vDrawer [data-module=stock]{--tone:#007364;--ink:#005e54;--wash:#ddf6f0;--edge:#a3dfd2}
 #hubMenu.vDrawer [data-module=ifm]{--tone:#b2490d;--ink:#923808;--wash:#ffecda;--edge:#f6c49e}
 #hubMenu.vDrawer .hubList section:not(.vOn){display:none!important}
 #hubMenu.vDrawer .hubList .vRail,#hubMenu.vDrawer .hubList section.vOn{
  grid-column:auto;grid-row:auto;display:flex;flex-direction:column;min-width:0;min-height:0;max-height:100%;box-sizing:border-box;margin:0;
  padding:7px;gap:6px;border:1px solid #ffffffeb;border-radius:16px;
  background:linear-gradient(170deg,#fffffff2,#eef6ffe8);box-shadow:0 3px 7px -3px #17385652,inset 0 1px 2px #fff;
  backdrop-filter:blur(15px) saturate(1.12);overflow:auto;overscroll-behavior:contain;scrollbar-width:thin
 }
 #hubMenu.vDrawer .vTabs{display:flex;flex-direction:column;gap:6px}
 #hubMenu.vDrawer .hubList .vLabel{display:flex;align-items:center;flex:none;font:700 11.5px/1.2 Tenorite,system-ui,sans-serif;color:#425975;letter-spacing:.075em;text-transform:uppercase;padding:5px 6px 4px;text-align:left;white-space:nowrap}
 #hubMenu.vDrawer .hubList section.vOn .vLabel{color:var(--ink);gap:7px}
 #hubMenu.vDrawer .hubList section.vOn .vLabel:before{content:"";width:7px;height:7px;border-radius:50%;background:var(--tone)}
 #hubMenu.vDrawer .hubList .vRail button.vGroup{
  display:flex;align-items:center;justify-content:flex-start;gap:8px;min-height:44px;
  background:var(--wash)!important;color:var(--ink)!important;border:1px solid var(--edge);border-radius:10px;
  font-size:14px!important;font-weight:700;line-height:1.12;box-shadow:inset 0 1px 1px #ffffffa1;
  white-space:normal;overflow-wrap:normal;text-align:left;padding:7px 9px;transform:none
 }
 #hubMenu.vDrawer .hubList .vRail button.vGroup:hover{border-color:var(--tone)}
 #hubMenu.vDrawer .hubList .vRail button.vGroup[aria-selected=true]{
  color:white!important;background:var(--tone)!important;border-color:var(--tone);box-shadow:inset 0 1px 2px #ffffff4a,0 3px 5px -2px #1c355547
 }
 #hubMenu.vDrawer .hubList .vRail button.vGroup:after{display:none}
 #hubMenu.vDrawer .hubList .vRail button.vGroup[aria-selected=true]:after{display:block;content:"";width:6px;height:6px;flex:none;transform:rotate(-45deg);border:solid currentColor;border-width:0 2px 2px 0;margin:0 2px 0 auto}
 #hubMenu.vDrawer .hubList section.vOn>a{
  display:flex;align-items:center;justify-content:flex-start;gap:8px;font-size:14px;font-weight:600;
  background:#ffffffd6;color:#243a52;min-height:44px;box-shadow:0 1px 2px #243e5710;
  border:1px solid #dce6f1;border-radius:10px;padding:7px 9px;margin:0;white-space:normal;text-decoration:none
 }
 #hubMenu.vDrawer .hubList section.vOn>a:hover{color:var(--ink)!important;background:#fff!important;border-color:var(--edge);transform:none}
 #hubMenu.vDrawer .hubList section.vOn>a[aria-current=page]{color:var(--ink)!important;background:var(--wash)!important;border-color:var(--tone);font-weight:700}
 #hubMenu.vDrawer .hubList section.vOn>a[aria-current=page]:after{content:"";width:9px;height:5px;flex:none;border:solid currentColor;border-width:0 0 2px 2px;transform:rotate(-45deg);margin:-3px 1px 0 auto}
 #hubMenu.vDrawer .hubList :is(a,button) svg{display:block;color:inherit}
 #hubMenu.vDrawer .hubTools{margin-top:0;position:static;background:#ffffffe0}
 #hubMenu.vDrawer .hubPref{margin-top:0;background:#ffffffe0}
 #hubMenu.vDrawer .vMotionBar button{font-size:13px}
}
@media screen and (max-width:450px){
 #hubMenu.vDrawer[open]{padding-inline:6px}
 #hubMenu.vDrawer .hubList{gap:6px;grid-template-columns:minmax(0,42fr) minmax(0,58fr)}
 #hubMenu.vDrawer .hubList .vRail,#hubMenu.vDrawer .hubList section.vOn{padding:5px;border-radius:13px}
 #hubMenu.vDrawer .hubList .vRail button.vGroup,#hubMenu.vDrawer .hubList section.vOn>a{gap:6px;min-height:46px;font-size:13.5px!important;padding:6px}
 #hubMenu.vDrawer .hubList section.vOn>a{min-height:46px}
 #hubMenu.vDrawer .hubList :is(a,button) svg{width:16px;height:16px}
 #hubMenu.vDrawer .hubList .vLabel{font-size:11px;letter-spacing:.05em}
 #hubMenu.vDrawer .hubList .vRail button.vGroup span{min-width:0;overflow-wrap:anywhere}
}
@media screen and (max-width:369px){
 #hubMenu.vDrawer .hubList .vRail button.vGroup{font-size:13px!important;gap:4px;padding-inline:4px}
 #hubMenu.vDrawer .hubList .vRail button.vGroup[aria-selected=true]:after{display:none}
 #hubMenu.vDrawer .hubList section.vOn>a{font-size:13px!important;gap:4px}
}
@media screen and (max-width:338px){
 #hubMenu.vDrawer .hubList .vRail button.vGroup svg{display:none}
 #hubMenu.vDrawer .hubList .vRail button.vGroup{padding-inline:7px}
}
@media screen and (max-height:430px){
 #hubMenu.vDrawer .hubList .vRail button.vGroup,#hubMenu.vDrawer .hubList section.vOn>a{min-height:35px;padding-block:5px}
 #hubMenu.vDrawer .hubList{min-height:110px}
}
@media screen and (min-height:431px){#hubMenu.vDrawer .hubList section.vOn[data-module=stock]>a{min-height:40px}}
@media screen and (max-height:430px){#hubMenu.vDrawer .hubList section.vOn,#hubMenu.vDrawer .hubList .vRail{max-height:100%;align-self:stretch}}
@media screen{#hubMenu.vDrawer .hubList section.vOn>a svg.vIcon{fill:none;stroke:currentColor;stroke-width:1.7;stroke-linejoin:round;stroke-linecap:round}}
''',
'/fitur/tampilan/tema.css':r'''/* Dash 8875.4 • Lapisan presentasi. Panggil setelah gaya asli. */
@font-face{font-family:"Source Sans 3";font-style:normal;font-weight:400;src:url(media/regular.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Source Sans 3";font-style:normal;font-weight:600;src:url(media/semibold.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Source Sans 3";font-style:normal;font-weight:700;src:url(media/bold.woff2) format("woff2");font-display:swap}
@media screen{
html.vSky{
 --paper:linear-gradient(155deg,rgba(255,255,255,.63),rgba(245,250,255,.44) 55%,rgba(245,251,255,.55));
 --tile:linear-gradient(172deg,rgba(255,255,255,.42),rgba(246,250,255,.314) 53%,rgba(243,250,255,.36));
 --raised:inset 0 1px 1px #ffffffe8,inset 1px 0 1px #ffffff85,inset -1px -1px 1px #f9fdffac,0 2px 4px -1px #244e761c,0 6px 11px -4px #224c8033,0 15px 28px -14px #17498754;
 --r:18px;--berry:#a91d32;--ruby:#d01f3c;--navyText:#15283f;--dim:#394c64;--lineV:#6a8cac30;
 --fontV:"Source Sans 3",system-ui,sans-serif;
 background:#e2f2ff url(media/sky.webp) center bottom/cover no-repeat fixed;
 font-family:var(--fontV);color:var(--navyText);font-size:16px
}
html.vSky body,html.vSky body[data-hub]{background:transparent!important;color:var(--navyText);font-family:var(--fontV)!important;--gutter:16px;--inkHub:var(--navyText);--ink:var(--navyText);--muted:var(--dim);--navy:#173956;--accentHub:var(--ruby);--red:var(--berry);letter-spacing:0}
.vSky body :is(button,input,select,textarea,table,h1,h2,h3,h4,p,summary,.btn,.control,.kpi-value){font-family:var(--fontV)!important}
.vSky body :is(a,button,summary,input,select):focus-visible{outline:2px solid var(--berry);outline-offset:2px}
.vSky .vIcon{width:18px;height:18px;flex:none;vertical-align:middle;display:inline-block;color:inherit;fill:none;stroke:currentColor;stroke-width:1.75;stroke-linecap:round;stroke-linejoin:round}
.vSky body.hubMounted header.hubHeader{
 background:transparent!important;box-shadow:none;border:0!important;backdrop-filter:none;padding:8px 16px 8px 74px!important;min-height:65px!important;align-items:center;gap:10px
}
.vSky body.hubMounted header.hubHeader>h1{min-width:0;border:0;padding:0;margin:0;flex:1 1 auto;font-size:20px;letter-spacing:-.025em;line-height:1.08;font-weight:700}
.vSky body.hubMounted #hubPages{display:none!important}
.vSky body.hubMounted .vBar,.vSky body.hubMounted header.hubHeader .metrics-line{display:flex;flex:none;width:auto;gap:8px;align-items:center;flex-wrap:nowrap;justify-content:flex-end;margin:0 0 0 auto;order:0}
.vSky .vMark{display:inline-flex;align-items:center;gap:6px;font:600 12px/1.2 var(--fontV);color:#435970;padding-right:8px}
.vMark:before{content:"";width:7px;height:7px;background:#2a977d;box-shadow:0 0 0 3px #fff8;border-radius:50%}
.vSky body .vAction,.vSky body.hubMounted header.hubHeader .metrics-line #save-xlsx,.vSky body #filters #reset{
 display:inline-flex;flex:none;align-items:center;justify-content:center;gap:7px;font:600 14px/1.1 var(--fontV);color:var(--dim);background:#ffffffbe;border:1px solid #8caccc4d;border-radius:11px;box-shadow:inset 0 1px 1px white,0 2px 5px #3054760b;min-height:38px;padding:8px 13px;cursor:pointer;white-space:nowrap
}
.vSky body.hubMounted header.hubHeader .metrics-line #save-xlsx{color:#10151b;background:white;border-color:#b7cadd;min-width:90px}
.vSky body #filters #reset{height:40px;color:var(--berry);background:#fff9fbdb;font-size:13px}
.vSky .vAction:hover,.vSky body #filters #reset:hover{border-color:#cf4866a3;background:white;color:var(--berry)}
.vSky .vAction .vIcon{width:16px;height:16px}
.vSky .vHide,.vSky #kpi{display:none!important}
.vSky body[data-hub=reports] .app{min-height:540px;height:100dvh}
.vSky .app>main:not([hidden]):has(#report-table){display:flex;flex-direction:column;gap:14px;padding:0 var(--gutter) 16px;overflow:visible;min-width:0}
.vSky body[data-hub=reports] main #filters,.vSky .vSheet,.vSky body[data-hub=ifm] .panel,.vSky body[data-hub=source] .source-section,.vSky body[data-hub=stock] :is(.panel,.card,.kpi-card,.toolbar,.filters,.table-card),.vSky .vHelp,.vSky body[data-hub=reports] dialog#detail{
 background:var(--paper);border:1px solid #ffffffaf;border-radius:var(--r);box-shadow:var(--raised);backdrop-filter:blur(4px) saturate(1.09);color:var(--navyText)
}
.vSky body[data-hub=reports] main #filters{margin:0;padding:12px 16px;display:flex;flex:none;flex-wrap:wrap;align-items:end;gap:10px;z-index:10;position:relative;overflow:visible}
.vSky #filter-fields{display:contents}
.vSky #filters .search{flex:2 1 195px;display:flex;flex-direction:column;align-items:stretch;min-width:120px;gap:6px;max-width:none}
.vSky #filters .multi-filter:not([hidden]){display:flex;flex-direction:column;gap:6px;flex:1 1 105px;min-width:0;max-width:none;width:auto;position:relative}
.vSky #filters .multi-filter>span:first-child,.vSky #filters .search>span{display:block!important;font-size:13px;line-height:17px;font-weight:600;color:var(--dim);white-space:nowrap;text-overflow:ellipsis;overflow:hidden;position:static;width:auto;height:auto}
.vSky #filters .search input,.vSky #filters .multi-filter>.control,.vSky #filters>button#toggle-filters{
 display:flex;align-items:center;justify-content:space-between;flex:none;background:#ffffffe0;border:1px solid #7297b942;min-height:40px;height:40px;color:var(--navyText);min-width:0;width:100%;max-width:100%;font:400 14px/1.2 var(--fontV);padding:8px 10px;border-radius:10px;box-shadow:0 1px 2px #1d50700a
}
.vSky #filters .search input{background:#ffffffe0 url("data:image/svg+xml,%3Csvg viewBox='0 0 24 24' xmlns='http://www.w3.org/2000/svg' fill='none' stroke='%235a738a' stroke-width='2' stroke-linecap='round'%3E%3Ccircle cx='10' cy='10' r='7'/%3E%3Cpath d='M15 15l6 6'/%3E%3C/svg%3E") 11px center/16px no-repeat;padding-left:34px}
.vSky #filters .multi-filter>.control span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:left}
.vSky #filters .multi-filter>.control[data-active=true]{color:var(--berry);background:#fff1f5;border-color:#d75972a1;font-weight:600}
.vSky #filters .multi-options:not([hidden]){background:#f8fcfffa;box-shadow:var(--raised);border:1px solid white;border-radius:15px;z-index:30;max-height:min(48vh,390px);overflow:auto;padding:10px}
.vSky #filters .multi-options input[type=checkbox]{accent-color:var(--ruby)}
.vSky #filters .multi-options label{padding:6px 8px;font-size:14px}
.vSky #filters .mobile,.vSky #filters>button#toggle-filters{display:none!important}
.vSky .vGrid{flex:1 1 auto;display:grid;grid-template-columns:clamp(218px,22vw,292px) minmax(0,1fr);gap:14px;min-height:0;isolation:isolate}
.vSky #metrics.metrics{display:flex;flex-flow:column nowrap;justify-content:flex-start;align-items:stretch;gap:12px;padding:3px 5px 18px 3px;margin:-3px -3px 0;overflow:auto;scrollbar-width:thin;scrollbar-color:#25456242 transparent;min-width:0}
.vSky #metrics .metric{--card-ink:var(--navyText);flex:none;position:relative;display:flex;align-items:flex-start;flex-direction:column;text-align:left;gap:4px;min-width:0;min-height:136px;width:100%;padding:15px 16px 13px;white-space:normal;overflow:hidden;color:var(--card-ink);font-size:16px;line-height:1.2;border:1px solid #ffffffb8;border-radius:18px;box-shadow:var(--raised);background:var(--tile);backdrop-filter:blur(4px) saturate(1.09);transition:background .22s,transform .22s,border-color .22s}
.vSky #metrics .metric:hover{transform:translateY(-2px);border-color:#fff;background:var(--paper)}
.vSky #metrics .metric:before{display:none}
.vSky #metrics .metric[aria-pressed=true]{--card-ink:#981b34;background:linear-gradient(148deg,#fff9fbec,#ffe7edf5);border-color:#d01f3c99;box-shadow:inset 0 1px 1px #fff,0 4px 12px -5px #ce284539,0 9px 19px -9px #9e1a3b30}
.vSky #metrics button.metric>strong{font:700 27px/1.12 var(--fontV);color:var(--card-ink);letter-spacing:-.5px;text-decoration:none;order:1}
.vSky #metrics .metric>span{color:var(--card-ink);font-size:16px;font-weight:600;order:0;padding-right:18px}
.vSky #metrics .metric>.vIcon{position:absolute;right:16px;top:17px;color:var(--card-ink);opacity:.86}
.vSky #metrics .metric>small{color:var(--dim);font:400 13px/1.34 var(--fontV);order:2}
.vSky #metrics .metric>em{font:600 13px/1.2 var(--fontV);color:var(--card-ink);margin-top:auto;padding-top:4px;order:3;display:flex;align-items:center;gap:6px}
.vSky #metrics .metric>em svg{width:14px;height:14px}
.vSheet{display:flex;min-width:0;min-height:0;flex-direction:column;overflow:hidden}
.vSheet .vLead{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:12px 15px;flex:none;border-bottom:1px solid var(--lineV)}
.vLead>div{display:flex;align-items:center;gap:10px;min-width:0}
.vLead .vCaption{font:700 17px/1.1 var(--fontV);letter-spacing:-.015em;color:var(--navyText)}
.vCount{background:#ffffffb5;border:1px solid #ffffffcd;border-radius:30px;color:var(--dim);font:600 12px/1.3 var(--fontV);padding:3px 9px;white-space:nowrap}
.vSky .vModes{display:flex;border-radius:10px;background:#e5edf5cf;border:1px solid #698baa2b;gap:2px;padding:3px}
.vSky .vModes button{display:flex;align-items:center;gap:5px;white-space:nowrap;border-radius:8px;background:transparent;color:var(--dim);font:600 13px/1.1 var(--fontV);padding:6px 10px;border:0;cursor:pointer}
.vSky .vModes button[aria-pressed=true]{color:#fff;background:linear-gradient(145deg,#d82441,#af1a34);box-shadow:0 1px 3px #a6224145}
.vSky .vModes .vIcon{width:14px;height:14px}
.vSky body[data-hub=reports] .vSheet #table-scroll{margin:0;flex:1 1 0;min-height:0;max-height:none;border-radius:0;border:none;background:transparent;overflow:auto;scrollbar-gutter:auto;box-shadow:none}
.vSky #table-scroll #report-table{font-family:var(--fontV);font-size:13px;line-height:1.34;color:var(--navyText);background:transparent;min-width:1050px}
.vSky #table-scroll #report-table thead th{font-weight:600;background:#f3f8fe;color:var(--dim);font-size:12.5px;border:0;border-bottom:1px solid #cadaeb;padding:0;line-height:1.2}
.vSky #report-table thead th button{display:flex;align-items:center;justify-content:inherit;width:100%;min-height:42px;padding:7px 8px;font-size:12.5px;color:var(--dim);font-weight:600;white-space:normal;line-height:1.1}
.vSky #report-table thead [aria-sort] button{color:var(--berry);background:#ffedf294}
.vSky #report-table thead .amount button{justify-content:flex-end;text-align:right}
.vSky #report-table thead .center button{justify-content:center;text-align:center}
@media(min-width:821px) and (min-height:591px){
 html.vSky body[data-hub=reports] .app>main>.vGrid{flex:1 1 0!important;min-height:0!important;grid-template-rows:minmax(0,1fr)}
 html.vSky #metrics.metrics{min-height:0}
}
.vSky #report-table tbody tr:not(.alternate),.vSky #report-table tbody tr.alternate{background:#ffffff4a}
.vSky #report-table tbody tr.alternate{background:#ffffff80}
.vSky #report-table tbody tr:is(:hover,:focus-within){background:#fff6f9ee}
.vSky #report-table[data-report] tbody tr td[data-field]{border:0;border-bottom:1px solid var(--lineV);color:var(--navyText);font-size:13px;padding:12px 8px;line-height:1.35;background:transparent}
.vSky .vDense #report-table[data-report] tbody tr td[data-field]{padding:6px 8px;font-size:12.5px}
.vSky #report-table .record-link{font-size:inherit;color:var(--berry);font-weight:600;text-decoration:none;letter-spacing:0}
.vSky #report-table .record-link:hover{text-decoration:underline}
.vSky #report-table td .vChip{padding:3px 8px;line-height:1.2;border-radius:9px;background:#e3edff;color:#254c8d;display:inline-block;font-size:12px;font-weight:600}
.vChip[data-tone=ok]{background:#dcf7ec!important;color:#11674e!important}
.vChip[data-tone=alert]{background:#ffebf0!important;color:#ac1c3c!important}
.vChip[data-tone=wait]{background:#fff1d8!important;color:#855009!important}
.vSky .vFoot{display:flex;align-items:center;gap:12px;justify-content:space-between;padding:10px 16px;background:#ffffff78;border-top:1px solid var(--lineV);font:400 13px/1.3 var(--fontV);color:var(--dim)}
.vSky .vFoot img{width:89px;height:28px;object-fit:contain}
.vSky .vHelp,.vSky body[data-hub=reports] dialog#detail{max-height:88dvh;background:linear-gradient(154deg,#fffffff7,#eff8fffc);color:var(--navyText);padding:22px;width:min(94vw,540px);font:400 15px/1.42 var(--fontV)}
.vHelp h2{font-size:21px;margin:0 0 14px}.vHelp p{margin:10px 0}.vHelp form{text-align:right;margin:18px 0 0}
.vSky dialog::backdrop{background:#17365457}
.vSky #desk{background:linear-gradient(158deg,#fffffff7,#eef7fffa);border-radius:18px;border:1px solid white;box-shadow:var(--raised);backdrop-filter:blur(12px);color:var(--navyText);font-family:var(--fontV);--desk-blue:var(--berry)}
.vSky #desk .desk-head{background:linear-gradient(115deg,#d6ecff,#f6fbff);color:var(--navyText)}
.vSky #desk #deskToday{color:var(--dim)}
.vSky #desk #deskClose{background:#ffffffc9!important;border-color:var(--lineV)!important;color:var(--berry)}
.vSky #desk .desk-tabs button{background:transparent}
.vSky #desk .desk-tabs button[aria-pressed=true]{color:var(--berry)}
.vSky #desk .desk-tools{background:#e6f1fa91}
.vSky #desk :is(.desk-tools,.desk-head) :is(input,button,select){border-radius:10px}
html.vSky:has(dialog[open]),html.vSky.vLocked{overflow:hidden!important;overscroll-behavior:none}
html.vSky.vLocked body{overscroll-behavior:none}
.vSky body[data-hub=stock] :is(.btn,.control,select,input),.vSky body[data-hub=source] :is(.control,button),.vSky body[data-hub=ifm] :is(select,input,button){border-radius:10px}
.vSky body[data-hub=stock] :is(.btn.primary,.btn.dark),.vSky body[data-hub=ifm] .btn.primary{background:#fff;color:#10151b;border-color:#b7cadd}
.vSky body[data-hub=ifm] header #nav button.active{color:var(--berry);background:#fff0f4;border-radius:11px}
.vSky body[data-hub=stock] main .content,.vSky body[data-hub=ifm] main,.vSky body[data-hub=source] main{background:transparent}
.vSky body[data-hub=stock] #content>.page-head{background:var(--paper);box-shadow:var(--raised);backdrop-filter:blur(5px);border:1px solid #ffffffb8;padding:15px 17px;border-radius:18px}
.vSky body[data-hub=stock] #content>.page-head+ :is(p,.hint){border-radius:12px;background:#ffffffb3;border-left-color:var(--berry)}
.vSky body[data-hub=stock] #content>.page-head+ :is(p,.hint) a{color:var(--berry)}
.vSky body[data-hub=stock] :is(.kpi,.notice,.table-wrap,.table-shell),.vSky body[data-hub=ifm] :is(.kpi,.quickHead,.card){border-radius:14px;box-shadow:var(--raised);background:var(--paper);border:1px solid #ffffffba}
.vSky body.vTool :is(header,.topbar,.top-bar){background:#ffffffad!important;backdrop-filter:blur(8px);border-color:var(--lineV)}
.vSky body.vTool :is(main,#app,#root,#root>div:first-child,.shell,.wrap,.layout){background:transparent!important}
.vSky body.vTool :is(.card,.panel,.tool,.toolCard,.tile,.hero,.private,.boxCard,#chooser,.workspace,.step,.dropzone){border-radius:18px!important;background:var(--paper)!important;border:1px solid #ffffffaf!important;backdrop-filter:blur(6px);box-shadow:var(--raised)!important}
.vSky body.vTool :is(.primary,.btn-primary,button.mainBtn){background:white!important;border-color:#b7cadd!important;color:#10151b!important;border-radius:11px}
.vSky body.vTool :is(.panel,.card) :is(.panel,.card){box-shadow:none!important}
.vSky body.vTool header nav button.active,.vSky body.vTool .workspace-links button.active{background:#ffeff5!important;color:var(--berry)!important;border-color:#be2341!important}
.vSky body.vTool #root header .brand .logo{background:var(--ruby)!important}
.vSky body.vTool #root .title :is(.kicker,.eyebrow),.vSky body.vTool main .intro a{color:var(--berry)}
.vSky body.vTool .tools>a,.vSky body.vTool main>.work,.vSky body.vTool .sapWelcome,.vSky body.vTool #scanPanel>.intro{background:var(--paper);border:1px solid #ffffffaf;box-shadow:var(--raised);backdrop-filter:blur(4px);border-radius:18px;padding:16px}
.vSky body.vTool :is(button,input:not([type=checkbox]),select){border-radius:10px}
.vSky .vSheet #po-performance{margin:0 12px 8px;padding:6px 10px;max-width:none;text-align:left;border-radius:9px;font-size:13px;background:#fff9;color:var(--dim)}
@media(max-width:1120px){
 .vSky .vGrid{grid-template-columns:215px minmax(0,1fr);gap:10px}
 .vSky #table-scroll #report-table{min-width:0}
 .vSky #report-table tbody{background:transparent}
 .vSky #report-table[data-report] tbody tr:has(td[data-field]){margin:9px;border-radius:14px;background:#ffffff82;border:1px solid #ffffffc2;overflow:hidden}
 .vSky #report-table[data-report] tbody tr td[data-field]{padding:7px 10px}
 .vSky #report-table[data-report] tbody tr td[data-field]:before{color:var(--dim);font-size:11.5px;font-weight:600}
 .vSky #filters .multi-filter:not([hidden]){flex-basis:130px}
 .vSky .vMark{display:none}
 .vSky #filters #filter-fields .mobile{display:block!important;flex:1 1 115px;min-width:0;max-width:180px}
 .vSky #filters .mobile select,.vSky #filters #sort-direction{min-height:40px;height:40px;width:100%;max-width:100%;border-radius:10px;font-size:14px;background:#ffffffdf;border:1px solid #7297b942}
 .vSky .vDense #report-table[data-report] tbody tr td[data-field]{padding:4px 9px}
 .vSky body[data-contoh] #report-heading{display:flex;align-items:baseline;flex-wrap:wrap;column-gap:8px}
 .vSky body[data-contoh] #report-heading:after{content:"Data contoh";display:block;font:600 11px/1.35 var(--fontV);letter-spacing:0;color:var(--dim)}
 .vSky #filters .search input::placeholder{font-size:13px}
}
@media(max-width:820px),(max-height:590px){
 .vSky body[data-hub=reports] .app{height:auto;min-height:100dvh}
 .vSky .vGrid{display:flex;flex-direction:column}
 .vSky #metrics.metrics{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;overflow:visible;padding:0;margin:0}
 .vSky #metrics .metric{padding:12px;min-height:126px;gap:4px;border-radius:16px;height:100%}
 .vSky #metrics .metric>span{font-size:14px}.vSky #metrics button.metric>strong{font-size:23px}
 .vSky #metrics .metric>.vIcon{right:10px;top:12px;width:16px;height:16px}
 .vSky #metrics .metric>small,.vSky #metrics .metric>em{font-size:12px}
 .vSky #metrics .metric:last-child:nth-child(odd){grid-column:1/-1;min-height:100px}
 .vSky .vSheet{min-height:460px;height:74dvh;max-height:900px;scroll-margin-top:61px}
 .vSky body.hubMounted header.hubHeader>h1{padding-left:0!important;flex:1 1 auto!important;min-height:0!important;font-size:18px}
 .vSky body.hubMounted header.hubHeader{padding:8px 10px 8px 65px!important;gap:5px;min-height:61px!important}
 .vSky body.hubMounted header.hubHeader .metrics-line{margin:0;gap:5px;flex:none!important;width:auto!important;flex-wrap:nowrap!important}
 .vSky .vBar,.vSky .metrics-line{gap:5px}
 .vSky body .vAction{padding:8px 10px}
 .vSky .vHelp .vAction span{display:inline}
 .vSky header button.vAction span{display:none}
 .vSky body[data-hub=reports] main #filters{padding:11px;gap:9px}
 .vSky body[data-hub]{--gutter:10px}
 .vSky .app>main:not([hidden]):has(#report-table){gap:11px}
 .vSky .vLead{padding:10px 11px}
 .vSky .vModes button span{display:none}
 .vSky .vModes button{padding:7px 9px}
 .vSky .vLead>div{gap:5px}
 .vSky .vLead .vCaption{font-size:15px}
 .vSky body.hubMounted header.hubHeader .metrics-line #save-xlsx{font-size:12px;min-width:auto;padding:7px 10px}
}
@media(max-width:700px){
 .vSky #filters .search{flex:1 0 100%}
 .vSky #filters .multi-filter:not([hidden]){flex:1 0 41%}
 .vSky #filters #filter-fields .mobile{display:block!important;flex:1 1 41%;min-width:0;max-width:100%}
 .vSky #filters .mobile select,.vSky #filters #sort-direction{min-height:36px;height:36px;width:100%;max-width:100%;border-radius:10px;font-size:13px;background:#ffffffd9}
 .vSky body[data-hub=reports] main #filters .search>span{display:none!important}
 .vSky #filters:not([data-open=true]) #filter-fields{display:none!important}
 .vSky #filters[data-open=true] #filter-fields{display:contents!important}
 .vSky body #filters>button#toggle-filters,.vSky body #filters #reset{display:flex!important;justify-content:center;width:auto;flex:1 1 41%;font-weight:600;font-size:14px}
 .vSky body #filters #reset{order:1}
 .vSky body #filters #filter-fields>*{order:2}
 .vSky #filters>button#toggle-filters:after{content:"";width:6px;height:6px;border:solid currentColor;border-width:0 1px 1px 0;transform:rotate(45deg);margin:-3px 0 0 10px}
 .vSky #filters>button#toggle-filters[aria-expanded=true]:after{transform:rotate(225deg);margin-top:3px}
 .vSky #filters #filter-fields .multi-options:not([hidden]){position:fixed!important;top:16dvh!important;right:10px!important;left:10px!important;width:auto!important;max-height:58dvh!important;bottom:auto!important;z-index:100}
 .vSky body[data-hub=reports] main #filters:has(.multi-options:not([hidden])){backdrop-filter:none;background:#e6f5ff}
 .vSky .vFoot{font-size:12px;padding:8px 11px}
 .vSky .vFoot img{width:70px;height:22px}
 .vSky .vSheet #table-scroll{touch-action:pan-y pan-x}
 .vSky body[data-hub=ifm] header.hubHeader>div:first-child{padding-left:0}
}
@media(max-width:390px){
 .vSky body.vTool #promptBtn{font-size:0!important;gap:0;padding:7px}
 .vSky .metrics-line .vDesk{display:none}
 .vSky #metrics .metric>em{font-size:11.5px}
 .vSky #metrics .metric{padding:11px}
 .vSky .vCount{font-size:11px;padding:3px 6px}
 .vSky .vLead{gap:5px}
 .vSky .vModes button{padding:7px}
}
@media(prefers-reduced-motion:reduce){.vSky *{scroll-behavior:auto!important;transition:none!important;animation:none!important}}
}
@media print{.vBar,.vLead,.vFoot,.vAction,.vHelp,#metrics{display:none!important}.vGrid,.vSheet{display:block!important;overflow:visible!important;height:auto!important}}
/* 8875.7 · one shared rhythm for the report toolbar, tiles and ledger */
@font-face{font-family:Tenorite;src:url(/ui/tenorite.ttf) format("truetype");font-weight:400;font-style:normal;font-display:swap}
@media screen {
 html.vSky{--gapV:8px;--fontV:Tenorite,"Source Sans 3",system-ui,sans-serif;--r:13px;--rowV:clamp(12px,.91vw,14px)}
 html.vSky body,html.vSky body[data-hub]{--gutter:12px;font-variant-numeric:tabular-nums}
 .vSky body :is(th,td,.record-link,.kpi-label,.kpi-sub,.report-copy,.vChip,.metric,.vCaption,.vCount,.vFoot,.vAction){font-family:var(--fontV)!important}
 html.vSky body.hubMounted header.hubHeader{min-height:54px!important;padding:6px var(--gutter) 6px 64px!important;gap:8px}
 html.vSky body.hubMounted header.hubHeader>h1{font-size:18px;letter-spacing:0;line-height:1.1}
 .vSky body .vAction,.vSky body.hubMounted header.hubHeader .metrics-line #save-xlsx,.vSky body #filters #reset{min-height:33px;height:33px;padding:5px 10px;border-radius:9px;font-size:13px;line-height:1.15;gap:6px}
 .vSky .app>main:not([hidden]):has(#report-table){gap:var(--gapV);padding:0 var(--gutter) var(--gapV)}
 .vSky body[data-hub=reports] main #filters{padding:8px 10px;gap:7px 8px;align-items:end}
 .vSky #filters :is(.search,.multi-filter:not([hidden])){gap:3px}
 .vSky #filters .search>span,.vSky #filters .multi-filter>span:first-child{font-size:12px;line-height:15px}
 .vSky #filters .search input,.vSky #filters .multi-filter>.control,.vSky #filters>button#toggle-filters,.vSky #filters .mobile select,.vSky #filters #sort-direction{font-size:13px;line-height:1.2;min-height:33px;height:33px;padding-block:4px;border-radius:8px}
 .vSky #filters .multi-filter>.control{padding-inline:8px}
 html.vSky body[data-hub=reports] .app>main>.vGrid{display:grid;grid-template-columns:minmax(0,1fr);grid-template-rows:auto minmax(0,1fr);gap:var(--gapV);min-width:0}
 html.vSky #metrics.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(127px,100%),1fr));grid-auto-rows:1fr;gap:var(--gapV);margin:0;padding:0;overflow:visible;align-items:stretch;max-height:none}
 html.vSky #metrics button.metric{display:flex;flex-direction:column;align-items:flex-start;justify-content:space-between;gap:2px;min-height:60px;height:auto;margin:0;padding:8px 11px;border-radius:var(--r);line-height:1.12}
 html.vSky #metrics button.metric>span{padding-right:21px;font-size:13px;line-height:1.15;white-space:normal;overflow-wrap:anywhere}
 html.vSky #metrics button.metric>strong{margin:0;font-size:21px;line-height:1.05;letter-spacing:0}
 html.vSky #metrics button.metric>.vIcon{width:16px;height:16px;right:10px;top:9px}
 html.vSky #metrics button.metric>:is(small,em){position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden;white-space:nowrap;padding:0;margin:-1px}
 html.vSky #metrics button.metric[aria-pressed=true]{border-color:#ce435c;background:linear-gradient(125deg,#fffafbfa,#ffe5edeb);box-shadow:inset 0 1px 1px #fff,0 3px 8px #ac264423}
 html.vSky #metrics button.metric[aria-pressed=true]::after{content:"";position:absolute;right:13px;bottom:13px;width:9px;height:5px;border:solid var(--berry);border-width:0 0 2px 2px;transform:rotate(-45deg)}
 .vSky .vSheet .vLead{padding:5px 10px;gap:8px}
 .vSky .vLead .vCaption{font-size:15px;letter-spacing:0}
 .vSky .vLead .vCount{font-size:12px;padding:2px 7px}
 .vSky .vModes{padding:2px;border-radius:8px}
 .vSky .vModes button{padding:5px 8px;font-size:12px;border-radius:6px}
 .vSky .vSheet #po-performance{margin:0 10px 5px;padding:4px 8px;font-size:12px}
 .vSky .vFoot{padding:4px 10px;font-size:12px;line-height:1.2}
 .vSky .vFoot img{width:68px;height:20px}
 .vSky #report-table td .vChip{max-width:100%;padding:2px 5px;line-height:1.15;font-size:12px;white-space:normal;overflow-wrap:anywhere}
 .vSky #table-scroll #report-table{min-width:0;width:100%;font-variant-numeric:tabular-nums}
 .vSky #table-scroll #report-table thead th{height:auto;padding:0;vertical-align:middle}
 .vSky #table-scroll #report-table thead th button{min-height:33px;padding:5px 5px;font-size:clamp(12px,.87vw,13px);line-height:1.12;gap:2px;letter-spacing:0}
 .vSky #table-scroll #report-table thead th.text button{text-align:left;justify-content:flex-start}
 .vSky #table-scroll #report-table thead th.center button{text-align:center;justify-content:center}
 .vSky #table-scroll #report-table thead th.amount button{text-align:right;justify-content:flex-end}
 .vSky body[data-hub=stock] #content>.page-head,.vSky body[data-hub=source] .source-section,.vSky body[data-hub=ifm] .panel{padding:10px 12px;border-radius:var(--r)}
 .vSky body[data-hub=stock] .kpis{gap:var(--gapV);padding:var(--gapV) 0}
 .vSky body[data-hub=stock] :is(.kpi,.panel),.vSky body[data-hub=ifm] :is(.kpi,.card){padding:8px 10px;border-radius:var(--r);min-width:0}
 .vSky body[data-hub=stock] .kpi{display:flex;flex-direction:column;align-items:flex-start;gap:3px}
 .vSky body[data-hub=stock] .kpi-value{order:0;font-size:18px;overflow-wrap:anywhere}
 .vSky body[data-hub=stock] .kpi-top{order:-1}
 .vSky body[data-hub=stock] .kpi-label{font-size:13px;line-height:1.15}
 .vSky body[data-hub=stock] .kpi-sub{font-size:12px;line-height:1.15}
 .vSky body:is([data-hub=stock],[data-hub=ifm],[data-hub=source]) :is(th,td){font-size:var(--rowV);line-height:1.24;vertical-align:middle}
 .vSky body:is([data-hub=stock],[data-hub=ifm],[data-hub=source]) :is(th,td):not([colspan]){padding:5px 6px}
 .vSky body.vTool :is(.tools,.grid,.cards){gap:10px}
 .vSky body.vTool :is(.tools>a,main>.work,.sapWelcome,#scanPanel>.intro){padding:12px;border-radius:var(--r)}
 .vSky body.vTool :is(.card,.panel,.tool,.toolCard,.tile,.hero,.private,.boxCard,#chooser,.workspace,.step,.dropzone){border-radius:var(--r)!important}
}
@media screen and (min-width:1121px) {
 .vSky #table-scroll #report-table[data-report] tbody tr td[data-field]{font-size:clamp(13px,1vw,15px);line-height:1.23;vertical-align:middle;padding:8px 5px;white-space:normal;overflow-wrap:anywhere;letter-spacing:0;max-width:none}
 .vSky .vDense #table-scroll #report-table[data-report] tbody tr td[data-field]{padding:5px;font-size:var(--rowV)}
 .vSky #table-scroll #report-table tbody td.text{text-align:left}
 .vSky #table-scroll #report-table tbody td.amount{text-align:right}
 .vSky #table-scroll #report-table tbody td.center{text-align:center}
 .vSky #table-scroll #report-table tbody td .record-link{display:inline;white-space:normal;overflow-wrap:anywhere;max-width:100%;line-height:inherit}
 .vSky #table-scroll #report-table[data-report="2"] :is(thead th button,tbody tr td[data-field]){padding-inline:3px}
}
@media screen and (min-width:821px) and (max-width:1120px){
 html.vSky #metrics.metrics{grid-template-columns:repeat(auto-fit,minmax(112px,1fr))}
 html.vSky #metrics button.metric{padding:7px 9px;min-height:56px}
 .vSky #filters .multi-filter:not([hidden]){flex-basis:112px}
}
@media screen and (max-width:1120px){
 .vSky #report-table[data-report] tbody tr:has(td[data-field]){margin:6px;border-radius:10px;padding-block:3px}
 .vSky #table-scroll #report-table[data-report] tbody tr td[data-field]{font-size:13px;line-height:1.2;padding:6px 8px}
 .vSky .vDense #table-scroll #report-table[data-report] tbody tr td[data-field]{padding:4px 8px}
 .vSky #table-scroll #report-table[data-report] tbody tr td[data-field]:before{margin-bottom:1px;font-size:12px}
}
@media screen and (max-width:820px),screen and (max-height:590px){
 html.vSky body[data-hub=reports] .app>main>.vGrid{display:flex;flex-direction:column}
 html.vSky body.hubMounted header.hubHeader{padding:6px 9px 6px 57px!important;min-height:53px!important;gap:5px}
 html.vSky body.hubMounted header.hubHeader>h1{font-size:16px}
 .vSky .vSheet{min-height:390px;scroll-margin-top:55px}
}
@media screen and (max-width:820px){
 html.vSky{--gapV:6px}
 html.vSky body[data-hub]{--gutter:8px}
 html.vSky #metrics.metrics{grid-template-columns:repeat(3,minmax(0,1fr))}
 html.vSky #metrics button.metric{padding:7px 9px;min-height:55px}
 html.vSky #metrics button.metric:last-child:nth-child(odd){grid-column:auto;min-height:55px}
 html.vSky #metrics button.metric>strong{font-size:19px}
 .vSky body[data-hub=reports] main #filters{padding:8px;gap:6px}
 .vSky body #filters>button#toggle-filters,.vSky body #filters #reset,.vSky #filters .search input,.vSky #filters .multi-filter>.control,.vSky #filters .mobile select,.vSky #filters #sort-direction{min-height:38px;height:38px;font-size:14px}
 .vSky body header .vAction,.vSky body.hubMounted header.hubHeader .metrics-line #save-xlsx{padding:6px 8px;min-height:36px;height:36px;min-width:36px;font-size:12px}
 .vSky .vModes button{min-width:34px;min-height:30px;justify-content:center}
 .vSky .vSheet .vLead{padding:5px 8px}
 .vSky .vLead>div{gap:5px}
 .vSky .vLead .vCaption{font-size:14px}
 .vSky .vFoot img{width:54px}
}
@media screen and (max-width:530px){
 html.vSky #metrics.metrics{grid-template-columns:repeat(2,minmax(0,1fr))}
 html.vSky #metrics button.metric:last-child:nth-child(odd){grid-column:1/-1}
}
/* The caption inside an empty filter is its placeholder. */
@media screen{
 html.vSky #filters .multi-filter>span:first-child,html.vSky #filters .search>span{display:none!important}
 html.vSky #filters .multi-filter>.control span{min-width:0;max-width:100%;line-height:1.08}
 html.vSky #filters .multi-filter>.control:not([data-active=true]) span,html.vSky #filters .search input::placeholder{color:#465b73;opacity:1}
 html.vSky #filters .multi-filter>.control[data-active=true] span:before{content:attr(data-field);content:attr(data-field) / '';display:block;overflow:hidden;text-overflow:ellipsis;font-size:10.5px;font-weight:600;line-height:1;color:#91314b}
 html.vSky #filters .multi-filter>.control[data-active=true]{padding-block:2px}
 html.vSky #filters .multi-filter>.control:not([data-active=true]) span{white-space:normal;overflow-wrap:anywhere}
 html.vSky #filters .multi-filter>.control:not([data-active=true]){height:auto;align-self:stretch}
 html.vSky body[data-hub=reports] main #filters{align-items:center;padding-block:7px}
 .vSky #desk .desk-tools{padding-block:8px;align-items:center}
 .vSky #desk .desk-tools label.vInner{gap:0}
 .vSky #desk .desk-tools label.vInner :is(select,input){height:34px;min-width:0;box-sizing:border-box}
 .vSky #desk .desk-tools #deskPgr{width:119px;max-width:100%}
 .vSky #desk .desk-tools label.vInlineDate,.vSky form#df.vInlineFilters label.vInlineDate{display:flex;align-items:center;gap:4px;min-width:0;height:34px;border-radius:10px;background:white;border:1px solid #beccda;box-sizing:border-box;padding-inline:8px 3px}
 .vSky :is(#desk,form#df) label.vInlineDate:focus-within{outline:2px solid #1759b2}
 .vSky :is(#desk,form#df) label.vInlineDate .vDateLabel{color:#405774;font:600 12px/1.05 var(--fontV);flex:none}
 .vSky #desk .desk-tools label.vInlineDate input,.vSky form#df.vInlineFilters label.vInlineDate input.field{background:transparent;box-shadow:none;border:0;outline:0;min-width:0;flex:1 1 auto;font-size:13px;padding:2px;max-width:100%;height:100%;margin:0}
 .vSky form#df.vInlineFilters label.vInlineDate{height:39px}
 .vSky form#df.vInlineFilters label.vInlineDate:has(#sTh) .vDateLabel{max-width:74%}
 .vSky form#df.vInlineFilters .formgrid{grid-template-columns:repeat(auto-fit,minmax(min(184px,100%),1fr))}
 .vSky form#df.vInlineFilters select{min-width:0;max-width:100%;text-overflow:ellipsis}
 .vSky #desk .desk-tools .desk-query{min-width:135px}
}
@media screen and (max-width:900px){
 .vSky #desk .desk-tools{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:6px}
 .vSky #desk .desk-tools .desk-query{grid-column:1/-1;min-width:0}
 .vSky #desk .desk-tools #deskPgr{width:100%}
 .vSky #desk .desk-tools #deskReset{grid-column:2;grid-row:2;height:34px}
}
@media screen and (max-width:465px){
 .vSky #desk .desk-tools label.vInlineDate{grid-column:1/-1}
}
@media screen{
 .vSky body[data-hub=ifm] #main .vTicketFilters{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0;padding:8px;align-items:center}
 .vSky body[data-hub=ifm] #main .vTicketFilters select{flex:1 1 118px;min-width:0;max-width:100%;text-overflow:ellipsis}
 .vSky body[data-hub=ifm] #main .vTicketFilters :is(button,select){min-height:34px;font-size:13px;padding:5px 8px;line-height:1.2}
 .vSky body[data-hub=ifm] #main .vTicketFilters .vFiltered{color:#9e233e;background:#fff2f5;border-color:#d9879a}
}
@media screen and (max-width:790px){
 .vSky body[data-hub=ifm] #main .vTicketFilters{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
 .vSky body[data-hub=ifm] #main .vTicketFilters :is(button,select){width:100%;min-height:38px}
 .vSky body[data-hub=ifm] #main .vTicketFilters #reset:last-child:nth-child(7){grid-column:1/-1}
}
@media screen and (max-width:475px){
 .vSky body[data-hub=ifm] #main .vTicketFilters{grid-template-columns:repeat(2,minmax(0,1fr))}
}
''',
'/fitur/tampilan/tema.js':r'''/* Presentasi saja. Tetap gunakan kontrol, aksi, kueri dan perhitungan bawaan Dash. */
;(()=>{
'use strict'
const $=(s,root=document)=>root.querySelector(s), all=(s,r=document)=>Array.from(r.querySelectorAll(s))
const doc=document.documentElement,body=document.body
if(!body||doc.classList.contains('vSky'))return
const make=(tag,cl='',text='')=>{let n=document.createElement(tag);n.className=cl;n.textContent=text;return n}
const mobile=()=>matchMedia('(max-width:820px),(max-height:590px)').matches
const icon=(name)=>{
 const d={search:'M17 10a7 7 0 1 0-14 0 7 7 0 0 0 14 0m-2 5 6 6',help:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M9 9a3 3 0 1 1 4.7 2.5c-1.5.9-1.7 1.4-1.7 2.3M12 17h.01',table:'M3 4h18v16H3zM3 10h18M3 15h18M10 4v16',file:'M5 3h9l5 5v13H5zM14 3v6h5M9 13h6m-6 4h4',box:'M3 7l9-5 9 5v10l-9 5-9-5zM3 7l9 5 9-5m-9 5v10M7.5 4.5l9 5',clock:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 6v6l4 2',chev:'M4 12h16m-6-6 6 6-6 6',check:'M4 13l5 5L20 6',slim:'M4 5h16M4 10h16M4 15h16M4 20h16',wide:'M4 5h16v4H4zM4 15h16v4H4z',reset:'M4 4v6h6M5 9a8 8 0 1 1 0 7',spark:'M4 20V4h16v16H4zM8 8h8m-8 4h8m-8 4h4'}
 const svg=document.createElementNS('http://www.w3.org/2000/svg','svg'),p=document.createElementNS(svg.namespaceURI,'path')
 svg.setAttribute('viewBox','0 0 24 24');svg.setAttribute('class','vIcon');svg.setAttribute('aria-hidden','true');p.setAttribute('d',d[name]||d.table);svg.append(p);return svg
}
const action=(name,label,fn,cl='vAction')=>{const b=make('button',cl);b.type='button';b.title=label;b.setAttribute('aria-label',label);b.append(icon(name),make('span','',label));b.onclick=fn;return b}
const media=filename=>window.vPreviewMedia?.[filename]||'/fitur/tampilan/media/'+filename
const showGuide=(title,paras,url)=>{
 const d=make('dialog','vHelp');d.setAttribute('aria-label',title);d.append(make('h2','',title))
 for(const p of paras)d.append(make('p','',p))
 const f=make('form');f.method='dialog'
 if(url){const a=make('a','vAction','Buka di Dash ↗');a.href=url;a.target='_blank';a.rel='noopener noreferrer';f.append(a,document.createTextNode(' '))}
 f.append(make('button','vAction','Tutup'));d.append(f);body.append(d);d.addEventListener('close',()=>d.remove(),{once:true});d.showModal()
}
const shadow=$('dash-8875-menu')?.shadowRoot,scope=shadow||document,panel=$('#hubMenu',scope),orb=$('#hubLauncher',scope)
if(!panel||!orb)return
doc.classList.add('vSky')
if(shadow){let link=make('link');link.rel='stylesheet';link.href='/fitur/tampilan/menu.css';shadow.append(link);body.classList.add('vTool')}
const guide=()=>showGuide('Panduan menu',['Klik logo SiCepat untuk membuka navigasi. Pilih salah satu tab berwarna di kiri. Klik halaman di submenu kanan. Tanda centang menunjukkan halaman saat ini. Geser logo untuk memindahkan menu. Saat ditutup, logo kembali ke kiri atas. Tekan Escape untuk kembali.',...(body.dataset.hub==='reports'?['Ketik kata kunci atau pilih filter. Klik salah satu ringkasan untuk melihat baris terkait. Klik lagi untuk melepas pilihan.','Klik nomor pada kolom pertama untuk membuka detail. Judul kolom mengubah urutan. XLSX mengunduh seluruh hasil filter.']:[]),...(body.hasAttribute('data-contoh')?['Pratinjau menggunakan data contoh. Tidak ada sambungan ke data kerja.']:[])])
orb.classList.add('vOrb');orb.title='Buka menu SiCepat · Geser untuk memindahkan'
const logo=$('img',orb);logo.src=media('red.png');logo.alt=''
panel.classList.add('vDrawer')
const title=$('.hubTitle',panel),close=$('#hubClose',panel),list=$('.hubList',panel)
close.replaceChildren(logo.cloneNode(true));title.replaceChildren(close)
const groups=all('section',list)
if(body.dataset.hub==='ifm'&&$('#nav')){
 const syncTab=()=>{
  const view=$('#nav [data-view].active')?.dataset.view
  if(!view)return
  for(const a of all('a[data-hub-i="2"]',panel)){
   if(a.dataset.hubId===view)a.setAttribute('aria-current','page')
   else a.removeAttribute('aria-current')
  }
 }
 new MutationObserver(syncTab).observe($('#nav'),{childList:true,subtree:true,attributes:true,attributeFilter:['class']})
 window.addEventListener('hashchange',syncTab)
 syncTab()
}
let current=groups.find(g=>$('a[aria-current]',g))||groups[0]
let timer=0,done=0,manual=false
// Keep the native navigation handler for all links, including new-tab preferences.
let drag=null, moved=false
close.title='Tutup menu · Geser untuk memindahkan'
close.draggable=false
for(const image of all('img',close))image.draggable=false
function resetMenu(){
 drag=null
 panel.style.removeProperty('--menuX')
 panel.style.removeProperty('--menuY')
 orb.style.removeProperty('left')
 orb.style.removeProperty('top')
}
resetMenu()
window.addEventListener('resize',resetMenu)
close.addEventListener('pointerdown',e=>{
 if(!e.isPrimary||e.button!==0)return
 moved=false
 const rect=panel.getBoundingClientRect()
 drag={x:e.clientX-rect.left,y:e.clientY-rect.top,l:rect.left,t:rect.top,id:e.pointerId}
 close.setPointerCapture(e.pointerId)
})
close.addEventListener('pointermove',e=>{
 if(!drag||e.pointerId!==drag.id)return
 const x=e.clientX-drag.x, y=e.clientY-drag.y
 if(!moved&&Math.hypot(x-drag.l,y-drag.t)<7)return
 moved=true
 panel.style.setProperty('--menuX',Math.max(0,Math.min(innerWidth-panel.offsetWidth,x))+'px')
 panel.style.setProperty('--menuY',Math.max(0,Math.min(innerHeight- Math.min(300,innerHeight),y))+'px')
})
for(const ev of ['lostpointercapture','pointerup','pointercancel'])close.addEventListener(ev,()=>{drag=null;activity()})
close.addEventListener('click',e=>{if(moved&&e.detail){e.stopPropagation();e.preventDefault()}moved=false},true)

// One vertical tablist, with the original links in their own panels.
panel.setAttribute('aria-label','Menu Dash')
const rail=make('div','vRail'),tablist=make('div','vTabs')
tablist.setAttribute('role','tablist')
tablist.setAttribute('aria-label','Menu utama')
tablist.setAttribute('aria-orientation','vertical')
const cap=txt=>{const s=make('div','vLabel',txt);s.setAttribute('aria-hidden','true');return s}
rail.append(cap('Menu utama'),tablist);list.prepend(rail)
const tabs=[]
function cascade(){
 const links=all('section.vOn>a',list)
 for(const set of [tabs,links])set.forEach((n,i)=>{
  n.style.setProperty('--delay',i*23+'ms')
  n.style.setProperty('--reverse',(set.length-i-1)*18+'ms')
 })
}
function choose(group){
 groups.forEach((g,i)=>{
  const on=g===group,b=tabs[i]
  g.hidden=!on;g.classList.toggle('vOn',on)
  b.setAttribute('aria-selected',String(on));b.tabIndex=on?0:-1
 })
 group.scrollTop=0
 cascade()
}
groups.forEach((g,i)=>{
 const h=$('h2',g),name=h.firstChild.textContent.trim(),more=$('a',h)
 if(more){more.replaceChildren(icon('table'),document.createTextNode('Lihat semua alat'));g.append(more)}
 const b=action(({Procurement:'file','Control Stock':'box',IFM:'table'})[name]||'spark',name,e=>{e.stopPropagation();choose(g);activity()},'vGroup')
 b.id=h.id||'vCategory'+i;g.id='vTabPanel'+i
 b.setAttribute('role','tab');b.setAttribute('aria-controls',g.id)
 b.dataset.module=g.dataset.module=({'Procurement':'procurement','Control Stock':'stock',IFM:'ifm'})[name]||'tools'
 g.setAttribute('role','tabpanel');g.setAttribute('aria-labelledby',b.id)
 h.replaceWith(cap('Submenu'))
 tabs.push(b);tablist.append(b)
})
tablist.addEventListener('keydown',e=>{
 const i=tabs.indexOf(e.target)
 if(i<0||e.altKey||e.metaKey||e.ctrlKey)return
 const n=tabs.length,idx={ArrowUp:(i+n-1)%n,ArrowDown:(i+1)%n,Home:0,End:n-1}[e.key]
 if(idx!==undefined){e.preventDefault();choose(groups[idx]);tabs[idx].focus()}
 else if(e.key==='ArrowRight'){e.preventDefault();$('a',groups[i])?.focus()}
})
list.addEventListener('keydown',e=>{
 if(e.key==='ArrowLeft'&&!e.altKey&&!e.metaKey&&!e.ctrlKey&&e.target.closest('a')){
  e.preventDefault();tabs[groups.indexOf(e.target.closest('section'))]?.focus()
 }
})
choose(current)
function activity(){
 clearTimeout(timer);clearTimeout(done);panel.classList.remove('vExit')
 if(!panel.open||manual||drag)return
 timer=setTimeout(()=>{panel.classList.add('vExit');done=setTimeout(()=>{if(panel.open)panel.close()},matchMedia('(prefers-reduced-motion:reduce)').matches?0:425)},15000)
}
for(const ev of ['pointermove','pointerdown','wheel','touchstart','click'])panel.addEventListener(ev,activity,{passive:true})
panel.addEventListener('keydown',()=>{manual=true;activity()},true)
// Reserve the existing scrollbar only where one was already visible.
orb.addEventListener('click',()=>{
 const reserve=innerWidth>doc.clientWidth&&doc.scrollHeight>doc.clientHeight
 if(reserve)doc.classList.add('vKeepGutter')
 requestAnimationFrame(()=>{if(!panel.open)doc.classList.remove('vKeepGutter')})
},true)
orb.addEventListener('click',e=>{
 if(!panel.open)return
 manual=e.detail===0;let sel=groups.find(g=>$('a[aria-current]',g))||current
 resetMenu()
 choose(sel);list.scrollTop=0;rail.scrollTop=0
 const link=$('a[aria-current]',sel)
 if(link&&link.getBoundingClientRect().bottom>sel.getBoundingClientRect().bottom)
  link.scrollIntoView({block:'nearest'})
 doc.classList.add('vLocked');activity()
})
panel.addEventListener('close',()=>{resetMenu();doc.classList.remove('vLocked','vKeepGutter');clearTimeout(timer);clearTimeout(done);panel.classList.remove('vExit')})
const head=$('header.hubHeader')
if(head&&body.dataset.hub!=='ifm'){
 const bar=$('.metrics-line',head)||head.appendChild(make('div','vBar'))
 const first=bar.firstChild
 if(body.hasAttribute('data-contoh'))bar.insertBefore(make('span','vMark','Data contoh'),first)
 if($('.desk-start'))bar.insertBefore(action('search','Pusat kerja',()=>$('.desk-start').click(),'vAction vDesk'),first)
 bar.insertBefore(action('help','Panduan menu',guide),first)
}
// Keep native inputs and accessible names. Only collapse the external filter labels.
function inlineFilters(root){
 const one=id=>root.id===id?root:root.querySelector('#'+id)
 const desk=one('deskQuery'),df=one('df')
 if(desk&&!desk.closest('.vInner')){
  const modal=desk.closest('#desk')
  if(modal){
   for(const f of all('.desk-tools label',modal)){
    const input=$('input,select',f)
    if(!input)continue
    const label=f.firstChild
    if(!label||label.nodeType!==3)continue
    const txt=label.textContent.trim()
    input.setAttribute('aria-label',txt)
    f.classList.add('vInner')
    if(input.type==='date'){
     const hint=make('span','vDateLabel',input.id==='deskFrom'?'Dari':'Sampai')
     hint.setAttribute('aria-hidden','true');label.replaceWith(hint);f.classList.add('vInlineDate')
    }else if(input.id==='deskQuery'){
     input.placeholder='Cari PR, PO, GR, barang, atau vendor'
     label.remove()
    }else if(input.id==='deskPgr'){
     label.remove()
     const pgr=()=>{for(const opt of input.options){
      if(!opt.hasAttribute('value'))continue
      const hint=opt.value?'PGR · '+opt.value:'PGR'
      if(opt.textContent!==hint)opt.textContent=hint
     }}
     new MutationObserver(pgr).observe(input,{childList:true});pgr()
    }
   }
  }
 }
 if(df&&df.matches('form#df')&&$('#sCat',df)&&!df.classList.contains('vInlineFilters')){
  df.classList.add('vInlineFilters')
  for(const f of all('label.control',df)){
   const input=$('input,select',f),label=f.firstChild
   if(!input||!label||label.nodeType!==3)continue
   input.setAttribute('aria-label',label.textContent.trim())
   if(input.matches('#sCat,#sName')){
    label.remove()
    const name=input.id==='sCat'?'Kategori':'Pemasok'
    for(const opt of input.options){
     if(opt.hasAttribute('value'))opt.label=opt.value?name+' · '+opt.textContent:name
    }
   }else if(input.matches('#sfrom,#sto,#sTh')){
    const hint=make('span','vDateLabel',({sfrom:'Dari',sto:'Sampai',sTh:'Ambang selisih minimum (%)'})[input.id])
    hint.setAttribute('aria-hidden','true');label.replaceWith(hint);f.classList.add('vInlineDate')
   }
  }
 }
}
inlineFilters(body)
if(body.dataset.hub==='reports'||body.dataset.hub==='stock'||body.dataset.hub==='source'){
 const deskWatch=new MutationObserver(ms=>{for(const m of ms)for(const n of m.addedNodes)if(n.nodeType===1&&n.id==='desk'){inlineFilters(n);deskWatch.disconnect();return}})
 if(!$('#deskQuery'))deskWatch.observe(body,{childList:true})
}
if(body.classList.contains('vTool')&&location.pathname.startsWith('/fitur/nalar/')){
 new MutationObserver(ms=>{for(const m of ms)for(const n of m.addedNodes)if(n.nodeType===1&&(n.id==='df'||n.querySelector('form#df')))inlineFilters(n)}).observe(body,{subtree:true,childList:true})
}
if(body.dataset.hub==='ifm'){
 const root=$('main')
 const fields={filter:'Status',category:'Kategori',vendorFilter:'Vendor',docFilter:'PR dan PO',ageFilter:'Umur tiket',reviewStatus:'Tindak lanjut'}
 const refresh=()=>{
  const q=$('#search input[name=q]',root),row=$('#filter',root)?.closest('.filters')
  if(!q||!row||row.classList.contains('vTicketFilters'))return
  q.placeholder='Cari tiket, vendor, PR, PO';q.setAttribute('aria-label',q.placeholder)
  row.classList.add('vTicketFilters')
  const reset=$('#reset',row)
  for(const [id,label] of Object.entries(fields)){
   const sel=$('#'+id,root)
   if(!sel)continue
   const old=sel.closest('.filters')
   if(old!==row){row.append(sel);if(old&&!old.childElementCount)old.remove()}
   const opt=sel.selectedOptions[0]
   if(!opt)continue
   const empty=opt.value===''||opt.value==='all'
   opt.label=empty?label:label+' · '+opt.textContent
   sel.title=opt.label;sel.classList.toggle('vFiltered',!empty)
  }
  if(reset)row.append(reset)
 }
 if(root){refresh();new MutationObserver(refresh).observe(root,{childList:true})}
}
if(body.dataset.hub==='stock'){
 const content=$('#content')
 const stockFields=()=>{
  for(const id of ['stockSearch','masterSearch','procSearch','stockFilter','usageSelect']){
   const el=$('#'+id)
   if(!el||el.hasAttribute('aria-label'))continue
   el.setAttribute('aria-label',el.placeholder||(id==='stockFilter'?'Status material':'Material'))
   if(id==='stockFilter'){const all=$('option[value=all]',el);if(all)all.label='Status material'}
  }
 }
 if(content){stockFields();new MutationObserver(stockFields).observe(content,{childList:true})}
}
if(body.classList.contains('vTool')&&location.pathname.startsWith('/fitur/salin/')){
 const words=$('input[type=search]#query')
 if(words)words.placeholder='Cari kata atau klausul'
}
if(body.dataset.hub!=='reports')return
const viewport=$('#table-scroll'),metrics=$('#metrics'),filters=$('#filters')
if(!metrics||!viewport||!filters)return
const reset=$('#reset');reset.replaceChildren(icon('reset'),document.createTextNode('Reset filter'));filters.append(reset)
$('#query').placeholder='Cari nomor atau barang'
$('#query').setAttribute('aria-label','Pencarian nomor atau barang')
for(const m of all('.multi-filter',filters)){
 const launch=$('.control',m),box=$('.multi-options',m)
 const caption=$('span',launch),label=$('span[id$="-title"]',m)
 const syncName=()=>{
  const title=label.textContent.trim()
  caption.dataset.field=title
  // The report script already restores this caption when a selection is cleared.
  if(launch.dataset.active!=='true'&&caption.textContent!==title)caption.textContent=title
 }
 new MutationObserver(syncName).observe(label,{childList:true,characterData:true,subtree:true})
 syncName()
 launch.addEventListener('click',()=>{if(innerWidth<=700||box.hidden)return
 const rect=m.getBoundingClientRect()
 box.style.left='auto';box.style.right='auto'
 if(rect.left+box.offsetWidth>innerWidth-15){box.style.right='0'}else box.style.left='0'
 })
}
const grid=make('div','vGrid'),sheet=make('section','vSheet'),lead=make('div','vLead'),meta=make('div'),heading=make('strong','vCaption'),count=make('span','vCount'),modes=make('div','vModes')
count.setAttribute('aria-live','polite')
meta.append(heading,count);lead.append(meta,modes)
const compact=(yes)=>{sheet.classList.toggle('vDense',yes);[...modes.children].forEach((b,i)=>b.setAttribute('aria-pressed',String(Boolean(i)===yes)));window.dispatchEvent(new Event('resize'))}
modes.append(action('wide','Normal',()=>compact(false),''),action('slim','Ringkas',()=>compact(true),''))
sheet.classList.add('vDense');modes.firstChild.setAttribute('aria-pressed','false');modes.lastChild.setAttribute('aria-pressed','true')
viewport.before(grid);grid.append(metrics,sheet)
const foot=make('div','vFoot'),wordmark=make('img');wordmark.src=media('brand.png');wordmark.alt='SiCepat Ekspres'
foot.append(make('span','','Klik nomor pada kolom pertama untuk melihat detail.'),wordmark)
sheet.append(lead,$('#po-performance'),viewport,foot)
const notes={'Baris hasil filter':'Semua posisi yang sesuai dengan filter.','PR unik':'Satu baris untuk setiap nomor PR.','PO unik':'Satu baris untuk setiap nomor PO.','GR aktif':'Penerimaan dengan dokumen material.','Tanpa GR neto':'Penerimaan belum tercatat.','Periksa GR':'Penerimaan yang perlu diverifikasi.','Belum Kirim':'Posisi pesanan yang masih menunggu pengiriman.','Belum Tagih':'Barang terkirim dengan tagihan tersisa.','Item bersisa tagihan':'Posisi dengan sisa tagihan positif.','PO dengan sisa tagihan':'Nomor PO unik dengan sisa tagihan.'}
function cards(){
 let selected=$('[aria-pressed=true]',metrics)
 heading.textContent=selected?.dataset.metric==='Baris hasil filter'?'Rincian '+($('#report-heading').textContent.split(' Dashboard')[0]):selected?.dataset.metric||'Rincian'
 count.textContent=($('strong',selected||metrics)?.textContent||'0')+' baris'
 for(const b of [...metrics.children]){
  if($('small',b))continue
  const key=b.dataset.metric,active=b===selected
  let desc=notes[key]||({'GR tepat waktu':'Penerimaan sesuai jadwal.','GR terlambat':'Penerimaan melewati jadwal.','PO terlambat':'Nomor PO unik dengan penerimaan terlambat.'})[key]||('Hasil filter untuk '+key.toLowerCase()+'.')
  b.title=desc+' '+(active?'Rincian aktif':'Klik untuk rincian')
  const c=make('em','',active?'Rincian aktif':'Klik untuk rincian')
  c.append(icon(active?'check':'chev'));b.append(icon(key.includes('PR')?'file':key.includes('PO')?'box':/GR|kirim/i.test(key)?'clock':'table'),make('small','',desc),c)
 }
}
new MutationObserver(cards).observe(metrics,{childList:true});cards()
metrics.addEventListener('click',e=>{if(e.target.closest('.metric')&&mobile())sheet.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'})},true)
function tags(rows){
 for(const tr of rows)if(tr.nodeType===1)for(const el of all('td[data-field="Tahapan Status"],td[data-field="SLA PO"],td[data-field="SLA Barang"],td[data-field="Status Tagihan"]',tr)){
  const value=el.textContent.trim()
  if(!value||el.children.length)continue
  const tag=make('span','vChip',value)
  tag.dataset.tone=/belum|proses|menunggu|review|perlu/i.test(value)?'wait':/terlambat|ditolak|batal/i.test(value)?'alert':/selesai|terbit|on time|sudah|disetujui/i.test(value)?'ok':'info'
  el.replaceChildren(tag)
 }
}
new MutationObserver(ms=>ms.forEach(m=>tags(m.addedNodes))).observe($('#body'),{childList:true});tags($('#body').children)
if(window.vPreviewMedia){
 document.addEventListener('click',e=>{
  const a=e.target.closest('a[href]');if(!a)return
  const href=a.getAttribute('href')
  if(href.startsWith('/#')){e.preventDefault();location.hash=href.slice(1);return}
  if(href.startsWith('/')){e.preventDefault();showGuide(a.textContent.trim(),['Berkas mandiri ini memuat lima laporan Procurement dengan data contoh. Halaman lain tersedia pada versi lokal lengkap.','Tautan berikut membuka sistem asli di tab lain dan memerlukan akses Dash.'],'https://dash.eprocsicepat4.workers.dev'+href)}
 },true)
}
})()
''',
}
def run():
 src=(root/'dist-8875-7/worker.js').read_text(encoding='utf8')
 check(sha(src.encode())==baseline,'Verify source of 8875.7 before updating')
 table,blobs=decode_tools(src)
 dst=once(src,"const releaseId='8875.7'","const releaseId='8875.8'")
 dst=once(dst,'// End 8875.7','// End 8875.8')
 for name,code in changes.items():
  _,idx,gz=table[name]
  check(gz and sum(row[1]==idx for row in table.values())==1,name)
  dst=once(dst,fn(blobs[idx]),fn(gzip.compress(code.encode(),compresslevel=9,mtime=0)))
 check(sha(dst.encode())==expected,'Build mismatch')
 tbl,new=decode_tools(dst)
 check(table==tbl,'Manifest differs')
 hashes={k:sha(body(k,tbl,new)) for k in tbl}
 for k in tbl:check(hashes[k]==sha(changes[k].encode() if k in changes else body(k,table,blobs)),k)
 out=root/'dist-8875-8';out.mkdir(exist_ok=True)
 (out/'worker.js').write_bytes(dst.encode())
 (out/'hashes.json').write_bytes((json.dumps(hashes,indent=2)+'\n').encode())
 print(expected,len(dst.encode()),'bytes')
if __name__=='__main__': run()
