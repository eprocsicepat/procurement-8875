"""Build Dash 8875.9 after build_8875_8.py in the same private repository.
No deployment or database calls. The tab icon is the bundled white.webp packaged as PNG.
ME2N uploads create an immutable plan. A separate authenticated request builds each
projection. Only the final conditional publication can switch the shared revision.
"""
from pathlib import Path
import hashlib,base64,json,gzip
root=Path(__file__).resolve().parent
sha=lambda data:hashlib.sha256(data).hexdigest()
baseline='2e695537709bf4ae32a5f4938f2ab271d9d8d770150e1fe39a51fd73a9f030cf'
expected='f52804432fe28dca0493db500de663cbb3d99452af93dfa1d854b17acc41d6b0'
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
hunks=[
(4238,1,'bbf0aee681d4a81506afb8837f990b3bc398a3a847298715fa0c8e20d93dd17d',r'''// End 8875.9
'''),
(4176,1,'27a81110288ed24795eecdb5789e9fb991a1b75cb59f8d3df03d7d12a142c42c',None),
(2141,13,'6d159d414c094c25305ee90115200657fbf700d3869659c70798c51cef66d4b3',r'''// Single-purpose overrides for the embedded 8875.8 browser bundle.
assets["/site-store.js"][1]=assets["/site-store.js"][1].replace("  return Object.freeze({",()=>"  async function write(batch,progress){\n    const staged=Object.hasOwn(batch.changes||{},'ME2N 2026.XLSX');\n    if(!staged)return send('PUT','/api/state',batch);\n    progress?.('Menyimpan sumber dan menyiapkan laporan…');\n    let result=await send('PUT','/api/stage',batch);\n    for(let step=0;result.pending;step++){\n      if(result.id!==batch.id||result.step!==step||step>5||!result.signature)throw Error('Konfirmasi tahap tidak sesuai.');\n      progress?.(step===result.total?'Memeriksa laporan dan menyimpan pembaruan…':'Menyiapkan laporan '+(step+1)+' dari '+result.total+'…');\n      result=await send('POST','/api/advance',{id:result.id,signature:result.signature,step});\n    }\n    return result;\n  }\n  return Object.freeze({");
assets["/site-store.js"][1]=assets["/site-store.js"][1].replace("write:batch=>send(\"PUT\",\"/api/state\",batch)",()=>"write");
assets["/site-store.js"][1]=assets["/site-store.js"][1].replace("\"Server dashboard tidak dapat diakses. Muat ulang halaman.\"",()=>"\"Permintaan terputus atau belum mendapat konfirmasi dari server (HTTP \"+response.status+\").\"");
assets["/sumber-data.js"][1]=assets["/sumber-data.js"][1].replace("const result=await SiteStore.write({id,base,changes,stockBase,stock,stockState,mode});",()=>"const result=await SiteStore.write({id,base,changes,stockBase,stock,stockState,mode},text=>message(text));");
assets["/sumber-data.js"][1]=assets["/sumber-data.js"][1].replace("  async function reconcile() {\n    const batch = await pending();\n    if (!batch) { blocked = false; return; }\n    blocked = true;\n    await saveShared(batch, true);\n    await finish(batch);\n  }\n",()=>"  async function reconcile(resume=false) {\n    const batch = await pending();\n    if (!batch) { blocked = false; return; }\n    blocked = true;\n    if (!batch.proposal && (await SiteStore.receipt(batch.id)).applied) {\n      await finish(batch);\n      return;\n    }\n    if (!resume) {\n      const retry=byId(\"retry\"),release=byId(\"release\");\n      retry.hidden=false;\n      retry.textContent=\"Lanjutkan unggahan\";\n      if(!batch.proposal){\n        release.textContent=\"Pilih ulang file\";\n        release.hidden=false;\n      }\n      const files=[...new Set((batch.imports||[]).map(e=>e.filename).filter(Boolean))].join(\", \");\n      message(\"Pembaruan \"+(files||\"sebelumnya\")+\" belum terkonfirmasi. Lanjutkan unggahan atau pilih ulang file. Data tidak dikirim ulang otomatis.\");\n      return;\n    }\n    if(!confirm(batch.mode===\"replace\"?\"Lanjutkan Ganti penuh untuk sumber tertunda? Baris lama yang tidak ada di file baru akan dihapus. Cadangan dibuat sebelum perubahan berlaku.\":\"Lanjutkan pembaruan sumber yang tertunda?\"))return;\n    await saveShared(batch, true);\n    await finish(batch);\n  }\n");
assets["/sumber-data.js"][1]=assets["/sumber-data.js"][1].replace("async function recover()",()=>"async function recover(resume=false)");
assets["/sumber-data.js"][1]=assets["/sumber-data.js"][1].replace("await serialize(reconcile);",()=>"await serialize(()=>reconcile(resume));");
assets["/sumber-data.js"][1]=assets["/sumber-data.js"][1].replace("byId(\"retry\").onclick = () => blocked ? recover() : preview();",()=>"byId(\"retry\").onclick = () => blocked ? recover(true) : preview();");
assets["/sumber-data.js"][1]=assets["/sumber-data.js"][1].replace("        } else if (batch) throw new Error(\"Konfirmasi pembaruan Procurement belum tersedia. Periksa kembali.\");",()=>"        } else if (batch && !batch.proposal) {\n          if (!confirm(\"Batalkan antrean unggahan di browser ini dan pilih file lagi? Data yang sudah tersimpan di server tidak berubah.\")) return;\n          await forget();\n          message(\"Antrean lokal dibatalkan. Pilih file untuk membuat pratinjau baru.\");\n        } else if (batch) throw new Error(\"Konfirmasi pembaruan Procurement belum tersedia. Periksa kembali.\");");
assets["/sumber-data.js"][1]=assets["/sumber-data.js"][1].replace("      message(error.message + \" Klik Periksa kembali untuk memastikan hasil pembaruan.\", true);",()=>"      byId(\"retry\").textContent=\"Periksa kembali\";\n      message(error.message + (blocked?\" Periksa kembali status unggahan sebelum melanjutkan.\":\" Pilih ulang file untuk membuat pratinjau baru.\"), true);\n      if(blocked)byId(\"retry\").onclick=async()=>{byId(\"retry\").onclick=()=>blocked?recover(true):preview();await recover()};");
assets["/sumber-data.js"][1]=assets["/sumber-data.js"][1].replace("    if (!chosen.length) {previewRequest=null;message(\"\");return;}",()=>"    byId(\"retry\").textContent=\"Periksa kembali\";\n    if (!chosen.length) {previewRequest=null;message(\"\");return;}");
assets["/sumber-data.js"][1]=assets["/sumber-data.js"][1].replace("      input.value = \"\";\n      chosen = [];",()=>"      byId(\"retry\").textContent=\"Periksa kembali\";\n      byId(\"release\").textContent=\"Pilih ulang file Control Stock\";\n      input.value = \"\";\n      chosen = [];");
function asset(path){
 const [mime,body]=assets[path];
 return new Response(mime.startsWith('image/')||mime.startsWith('font/')?unbase64(body):body,{headers:{"Content-Type":mime}});
}
async function route(request,env,ctx){
 const url=new URL(request.url),p=url.pathname,m=request.method;
 const read=m==='GET'||m==='HEAD';
 if(url.protocol!=='https:')return problem(403,'Gunakan HTTPS.');
 if(!read&&!['POST','PUT'].includes(m))return problem(405,"Metode tidak didukung.");
 if((!read||request.headers.has("Origin"))&&request.headers.get("Origin")!==url.origin)return problem(403,"Asal permintaan tidak sesuai.");
 if(request.headers.get('Sec-Fetch-Site')==='cross-site'&&request.headers.get('Sec-Fetch-Mode')!=='navigate')return problem(403,"Akses ditolak.");
 if(p==='/health'&&read)return Response.json({app:"procurement-8875",ui:"V25.1",modules:["SEI","IFM"],mode:"production",release:releaseId});
 if(read&&(p==='/fitur/sicepat-white-48.png'||p==='/favicon.ico'))return new Response(m==='HEAD'?null:unbase64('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'),{headers:{'Content-Type':'image/png'}});
 if(read&&['/ui/login.js','/ui/login.css','/ui/mark.png','/ui/wall.jpg','/ui/tenorite.ttf'].includes(p))return asset(p);
'''),
(1366,1,'0ce2d6dfbd327cd4092695a9f9c1aeac935aae901b1178094a074a63520f64fc',r'''<link rel="icon" type="image/png" sizes="48x48" href="/fitur/sicepat-white-48.png"><title>Masuk · SiCepat Procurement</title><link rel="stylesheet" href="/ui/login.css">
'''),
(1113,219,'c7ba15479fa0e47f649c3346082e80914850f5da7f5c9e804010ac2e1fdec741',r'''async function materialize(bucket,state,group,changes={},save=true,only=null){
  const tables={};
  for(const k of groups[group])tables[k]=(changes[k] || await readSource(bucket,state,k)).data;
  const reports=validate(()=>buildReports(tables,group,only));
  if(only!==null){
    const key=await reportKey(state,only);
    if(!key||!reports[only])throw new InputError("Laporan tidak tersedia.",409);
    for(const k of Object.keys(tables))delete tables[k];
    const payload=JSON.stringify(reports[only]);
    reports.fill(null);
    await bucket.put(key,payload);
    return;
  }
  const stats=group==="pr"?{rows:reports[1].rows.length}:{
    rows:reports[2].rows.length,po:new Set(reports[2].rows.map(r=>r[reports[2].headers.indexOf("Nomor PO")])).size
  };
  if(save){
    for(const i of group==="pr"?[0,1]:[2,3,4]){
      const key=await reportKey(state,i);
      if(key) await bucket.put(key,JSON.stringify(reports[i]));
      reports[i]=null;
    }
  }
  return stats;
}
async function reportBody(bucket,state,i){
  const key=await reportKey(state,i);
  if(!key)return decompress(seedReports[i]);
  let obj=await bucket.get(key);
  if(!obj){
    await materialize(bucket,state,i<=1?"pr":"po");
    obj=await bucket.get(key);
  }
  if(!obj)throw Error("Laporan belum selesai.");
  return obj.body;
}
async function* streamReports(bucket,state,tab){
  yield utf8.encode(JSON.stringify(fieldsOf(state)).slice(0,-1)+',"reports":[');
  for(let i=0;i<reportNames.length;i++){
    if(i)yield utf8.encode(",");
    if(tab!==null && i!==tab)yield utf8.encode(JSON.stringify({name:reportNames[i]}));
    else yield* await reportBody(bucket,state,i);
  }
  yield utf8.encode("]}");
}
function responseStream(iterator) {
  const body=new ReadableStream({
    async pull(c){const next=await iterator.next();if(next.done)c.close();else c.enqueue(next.value)},
    cancel(){return iterator.return()}
  });
  return new Response(body,{headers:jsonHeaders});
}
function snapshot(state){
  const {sources,inventory,stockKey,stockRows,revision,stockRevision}=state;
  return {sources:{...sources},inventory:{...inventory},stockKey,stockRows:{...stockRows},revision,stockRevision};
}
function backup(state,kind){
  const at=new Date().toISOString();
  const copy={file:crypto.randomUUID(),kind,at,...snapshot(state)};
  state.backups.unshift(copy);
  const limit=kind==="harian"?7:kind==="sebelum"?10:Infinity;
  let n=0;
  state.backups=state.backups.filter(b=>b.kind!==kind || ++n<=limit);
  return copy.file;
}
const wibDay=time=>new Date(Date.parse(time)+25200000).toISOString().slice(0,10);
function takeDaily(state){
  const day=wibDay(new Date().toISOString());
  if(state.backups.some(b=>b.kind==="harian" && wibDay(b.at)===day))return false;
  if(!state.backups.length)backup(state,"awal");
  backup(state,"harian");
  return true;
}
function log(state,files){
  state.history.unshift({at:new Date().toISOString(),revision:state.revision,stockRevision:state.stockRevision,files});
  state.history.length=Math.min(100,state.history.length);
}
async function restore(bucket,state,input){
  if(state.revision!==input.base||state.stockRevision!==input.stockBase)conflict();
  const copy=state.backups.find(b=>b.file===input.file);
  if(!copy)throw new InputError("Cadangan tidak ditemukan.",404);
  await readStock(bucket,copy);
  for(const key of Object.values(copy.stockRows))if(!await bucket.head(key))throw new InputError("Cadangan stok tidak lengkap.",409);
  for(const group of Object.keys(groups))if(groups[group].some(k=>copy.sources[k]))await materialize(bucket,copy,group);
  takeDaily(state);
  backup(state,"sebelum");
  const revision=crypto.randomUUID();
  Object.assign(state,snapshot(copy),{revision,stockRevision:revision});
  log(state,[{name:"Pemulihan cadangan",file:copy.at}]);
  await commit(bucket,state);
  return json(fieldsOf(state));
}
// Immutable upload plan. The active state remains untouched until all projections exist.
const planKey=id=>'procurement/staged/'+id;
function nextStep(plan,i){
 return json({pending:true,id:plan.id,signature:plan.signature,step:i,total:plan.steps.length});
}
function assertBase(state,plan){
 if(state.revision!==plan.base||state.stockRevision!==plan.stockBase)conflict();
}
async function resumePlan(bucket,state,input){
 const {id,signature,step}=input;
 if(typeof id!=='string'||!idPattern.test(id)||typeof signature!=='string'||!Number.isSafeInteger(step)||step<0)
  throw new InputError('Tahap unggahan tidak valid.',400);
 if(state.receipts[id]){
  if(state.receipts[id]!==signature)conflict();
  return json({revision:id,stockRevision:state.stockRevision});
 }
 const plan=await readJSON(bucket,planKey(id));
 if(plan.id!==id||plan.signature!==signature||plan.version!==algorithm||step>plan.steps.length)conflict();
 assertBase(state,plan);
 const pending={...state,...plan.next};
 if(step<plan.steps.length){
  const index=plan.steps[step],key=await reportKey(pending,index);
  if(!key)throw new InputError('Acuan laporan tidak tersedia.',409);
  if(!await bucket.head(key))await materialize(bucket,pending,index<=1?'pr':'po',{},true,index);
  return nextStep(plan,step+1);
 }
 for(const index of plan.steps){
  const key=await reportKey(pending,index);
  if(!key||!await bucket.head(key))throw new InputError('Laporan belum lengkap. Lanjutkan unggahan.',503);
 }
 takeDaily(state);backup(state,'sebelum');
 Object.assign(state,plan.next);
 state.receipts[id]=signature;
 state.revision=id;
 log(state,plan.files);
 try{await commit(bucket,state)}catch(err){
  const latest=await loadState(bucket);
  if(latest.receipts[id]!==signature)throw err;
 }
 return json(fieldsOf(state));
}
async function update(bucket,state,batch,signature,preview,staged=false){
  if(!preview && !batch.mode && batch.stockBase===undefined && !batch.stockState && Object.keys(batch.changes||{}).length)throw new InputError("Versi aplikasi telah berubah. Muat ulang dan periksa kembali file sebelum menerapkan.",409);
  if(!batch || !batch.changes || Array.isArray(batch.changes)||typeof batch.changes!=="object"||(!preview&&!idPattern.test(batch.id)))
    throw new InputError("Informasi pembaruan tidak lengkap.");
  if(!preview && state.receipts[batch.id]){
    if(state.receipts[batch.id]!==signature)conflict();
    return json({revision:batch.id,stockRevision:state.stockRevision});
  }
  const typed=Object.keys(batch.changes), stock=batch.stock??[];
  if(!Array.isArray(stock)||stock.length&&batch.stockState || !typed.length&&!stock.length&&!batch.stockState)
    throw new InputError("Belum ada sumber yang dipilih.");
  if(typed.length && batch.base!==state.revision || (stock.length||batch.stockState) && batch.stockBase!==state.stockRevision)conflict();
  if(!typed.every(k=>validSource(k,batch.changes[k])))throw new InputError("Isi atau jumlah baris sumber tidak sesuai.");
  if(batch.mode!==undefined && !["merge","replace"].includes(batch.mode))throw new InputError("Cara memperbarui tidak sesuai.");
  const mode=batch.mode??"merge", summary=[],files=[];
  const stageProc=staged&&typed.length>0;
  const original=stageProc?fieldsOf(state):null;
  if(stageProc){
    const prior=await bucket.get(planKey(batch.id));
    if(prior){
      const saved=await prior.json();
      if(saved.signature!==signature||saved.version!==algorithm)conflict();
      assertBase(state,saved);
      return nextStep(saved,0);
    }
  }
  if(!preview&&!stageProc){takeDaily(state);backup(state,"sebelum")}
  // A distinct immutable object prefix for each attempt, including competing writers.
  const prefix=fileBase+crypto.randomUUID()+"/";
  const store=async(label,value)=>{
    const key=prefix+encodeURIComponent(label);
    await bucket.put(key,JSON.stringify(value));
    return key;
  };
  const changes={};
  // Resolve and persist one projection at a time. No active pointer changes until validation finishes.
  for(const k of typed){
    const incoming=batch.changes[k];
    const existing=stageProc&&mode==="replace"?{data:[]}:await readSource(bucket,state,k);
    const merged=validate(()=>mergeSources({[k]:existing},{[k]:incoming},mode));
    const result=merged.changes[k];
    summary.push(...merged.summary);
    files.push({name:describe(k,incoming).source,file:incoming.filename,rows:incoming.rows,mode:k===templateFile?"replace":mode});
    if(preview) changes[k]=result;
    else {
      state.sources[k]=await store(k,result);
      state.inventory[k]=describe(k,result);
    }
    delete batch.changes[k];
  }
  if(stock.length||batch.stockState){
    let model;
    if(stock.length){
      model=await readStock(bucket,state);
      const previous={};
      for(const item of stock){
        if(!["mb51","mb52","me2n","me5a"].includes(item?.kind))throw new InputError("Sumber stok tidak valid.");
        const key=state.stockRows[item.kind];
        if(mode==="merge" && key && item.kind!=="mb52")previous[item.kind]=await readJSON(bucket,key);
      }
      const part=validate(()=>mergeStock(model,stock,mode,k=>previous[k]));
      summary.push(...part.summary);
      validate(()=>stockEngine.importStock(model,part.incoming));
      for(const item of stock){
        files.push({name:item.kind.toUpperCase()+" · Stok",file:item.filename,rows:item.rows.length,mode:item.kind==="mb52"?"replace":mode});
      }
      if(!preview)for(const item of part.incoming)if(item.kind!=="mb52")state.stockRows[item.kind]=await store("stock-"+item.kind,item.rows);
    } else {
      model=validate(()=>stockEngine.validateState(batch.stockState));
      if(batch.resetStock || batch.migrate || typed.length)state.stockRows={};
      files.push({name:batch.resetStock?"Pemulihan Control Stock":"Pembaruan Control Stock"});
    }
    if(!preview){
      state.stockKey=await store("stock",model);
      state.stockRevision=batch.id;
    }
    stock.length=0;
    batch.stockState=null;
  }
  if(stageProc){
    const steps=[];
    for(const group of Object.keys(groups))if(groups[group].some(k=>typed.includes(k)))steps.push(...(group==='pr'?[0,1]:[2,3,4]));
    const {sources,inventory,stockKey,stockRows,stockRevision}=state;
    const plan={id:batch.id,signature,base:original.revision,stockBase:original.stockRevision,version:algorithm,steps,files,
      next:{sources,inventory,stockKey,stockRows,stockRevision}};
    const result=await bucket.put(planKey(batch.id),JSON.stringify(plan),{onlyIf:new Headers({'If-None-Match':'*'})});
    if(!result){
      const saved=await readJSON(bucket,planKey(batch.id));
      if(saved.signature!==signature||saved.version!==algorithm)conflict();
      assertBase(original,saved);
      return nextStep(saved,0);
    }
    return nextStep(plan,0);
  }
  for(const group of Object.keys(groups)){
    if(!groups[group].some(k=>typed.includes(k)))continue;
    const result=await materialize(bucket,state,group,changes,!preview);
    summary.push(group==="pr"?result.rows.toLocaleString("id-ID")+" item PR":
      result.po.toLocaleString("id-ID")+" PO unik · "+result.rows.toLocaleString("id-ID")+" item PO");
  }
  if(preview)return json({summary});
  state.receipts[batch.id]=signature;
  state.revision=batch.id;
  log(state,files);
  try{await commit(bucket,state)}catch(e){
    const next=await loadState(bucket);
    if(next.receipts[batch.id]!==signature)throw e;
  }
  return json(fieldsOf(state));
}
async function readInput(request,limit=38*1024*1024){
  if(!request.headers.get("Content-Type")?.startsWith("application/json"))throw new InputError("Format pembaruan tidak sesuai.",415);
  // Only the local Node adapter supplies a higher limit for preview and commit.
  const message="Data setelah diproses melebihi "+(limit/1048576)+" MiB. Bagi unggahan menjadi beberapa kelompok file.";
  if(Number(request.headers.get("Content-Length"))>limit)throw new InputError(message,413);
  const bytes=await request.arrayBuffer();
  if(bytes.byteLength>limit)throw new InputError(message,413);
  const signature=await digest(bytes);
  try{
    const input=JSON.parse(new TextDecoder().decode(bytes));
    if(!input || typeof input!=="object" || Array.isArray(input))throw Error();
    return {input,signature};
  }catch{throw new InputError("Data unggahan tidak dapat dibaca.",400)}
}
async function serveData(request,url,bucket,ctx,retry=true){
  const path=url.pathname;
  if(request.method==="GET"||request.method==="HEAD"){
    const state=await loadState(bucket);
    if(!state.revision)return json({error:"Data belum tersedia. Buka /migrasi."},503);
    if(path==="/api/stock-initial")return json(await readJSON(bucket,'procurement/initial-stock'));
    if(path==="/api/revision")return json(fieldsOf(state));
    if(path==="/api/reports" || path==="/api/stock" || path==="/api/history"){
      if(request.method==="HEAD")return new Response(null,{headers:jsonHeaders});
      if(retry && takeDaily(state)){
        // A writer can win this race. Re-read after a conflict, never overwrite its manifest.
        try{await commit(bucket,state)}
        catch(e){if(e.status===409 && retry)return serveData(request,url,bucket,ctx,false);throw e}
      }
      if(path==="/api/history")return json({...fieldsOf(state),history:state.history,
        backups:state.backups.map(({file,kind,at,revision})=>({file,kind,at,revision}))});
      if(path==="/api/stock")return json({...fieldsOf(state),state:await readStock(bucket,state)});
      const tab=url.searchParams.get("tab");
      if(tab!==null&&!/^[0-4]$/.test(tab))throw new InputError("Laporan tidak tersedia.",400);
      return responseStream(streamReports(bucket,state,tab===null?null:Number(tab)));
    }
    if(path==="/api/inventory")return json(await inventory(bucket,state));
    if(path.startsWith("/api/batches/")){
      const id=path.split("/").at(-1);
      if(!idPattern.test(id))throw new InputError("ID unggahan tidak valid.",400);
      return json({applied:!!state.receipts[id]});
    }
    if(path==="/api/state")throw new InputError("Versi aplikasi telah diperbarui. Muat ulang halaman.",409);
    throw new InputError("Layanan tidak ditemukan.",404);
  }
  const origin=request.headers.get("Origin");
  if(!origin || (origin!==url.origin && request.headers.get("Sec-Fetch-Site")!=="same-origin") || request.headers.get("Sec-Fetch-Site")==="cross-site")
    throw new InputError("Buka Sumber Data di situs ini sebelum memperbarui.",403);
  const method={"/api/stage":"PUT","/api/advance":"POST","/api/state":"PUT","/api/preview":"POST","/api/backup":"POST","/api/restore":"POST"}[path];
  if(request.method!==method)throw new InputError("Metode tidak tersedia.",405);
  const {input,signature}=await readInput(request,ctx?.localSapLimit);
  const state=await loadState(bucket);
  if(path==="/api/advance")return resumePlan(bucket,state,input);
  if(path==="/api/stage"){
    if(!Object.hasOwn(input.changes||{},"ME2N 2026.XLSX")||typeof input.id!=="string"||!idPattern.test(input.id))
      throw new InputError("Tahap ME2N tidak sesuai.",400);
    return update(bucket,state,input,signature,false,true);
  }
  if(path==="/api/state"&&Object.hasOwn(input.changes||{},"ME2N 2026.XLSX")&&!state.receipts[input.id])throw new InputError("Muat ulang Sumber Data untuk melanjutkan unggahan ME2N secara bertahap.",428);
  if(path==="/api/backup"){
'''),
(321,31,'5b74bd0fd20864e393a6655664e5aa23686a17e2271f3f39bbbe8884076539ba',r'''  return function buildProcurementReports(sources, group = "all", only = null) {
    const required = ["Report Dashboard.xlsx", "ME5A.XLSX", "YSCPEMR003.XLSX", "ME2N 2026.XLSX", "MKVZ.XLSX", "MB51.XLSX", "YSCPEFR017.XLSX"];
    const includePR = group !== "po", includePO = group !== "pr";
    const missing = required.filter((name,i) => (i===0 || (i<3 ? includePR : includePO)) && !Array.isArray(sources?.[name]));
    if (missing.length) throw new Error("Sumber awal belum lengkap: " + missing.sort().join(", "));
    const [index, headers] = sources["Report Dashboard.xlsx"];
    const plants = new Map(), prMapping = new Map(), poMapping = new Map();
    for (const r of index.rows) {
      if (r[6] != null) plants.set(idText(r[6]), r[7]);
      if (r[0]) prMapping.set(r[0], [r[2], r[4]]);
      if (r[9] && r[10] === "ME2N") poMapping.set(r[9], r[11]);
    }
    poMapping.set("Est Kirim", "Delivery date");
    const pr = includePR ? requisitions(sources, prMapping, plants) : [];
    const po = includePO ? purchaseOrders(sources, poMapping, plants) : new Map();
    const {byItem, reversals, unmatched} = includePO ? receipts(sources, po) : {byItem:new Map(), reversals:0, unmatched:0};
    const sla = only===null||only===3 ? deliveryPerformance(po, byItem) : [];

    const extend = (columns, extras) => columns.concat(extras.filter(h => !columns.includes(h)));
    return [index,
      only!==null&&only!==1 ? null : table("PR Dashboard", headers[0].map(h => h === "Tanggal Full Approved" ? "Tanggal Approved" : h), pr, "YSCPEMR003 · ME5A",
        ["Gabungan nomor PR dan item unik. Kolom khusus ME5A kosong jika item hanya tercatat di YSCPEMR003."]),
      only!==null&&only!==2 ? null : table("PO Dashboard", extend(headers[1], invoiceHeaders), po.values(), "ME2N 2026 · MKVZ",
        ["Satu baris per nomor PO dan item ME2N. Nama pemasok dicocokkan menggunakan kode vendor MKVZ."]),
      only!==null&&only!==3 ? null : table("SLA Performance", extend(headers[2], ["Sumber GR", "Est Kirim Asli", "Order Unit", "Catatan GR"]), sla, "MB51 · YSCPEFR017 · ME2N 2026",
        ["Semua item ME2N ditampilkan. Qty penerimaan mencerminkan saldo bersih setelah pembalikan 102. Jika tanggal GR yang dibalik ambigu, item perlu diverifikasi.",
         "Tanggal kirim menggunakan tanggal dokumen GR. Estimasi sebelum tanggal PO diganti menjadi tanggal PO ditambah 7 hari kalender. PO tanpa penerimaan 101 berstatus Belum dinilai. PO yang sudah memiliki penerimaan dinilai dari SLA Barang pada penerimaan tercatat.",
         "Tepat waktu jika diterima hingga estimasi kirim. Toleransi 7 hari berlaku jika item itu sudah memiliki penerimaan sebelum tanggal estimasi.",
         unmatched + " baris MB51 tidak memiliki pasangan PO dan item di ME2N 2026. " + reversals + " pembalikan (102) diperhitungkan dalam saldo, di luar jumlah penerimaan.",
         "SLA PO menjadi Terlambat jika ada satu SLA Barang yang terlambat pada PO tersebut, di seluruh item dan penerimaan tercatat. Filter tampilan tidak mengubah status PO."]),
      only!==null&&only!==4 ? null : table("Outstanding Invoice", extend(headers[3], invoiceHeaders), po.values(), "ME2N 2026 · MKVZ",
'''),
(2,1,'f702c2b87f2cf9f2f94464736a12290a48ff0a07c9086053ec091527b19ffe02',r'''const releaseId='8875.9',bundleDigest='b7e3b7f61456553482801ba43426779240ea1a019b6fd84365192f161c437fcf';
'''),
]
iconLink=';(()=>{if(!document.querySelector(\'link[rel~="icon"]\')){const icon=document.createElement(\'link\');icon.rel=\'icon\';icon.type=\'image/png\';icon.sizes=\'48x48\';icon.href=\'/fitur/sicepat-white-48.png\';document.head.append(icon)}})()\n'
def run():
 src=(root/'dist-8875-8/worker.js').read_text(encoding='utf8')
 check(sha(src.encode())==baseline,'Expected release 8875.8')
 tbl,blobs=decode_tools(src)
 theme='/fitur/tampilan/tema.js'
 rows=src.splitlines(keepends=True)
 for line,count,prior,replacement in hunks:
  i=line-1
  old=''.join(rows[i:i+count]);check(sha(old.encode())==prior,'Unexpected source at '+str(line))
  if replacement is None:
   content=iconLink.encode()+body(theme,tbl,blobs)
   replacement=fn(gzip.compress(content,compresslevel=9,mtime=0)).splitlines()[1]+'\n'
  rows[i:i+count]=replacement.splitlines(keepends=True)
 dst=''.join(rows)
 check(sha(dst.encode())==expected,'Build mismatch')
 table,new=decode_tools(dst)
 check(table==tbl,'Manifest differs')
 hashes={k:sha(body(k,table,new)) for k in table}
 for k in table:check(hashes[k]==sha((iconLink.encode() if k==theme else b'')+body(k,tbl,blobs)),k)
 out=root/'dist-8875-9';out.mkdir(exist_ok=True)
 (out/'worker.js').write_bytes(dst.encode())
 (out/'hashes.json').write_bytes((json.dumps(hashes,indent=2)+'\n').encode())
 print(expected,len(dst.encode()),'bytes')
if __name__=='__main__': run()
