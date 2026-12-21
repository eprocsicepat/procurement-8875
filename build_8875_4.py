"""Build Dash 8875.4 from the private 8875.3 worker.js, commit c046f97.

Run python build_8875_4.py with Python 3.12.14 (zlib) in the checkout.
Use dist/worker.js only if the final digest matches. Never deploy the
8875.3 base file by itself. No network, secrets or database required.
"""
from pathlib import Path
import gzip,json,base64,hashlib,re
root = Path(__file__).resolve().parent
w = (root / 'worker.js').read_text(encoding='utf-8')
if hashlib.sha256(w.encode()).hexdigest() == 'a51f40c8b4d76172eb88d0583ccee7f48d765018f7d86686765822ef01c3136e':
    print('worker.js already matches release 8875.4')
    raise SystemExit(0)
assets=json.loads(w.splitlines()[2][len('const assets='):-1])
nav=assets['/ui/nav.js'][1]

toolFiles=json.loads(w.split('const toolFiles=')[1].split(';\nconst toolBytes=')[0])
blocks=w.split('const toolBytes=[\n')[1].split('\n];\n// End')[0].split('},\nfunction(){return [\n')
def data(k):
 m,i,g=toolFiles[k]
 b=base64.b64decode(''.join(re.findall(r'"([a-zA-Z0-9+/=]+)"',blocks[i])))
 return gzip.decompress(b) if g else b

assert hashlib.sha256(w.encode()).hexdigest()=='0746b6654bd6109d82805081ada1c9006d181d298e5e5ab9f0af0d485f893d3d'
def once(t,a,b):
 assert t.count(a)==1, a[:80]
 return t.replace(a,b)
def span(s,a,b):return s[s.index(a):s.index(b,s.index(a)+len(a))]
files = {
 'menu-shell.css': r''':host{all:initial;--accentHub:#d91d3d;font:14px/1.3 Tenorite,system-ui,sans-serif;color:#172338;letter-spacing:normal;color-scheme:light}
*,*::before,*::after{box-sizing:border-box}
#hubMenu .hubExtras>a[aria-current],#hubMenu .hubExtras h2 a[aria-current]{background:#bc1938;color:white}
#hubMenu .hubExtras>a[aria-current] svg{color:inherit}
#hubMenu a:focus-visible,#hubMenu button:focus-visible,#hubLauncher:focus-visible{outline:2px solid #b9193b;outline-offset:1px}
#hubMenu .hubPref{flex:none;display:flex;align-items:center;gap:8px;border-top:1px solid #e5edf3;padding:11px 20px;color:#445165;cursor:pointer;font:600 13px/1.3 Tenorite,system-ui,sans-serif}
#hubMenu .hubPref input{cursor:pointer;width:16px;height:16px;accent-color:#bd1937;margin:0}
#hubMenu .hubTitle{font-size:16px}
#hubMenu .hubList a{font-size:13px}
#hubMenu .hubExtras h2 a{font-size:12px}
#hubMenu .hubList a svg{flex:none}
@media(max-width:760px){
 #hubLauncher{width:46px;height:46px;top:6px;left:8px;font-size:12px}
 #hubLauncher img{width:24px;height:24px}
 #hubMenu .hubList .hubExtras{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(min-width:560px) and (max-width:759px) and (max-height:560px){
 #hubMenu .hubList .hubExtras{grid-template-columns:repeat(4,minmax(0,1fr))}
}
@media(max-height:430px){#hubMenu .hubPref{padding:6px 15px}}
@media print{#hubMenu,#hubLauncher,:host{display:none!important}}
''',
 'portable-menu.js': r''';(()=>{
 'use strict'
 if(document.querySelector('dash-8875-menu'))return
 const host=document.createElement('dash-8875-menu')
 host.style.cssText='position:fixed;inset:0 auto auto 0;z-index:130;width:0;height:0'
 const root=host.attachShadow({mode:'open'})
 const styles=document.createElement('style')
 styles.textContent=/*MENU_CSS*/
 root.append(styles)
 /*BASE_GLYPHS_AND_GROUPS*/
 /*BASE_DIALOG*/
 const pref=document.createElement('label')
 pref.className='hubPref'
 pref.innerHTML='<input type="checkbox"> Buka di tab baru'
 const tab=pref.querySelector('input')
 panel.append(pref)
 root.append(launcher,panel)
 document.body.append(host)
 const links=Array.from(panel.querySelectorAll('a'))
 const isHere=a=>a.pathname===location.pathname && (!a.hash || a.hash===location.hash)
 function mark(){
  for(const a of links){
   if(isHere(a)){
    a.setAttribute('aria-current','page')
    a.removeAttribute('target')
   }else{
    a.removeAttribute('aria-current')
    if(tab.checked){a.target='_blank';a.rel='noopener noreferrer'}
    else a.removeAttribute('target')
   }
  }
 }
 function protect(){
  if(!tab.checked){tab.checked=true;mark()}
 }
 for(const event of ['input','change','paste','drop']){
  document.addEventListener(event,e=>{
   if(e.composedPath().includes(host)||!(e.target instanceof Element))return
   if(event==='input'&&!e.target.matches('input,textarea,select,[contenteditable]'))return
   protect()
  },true)
 }
 document.addEventListener('click',e=>{
  const btn=e.target.closest?.('button')
  if(btn&&/coba (?:data )?contoh|baca semua|baca area/i.test(btn.textContent))protect()
 },true)
 tab.addEventListener('change',mark)
 mark()
 /*BASE_DRAG*/
 panel.addEventListener('click',e=>{
  const a=e.target.closest('a')
  if(a&&isHere(a))e.preventDefault()
  if(a||e.target.closest('#hubClose')||e.target===panel)panel.close()
 })
 panel.addEventListener('keydown',e=>e.stopPropagation())
})()
''',
 'space-menu.css': r'''@media screen{
 body>header>.bar.wrap,body>header>.width,body>header>.shell.nav,#root header>.wrap.nav,body>header>.nav.shell,#root header .nav{box-sizing:border-box}
 body>header>.bar.wrap{padding-left:clamp(0px,calc(78px - max(4.5vw,50vw - 656px)),78px);gap:clamp(14px,2vw,32px)}
 body>header>.width{padding-left:clamp(0px,calc(76px - 3vw),76px)}
 body>header>.nav.shell{padding-left:clamp(0px,calc(76px - max(16px,50vw - 560px)),62px)}
 #root header .nav{padding-left:clamp(0px,calc(76px - max(4vw,50vw - 595px)),76px)}
 body.await-file{padding-top:72px}
 body.stock-preview{--shell-height:66px}
 body.stock-preview .preview-header{padding-left:75px}
 @media(max-width:1150px){
  body>header>.bar.wrap{padding-left:calc(74px - 3vw)}
 }
 @media(max-width:980px){
  body>header>.bar.wrap{gap:12px}
 }
 @media(max-width:760px){
  body>header>.bar.wrap{padding-left:0;gap:0}
  body>header>.bar.wrap>.utilities{min-height:58px}
  body.stock-preview{--shell-height:58px}
  body.stock-preview .preview-header{padding-left:62px}
  body>header>.bar.wrap>.brand{margin-left:48px}
  #root header .nav{padding-left:0}
  #root header .nav>.brand{margin-left:50px}
  body>header>.width{padding-left:48px}
  body>header>.nav.shell{padding-left:46px}
 }
 @media(max-width:520px){
  body>header>.width{gap:5px}
  body>header>.width .brand img{display:none}
  body>header>.nav.shell nav{gap:8px}
  body>header>.nav.shell nav .bare{font-size:0;gap:0;width:32px;justify-content:center}
  body.stock-preview .preview-header{padding-left:60px}
 }
 @media(max-width:370px){
  body>header>.width .back svg, body>header>.nav.shell .brand img{display:none}
  body>header>.width .back{padding-inline:5px}
 }
}
''',
}
def read(n):return files[n]
def dump(x):return json.dumps(x,ensure_ascii=True,separators=(',',':'))
css=assets['/ui/shell.css'][1]
rules='@media screen{\n'+span(css,' #hubMenu :is(a,button)',' body[data-hub] :is(.table-scroll')+'}\n'+css[css.rindex('@media screen{'):]+'\n'+read('menu-shell.css')
assert 'hubExtras' in rules
parts=span(nav,' const glyphs=',' const mod=')+span(nav,' const href=',' head.classList.add')
dialog=span(nav,' const launcher='," const tools=")+span(nav,' panel.innerHTML=', '   $@{tools.length'.replace('$@','$'))+chr(96)
drag=span(nav," const storageKey=", " panel.addEventListener('click'")
script=read('portable-menu.js').replace('/*MENU_CSS*/',dump(rules)).replace(' /*BASE_GLYPHS_AND_GROUPS*/',parts).replace(' /*BASE_DIALOG*/',dialog).replace(' /*BASE_DRAG*/',drag).replace('/ui/mark.png','/fitur/menu.png')
assert 'q(' not in script and 'document.body.dataset' not in script

preview_keys=[k for k in assets if k in ['/stock-preview.html','/pratinjau/control-stock','/pratinjau/control-stock/']]
injection='<link rel="stylesheet" href="/fitur/menu.css">\n<script defer src="/fitur/menu.js"></script>\n'
oldA=dump(assets)
for key in preview_keys:
 assets[key][1]=once(assets[key][1],'</head>',injection+'</head>')
new=once(once(w,oldA,dump(assets)),"const releaseId='8875.3'","const releaseId='8875.4'")
def fn(b):
 en=base64.b64encode(b).decode()
 return 'function(){return [\n'+',\n'.join('"'+en[i:i+16000]+'"' for i in range(0,len(en),16000))+'\n].join("")}'
oldManifest=json.dumps(toolFiles,ensure_ascii=True,indent=1)
checks={}
digest=lambda b:hashlib.sha256(b).hexdigest()
for k in list(toolFiles):
 raw=data(k)

 if k.endswith('/'):
  newer=once(raw.decode(),'</head>',injection+'</head>').encode()
  m,i,g=toolFiles[k]
  assert g==1 and len([z for z in toolFiles.values() if z[1]==i])==1
  oldbytes=base64.b64decode(''.join(re.findall(r'"([a-zA-Z0-9+/=]+)"',blocks[i])))
  new=once(new,fn(oldbytes),fn(gzip.compress(newer,compresslevel=9,mtime=0)))
  checks[k]=digest(newer)
back=[]
for name,mime,raw,gz in [('menu.js','text/javascript; charset=utf-8',script.encode(),1),('menu.css','text/css; charset=utf-8',read('space-menu.css').encode(),1),('menu.png','image/png',base64.b64decode(assets['/ui/mark.png'][1]),0)]:
 key='/fitur/'+name
 assert key not in checks
 toolFiles[key]=[mime,len(blocks)+len(back),gz]
 back.append(fn(gzip.compress(raw,compresslevel=9,mtime=0) if gz else raw))
 checks[key]=digest(raw)
new=once(new,oldManifest,json.dumps(toolFiles,ensure_ascii=True,indent=1))
new=once(new,'\n];\n// End 8875.2\n',',\n'+',\n'.join(back)+'\n];\n// End 8875.4\n')

expected = 'a51f40c8b4d76172eb88d0583ccee7f48d765018f7d86686765822ef01c3136e'
if digest(new.encode()) != expected:
    raise ValueError('Build mismatch. Check source, Python and zlib before release.')
out = root / 'dist' / 'worker.js'
out.parent.mkdir(exist_ok=True)
out.write_bytes(new.encode())
print(out, expected)
