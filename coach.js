// 教練後台的資料層：讓原本的畫面直接讀寫 Supabase
const COACH=(()=>{const subs={},rows=new Map();let D={students:[],tests:[],plans:[]};const day=t=>{const d=new Date(t);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
 // 教練改過的欄位存在 coach_records.ov：[新值, 當時學員填的值]。學員之後又改了同一題，就以學員的新答案為準
 const merge=(r,rec)=>{const base=cleanProfile(r.profile),o={status:'進行中',...base},mine=new Set();for(const[f,x]of Object.entries(rec?.ov||{}))if((base[f]??'')===x[1]){o[f]=x[0];mine.add(f)}
  // 表單裡勾了什麼：教練改過的題目用教練的，其他用學員的
  const pick=(r,own)=>Object.entries(r&&typeof r==='object'?r:{}).filter(([i,v])=>typeof v!=='object'&&mine.has(FIELD(i))===own);o.raw=Object.fromEntries([...pick(r.profile?.raw,false),...pick(rec?.raw,true)]);
  o.unnamed=!o.name;o.name=o.name||r.email||'未填名字';o.email=r.email||'';o.joined=!!r.user_id;o.filled=base.name?day(r.updated_at):'';return o};
 const snap=k=>({metadata:{fromCache:false},docs:D[k].map(x=>({id:x.id,data:()=>x.d}))});
 async function load(){const[st,cr,te,pl,no]=await Promise.all([sb.from('students').select('*'),sb.from('coach_records').select('*'),sb.from('tests').select('*'),sb.from('plans').select('*'),sb.from('private_notes').select('*')].map(must));
  rows.clear();for(const r of st)rows.set(r.id,r);const rec=new Map(cr.map(x=>[x.student_id,x.data])),note=new Map(no.map(x=>[x.ref_id,x.note]));
  D={students:st.map(r=>({id:r.id,d:merge(r,rec.get(r.id))})),...Object.fromEntries([['tests',te],['plans',pl]].map(([k,a])=>[k,a.map(x=>({id:x.id,d:{...x.data,sid:x.student_id,note:x.data.kind==='screen'?x.data.note:note.get(x.id)||''}}))]))};
  for(const k in subs)subs[k](snap(k))}
 async function set(k,id,o){if(k==='students'){const r=rows.get(id),base=r?cleanProfile(r.profile):{},ov={};
   for(const[f,x]of Object.entries(o))if(!['email','joined','filled','unnamed','raw'].includes(f)&&!(f==='name'&&o.unnamed&&x===(r?.email||'未填名字'))&&(x??'')!==(base[f]??''))ov[f]=[x??'',base[f]??''];
   const email=(o.email||'').trim()||null;if(!r)await must(sb.from('students').insert({id,email}));else if(!r.user_id&&email!==r.email)await must(sb.from('students').update({email}).eq('id',id));
   // 學員那邊也看得到同意日期和要避免的動作（教練備註不給）
   const day=clrDay(o.cleared,o),pub=day?day+' '+clrSig(base):null;const av=/^(無|沒有|沒|否)?[。.]?$/.test((o.avoid||'').trim())?null:o.avoid.trim();if(r&&((r.cleared??null)!==pub||(r.avoid??null)!==av))await must(sb.from('students').update({cleared:pub,avoid:av}).eq('id',id));
   await must(sb.from('coach_records').upsert({student_id:id,data:{ov,raw:o.raw||{}}}))}
  else{const{sid,note,...data}=o,priv=data.kind!=='screen';if(!priv)data.note=note||'';await must(sb.from(k).upsert({id,student_id:sid,data}));
   if(priv)await must(note?sb.from('private_notes').upsert({ref_id:id,student_id:sid,note}):sb.from('private_notes').delete().eq('ref_id',id))}
  await load()}
 async function del(k,id){await must(sb.from(k).delete().eq('id',id));if(k!=='students')await must(sb.from('private_notes').delete().eq('ref_id',id));await load()}
 const db={doc:p=>{const[k,id]=p.split('/');return{set:o=>set(k,id,o),delete:()=>del(k,id)}},collection:k=>({onSnapshot:f=>{subs[k]=f;f(snap(k))}})};
 const dl={save:async({filename,data})=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type:'application/json'}));a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}};
 const $=i=>document.getElementById(i);
 const ready=(async()=>{const{data:{session}}=await sb.auth.getSession();$('gin').addEventListener('click',()=>signIn());$('out').addEventListener('click',signOut);
  const stop=t=>{$('msg').hidden=true;$('login').hidden=false;$('lmsg').textContent=t;return new Promise(()=>{})};
  if(!session)return stop('請用教練的 Google 帳號登入。');$('out').hidden=false;
  if(!await must(sb.rpc('is_coach'))){return stop('這個帳號不是教練。請登出後，換教練的 Google 帳號。')}
  await load();document.addEventListener('visibilitychange',()=>{if(!document.hidden&&!$('dlg').open&&!$('sd').open)load().catch(()=>{})});return db})();
 window.claude={use:n=>n==='db'?ready:Promise.resolve(n==='downloads'?dl:null)};return{load}})();
