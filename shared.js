// 兩頁共用：連線設定、登入、把學員資料和教練資料合併
const SB_URL='https://pssjnllilavylltqplhu.supabase.co',SB_KEY='sb_publishable_azwwPk-8QKJuieQrW1hNeg_Kwt_Skil'; // 公開金鑰，可以放在網頁裡；權限由資料庫規則控制
const sb=supabase.createClient(SB_URL,SB_KEY,{auth:{flowType:'pkce'}});
const PROFILE=['name','sex','birth','job','contact','emg','goal','goalDate','vision','exp','freq','solo','symptoms','medical','meds','limit','sleep','injury','caution','say','consent'];
const jobNow=x=>x==='都有'?'久站久坐都有':x; // 舊選項改名，之前填過的自動換成新說法
// 只收認得的欄位，而且一律當文字。學員送來的其他東西不會進到後台
const cleanProfile=p=>{const o={};for(const f of PROFILE)if(p&&p[f]!=null&&typeof p[f]!=='object')o[f]=String(p[f]);if(o.job)o.job=jobNow(o.job);return o};
const inLine=/\bLine\//i.test(navigator.userAgent);
const signIn=()=>sb.auth.signInWithOAuth({provider:'google',options:{redirectTo:location.origin+location.pathname,queryParams:{prompt:'select_account'}}});
const signOut=async()=>{await sb.auth.signOut();location.href=location.pathname};
const must=async q=>{const{data,error}=await q;if(error)throw error;return data};

// 表單裡每一格屬於哪一題
const FIELD=i=>/^goal(s\d+|sX|Other)$/.test(i)?'goal':/^symptoms(\d+|X|Other)$/.test(i)?'symptoms':/^(medical(?:\d+|X)|medOther)$/.test(i)?'medical':/^job/.test(i)?'job':/^emg/.test(i)?'emg':/^(hurt|(part|when|op|still|n)\d+)$/.test(i)?'injury':/^(ache|a(part|feel|long|n)\d+X?)$/.test(i)?'caution':i==='note'?'say':/^meds\d+$/.test(i)?'meds':/^(meds|limit)Q$/.test(i)?i.slice(0,-1):i;
// 疼痛分數只在顯示時換成白話：0–3 輕微、4–6 中等、7–10 嚴重（資料裡仍存 2/10）
const painWord=n=>`${+n===0?'不太會':+n<4?'輕微':+n<7?'中等':'嚴重'}（${+n} 分）`;
const painText=t=>String(t??'').replace(/，還會痛 (\d|10)\/10/g,(m,n)=>'，疼痛'+painWord(n)).replace(/ 還會痛(?: (\d|10)\/10)?（舊傷）/g,(m,n)=>(n?'，'+painWord(n):'，會痛')+'，舊傷').replace(/\s*\b(\d|10)\/10\b/g,(m,n)=>'，'+painWord(n));
// iPhone 的空白日期格什麼都不顯示：標記起來，由樣式補上提示字
const markDates=()=>document.querySelectorAll('input[type=date]').forEach(e=>e.toggleAttribute('data-empty',!e.value));
for(const t of['input','change'])document.addEventListener(t,markDates);addEventListener('load',markDates);
// 摸背測試的左右寫清楚是哪隻手在上（Jacob 2027-01-01）；資料裡仍存「摸背測試 左／右」
const handOf=d=>d==='左'?'左手上 / 右手下':'右手上 / 左手下',sideName=(item,d)=>item==='摸背測試'?handOf(d):d,itemName=t=>String(t).replace(/^肌肉量(?= |$)/,'肌肉').replace(/^體脂率(?= |$)/,'體脂').replace(/^摸背測試 ([左右])$/,(_,d)=>'摸背測試（'+handOf(d)+'）');
// 60 秒以上寫成幾分幾秒
const secs=(v,u)=>u==='秒'&&+v>=60?`${Math.floor(v/60)} 分 ${Math.round(v%60*100)/100} 秒`:`${v} ${u}`;
