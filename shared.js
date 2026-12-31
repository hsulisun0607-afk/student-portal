// 兩頁共用：連線設定、登入、把學員資料和教練資料合併
const SB_URL='https://pssjnllilavylltqplhu.supabase.co',SB_KEY='sb_publishable_azwwPk-8QKJuieQrW1hNeg_Kwt_Skil'; // 公開金鑰，可以放在網頁裡；權限由資料庫規則控制
const sb=supabase.createClient(SB_URL,SB_KEY,{auth:{flowType:'pkce'}});
const PROFILE=['name','sex','birth','job','contact','emg','goal','goalDate','vision','exp','freq','solo','symptoms','medical','meds','limit','sleep','injury','caution','say','consent'];
// 只收認得的欄位，而且一律當文字。學員送來的其他東西不會進到後台
const cleanProfile=p=>{const o={};for(const f of PROFILE)if(p&&p[f]!=null&&typeof p[f]!=='object')o[f]=String(p[f]);return o};
const inLine=/\bLine\//i.test(navigator.userAgent);
const signIn=()=>sb.auth.signInWithOAuth({provider:'google',options:{redirectTo:location.origin+location.pathname,queryParams:{prompt:'select_account'}}});
const signOut=async()=>{await sb.auth.signOut();location.href=location.pathname};
const must=async q=>{const{data,error}=await q;if(error)throw error;return data};

// 表單裡每一格屬於哪一題
const FIELD=i=>/^goal(s\d+|sX|Other)$/.test(i)?'goal':/^symptoms(\d+|X|Other)$/.test(i)?'symptoms':/^(medical\d+|medOther)$/.test(i)?'medical':/^job/.test(i)?'job':/^emg/.test(i)?'emg':/^(hurt|(part|when|op|still|n)\d+)$/.test(i)?'injury':/^(ache|a(part|feel|long|n)\d+X?)$/.test(i)?'caution':i==='note'?'say':i;
// 醫師同意：存「日期 當時的答案」，答案改了就失效
const clrSig=p=>[p?.symptoms,p?.medical,p?.limit].map(x=>!x||/^(無|沒有|沒|否)[。.]?$/.test(String(x).trim())?'':String(x)).join('|');
const clrDay=(c,p)=>{c=String(c||'');return /^\d{4}-\d\d-\d\d /.test(c)&&c.slice(11)===clrSig(p)?c.slice(0,10):''};
const zhDay=d=>d.replace(/^(\d+)-0?(\d+)-0?(\d+)$/,'$1 年 $2 月 $3 日');
