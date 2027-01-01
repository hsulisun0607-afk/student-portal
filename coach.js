// 教練後台的資料層：讓原本的畫面直接讀寫 Supabase
const COACH=(()=>{const subs={},rows=new Map(),recs=new Map();let D={students:[],tests:[],plans:[]},moved=false;const day=t=>{const d=new Date(t);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
 // 教練改過的欄位存在 coach_records.ov：[新值, 當時學員填的值]。學員之後又改了同一題，就以學員的新答案為準
 const merge=(r,rec)=>{const base=cleanProfile(r.profile),o={status:'進行中',...base},mine=new Set();for(const[f,x]of Object.entries(rec?.ov||{}))if((base[f]??'')===x[1]){o[f]=x[0];mine.add(f)}
  // 表單裡勾了什麼：教練改過的題目用教練的，其他用學員的
  const pick=(r,own)=>Object.entries(r&&typeof r==='object'?r:{}).filter(([i,v])=>typeof v!=='object'&&mine.has(FIELD(i))===own);o.raw=Object.fromEntries([...pick(r.profile?.raw,false),...pick(rec?.raw,true)]);
  o.unnamed=!o.name;o.name=o.name||r.email||'未填名字';o.email=r.email||'';o.joined=!!r.user_id;o.filled=base.consent?day(r.updated_at):'';o.menu=rec?.menu;return o};
 const snap=k=>({metadata:{fromCache:false},docs:D[k].map(x=>({id:x.id,data:()=>x.d}))});
 async function load(){const[st,cr,te,pl,no]=await Promise.all([sb.from('students').select('*'),sb.from('coach_records').select('*'),sb.from('tests').select('*'),sb.from('plans').select('*'),sb.from('private_notes').select('*')].map(must));
  rows.clear();for(const r of st)rows.set(r.id,r);recs.clear();for(const x of cr)recs.set(x.student_id,x.data);const rec=new Map(cr.map(x=>[x.student_id,x.data])),note=new Map(no.map(x=>[x.ref_id,x.note]));
  D={students:st.map(r=>({id:r.id,d:merge(r,rec.get(r.id))})),...Object.fromEntries([['tests',te],['plans',pl]].map(([k,a])=>[k,a.map(x=>({id:x.id,d:{...x.data,sid:x.student_id,note:x.data.kind==='screen'?x.data.note:note.get(x.id)||''}}))]))};
  // 以前教練改的存在另一份：第一次打開時搬進學員資料
  if(!moved){moved=true;let n=0;for(const x of D.students)if(Object.keys(rec.get(x.id)?.ov||{}).some(f=>PROFILE.includes(f))){await set('students',x.id,x.d,true);n++}if(n)return load()}
  for(const k in subs)subs[k](snap(k))}
 // 教練改學員填的題目：直接寫進學員的資料，學員那邊也會變（Jacob 2026-12-31 選的）。只改有變的題，先抓最新的一份，免得蓋掉學員剛改的其他題
 async function pushProfile(id,ch,raw){if(!Object.keys(ch).length)return;const cur=(await must(sb.from('students').select('*').eq('id',id).single())).profile||{},p={...cur};
  for(const[f,v]of Object.entries(ch))if(v)p[f]=v;else delete p[f];
  p.raw=Object.fromEntries([...Object.entries(cur.raw||{}).filter(([i])=>!(FIELD(i)in ch)),...Object.entries(raw||{}).filter(([i])=>FIELD(i)in ch)]);
  await must(sb.from('students').update({profile:p}).eq('id',id))}
 async function set(k,id,o,quiet){if(k==='students'){const r=rows.get(id);if(!r)throw Error('no student');const base=cleanProfile(r.profile),ov={},ch={};
   for(const[f,x]of Object.entries(o)){if(['email','joined','filled','unnamed','raw','cleared','menu'].includes(f)||f==='name'&&o.unnamed&&x===(r.email||'未填名字'))continue;const v=x??'';
    if(PROFILE.includes(f)){if(v!==(base[f]??''))ch[f]=v}else if(v!=='')ov[f]=[v,'']}
   await pushProfile(id,ch,o.raw);
   const av=/^(無|沒有|沒|否)?[。.]?$/.test((o.avoid||'').trim())?null:o.avoid.trim();if((r.avoid??null)!==av)await must(sb.from('students').update({avoid:av}).eq('id',id));
   await must(sb.from('coach_records').upsert({student_id:id,data:{ov,...((m=>m?{menu:m}:{})(o.menu||recs.get(id)?.menu))}}))}
  else{const{sid,note,...data}=o,priv=data.kind!=='screen';if(!priv)data.note=note||'';await must(sb.from(k).upsert({id,student_id:sid,data}));
   if(priv)await must(note?sb.from('private_notes').upsert({ref_id:id,student_id:sid,note}):sb.from('private_notes').delete().eq('ref_id',id))}
  if(!quiet)await load()}
 async function del(k,id,quiet){await must(sb.from(k).delete().eq('id',id));if(k!=='students')await must(sb.from('private_notes').delete().eq('ref_id',id));if(!quiet)await load()}
 const db={doc:p=>{const[k,id]=p.split('/');return{set:(o,quiet)=>set(k,id,o,quiet),delete:quiet=>del(k,id,quiet)}},collection:k=>({onSnapshot:f=>{subs[k]=f;f(snap(k))}})};
 const dl={save:async({filename,data})=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type:'application/json'}));a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}};
 const $=i=>document.getElementById(i);
 // 歡迎畫面（Jacob 2027-01-02 02:08：電腦版也要有）：每次新開分頁或重新登入顯示一次，重新整理不會；從學員頁的歡迎畫面按「教練後台」過來就不再問一次
 const hello=L=>new Promise(go=>{try{if(sessionStorage.getItem('hello'))return go()}catch{return go()}const s=document.createElement('section');s.className='hello';
  s.innerHTML='<h2 tabindex="-1">嗨！禮舜</h2><p>請選擇接下來要前往的頁面。</p><button type="button" class="goto main"><span><b>教練後台</b><small>管理學員、檢測與課表</small></span><i aria-hidden="true">→</i></button><a class="goto" href="./?preview"><span><b>預覽學員畫面</b><small>查看學員登入後看到的內容</small></span><i aria-hidden="true">→</i></a>';
  $('msg').hidden=true;$('login').after(s);L.then(()=>{const d=D.students.find(x=>!x.d.joined);if(d)s.querySelector('a').href='./?preview='+encodeURIComponent(d.id)}).catch(()=>{});s.querySelector('button').onclick=()=>{try{sessionStorage.setItem('hello','1')}catch{}s.remove();$('msg').hidden=false;go()}});
 const ready=(async()=>{const{data:{session}}=await sb.auth.getSession();$('gin').addEventListener('click',()=>signIn());$('out').addEventListener('click',signOut);
  const stop=t=>{$('msg').hidden=true;$('login').hidden=false;$('lmsg').textContent=t;return new Promise(()=>{})};
  if(!session)return stop('請用教練的 Google 帳號登入。');$('out').hidden=false;
  if(!await must(sb.rpc('is_coach'))){return stop('這個帳號不是教練。請登出後，換教練的 Google 帳號。')}
  const L=load();L.catch(()=>{});await hello(L);await L;document.addEventListener('visibilitychange',()=>{if(!document.hidden&&!$('dlg').open&&!$('sd').open)load().catch(()=>{})});return db})();
 window.claude={use:n=>n==='db'?ready:Promise.resolve(n==='downloads'?dl:null)};return{load}})();
