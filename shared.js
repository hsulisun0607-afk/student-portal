// 兩頁共用：連線設定、登入、把學員資料和教練資料合併
const SB_URL='https://pssjnllilavylltqplhu.supabase.co',SB_KEY='sb_publishable_azwwPk-8QKJuieQrW1hNeg_Kwt_Skil'; // 公開金鑰，可以放在網頁裡；權限由資料庫規則控制
const sb=supabase.createClient(SB_URL,SB_KEY,{auth:{flowType:'pkce'}});
const PROFILE=['name','sex','birth','job','contact','emg','goal','goalDate','vision','exp','freq','solo','symptoms','medical','meds','limit','sleep','injury','caution','say','consent'];
const jobNow=x=>x==='都有'?'久站久坐都有':x; // 舊選項改名，之前填過的自動換成新說法
// 只收認得的欄位，而且一律當文字。學員送來的其他東西不會進到後台
const cleanProfile=p=>{const o={};for(const f of PROFILE)if(p&&p[f]!=null&&typeof p[f]!=='object')o[f]=String(p[f]);if(o.job)o.job=jobNow(o.job);return o};
const inLine=/\bLine\//i.test(navigator.userAgent);
const signIn=()=>{try{sessionStorage.removeItem('hello')}catch{}return sb.auth.signInWithOAuth({provider:'google',options:{redirectTo:location.origin+location.pathname,queryParams:{prompt:'select_account'}}})};
const signOut=async()=>{await sb.auth.signOut();try{sessionStorage.removeItem('hello')}catch{}location.href=location.pathname};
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
const handOf=d=>d==='左'?'左手上 / 右手下':'右手上 / 左手下',sideName=(item,d)=>item==='摸背測試'?handOf(d):d,itemName=t=>String(t).replace(/^肌肉量(?= |$)/,'骨骼肌重').replace(/^(?:反向跳躍（(CMJ)）|(DJ|SJ) )高度$/,(_,a,b)=>(a||b)+' 跳躍高度').replace(/^摸背測試 ([左右])$/,(_,d)=>'摸背測試（'+handOf(d)+'）');
// 60 秒以上寫成幾分幾秒
const secs=(v,u)=>u==='秒'&&+v>=60?`${Math.floor(v/60)} 分 ${Math.round(v%60*100)/100} 秒`:`${v} ${u}`;
// 換算 1RM：NSCA《Essentials》Table 17.7 的 %1RM，只算到 10 下
const PCT=[,100,95,93,90,87,85,83,80,77,75],est=(w,n)=>w>0&&PCT[n]?Math.round(w/PCT[n]*200)/2:0;
const estOf=t=>{const m=/ ([\d.]+) kg 次數$/.exec(t.item);return m?est(+m[1],+t.value):/ 3RM$/.test(t.item)?est(+t.value,3):0};
// 肌力的成績一律用 1RM 的重量呈現（Jacob 2027-01-01 18:45）：3RM、固定重量次數先換算，src 寫怎麼來的；超過 10 下不能換算，照原樣
const as1RM=t=>{if(t.kind==='screen')return t;const m=/^(.+?) (?:(1RM)|(3RM)|([\d.]+) kg 次數)$/.exec(t.item);if(!m)return t;if(m[2])return{...t,lift:true,src:'實測'};const v=estOf(t);return v?{...t,lift:true,item:m[1]+' 1RM',unit:'kg',value:v,better:'high',src:m[3]?`由 3RM ${t.value} kg 換算`:`由 ${m[4]} kg × ${t.value} 下換算`}:t};
// 同一天有實測也有換算時，實測排前面；比較時找前一個日期
const liftSort=a=>a[0]?.lift?[...a].sort((p,q)=>q.date.localeCompare(p.date)||(q.src==='實測')-(p.src==='實測')):a,prevOf=a=>a[0]?.lift?a.find(t=>t.date!==a[0].date):a[1];
