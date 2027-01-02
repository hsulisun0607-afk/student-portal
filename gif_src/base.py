# 人物畫法沿用「珍妮佛的訓練課表」的 draw.py
import math
from PIL import Image, ImageDraw, ImageFont
W,H,S=480,360,3
BG='#eef3f1';SK='#e3a582';SKF='#c58763';SH='#f0532d';SHF='#c43f1f';PT='#23405c';PTF='#172b40';SHOE='#3c8591';HAIR='#33241d';EQ='#5b6770';EQL='#a9b4ba';CB='#20282d';HOT='#ffc21a';GR='#d5dfdb';INK='#172b40';BED='#b9c9cf'
FT='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
SHOEF='#2a626c'
# 圖上的字（Jacob 2027-01-02 09:09）：下面說明欄寫過的，圖片就不再寫；只留角度、0 度、數值、部位名稱、從哪個方向看
DROP=set("""肩膀不聳起來|肩膀不跟著轉|上臂往側邊打開 90 度|前臂朝天花板|往腳的方向倒|往頭的方向倒（朝你）|手臂往地板的方向放|往另一側肩膀抱過去|腰靠椅背不動|屁股不離開椅子|大腿垂直地面|自己用力把腳背往上勾
腳跟不離地|低於水平線|線＝膝下高度|腳跟點地|後膝碰到前腳跟後方|量兩拳距離|身體一直線，腰不下沉|伸直|手肘剛好碰膝蓋|大腿和地面平行|槓碰到胸口再推直|背保持平|手肘 90 度
蹲下馬上跳|先蹲好|停住 2–3 秒|直接往上跳|一腳往前跨出|雙腳一起落地|馬上一起往上跳|過終點線才減速|每條線都要碰到|嗶聲響時，人要在黃色區裡（線旁邊 3 公尺）|往前走到最近的線，從那裡開始下一級|12 分鐘內盡量跑遠|時間到，停下來記距離|來回 6 趟，腳要碰線|看腳踝超過哪條線|手臂離開身體""".replace('\n','|').split('|'))
SWAP={'跑 30 秒：A→B→C→B→A':'跑 30 秒','① 往一側 4.57 m':'① 4.57 m','② 折返 9.14 m':'② 9.14 m','③ 回中線 4.57 m':'③ 4.57 m'}
def cut(t):return '' if t in DROP else SWAP.get(t,t)
VIEW=('從頭頂看','從背後看','從上方看','只看小腿和腳','從腳跟這面看','右手') # 標題只留看圖猜不到的
def vcut(t):
  k=[w for w in VIEW if w in t];return '・'.join(k)
class C:
  def __init__(s,k=1,ox=0,oy=0,bg=BG,size=None):
    w,h=size or(W,H);s.w,s.h=w,h
    s.im=Image.new('RGBA' if bg is None else 'RGB',(w*S,h*S),(0,0,0,0) if bg is None else bg);s.d=ImageDraw.Draw(s.im);s.k=k;s.ox=ox;s.oy=oy
  def p(s,q):return((q[0]*s.k+s.ox)*S,(q[1]*s.k+s.oy)*S)
  def ln(s,a,b,w,c):
    a=s.p(a);b=s.p(b);r=w*s.k*S/2;s.d.line([a,b],fill=c,width=max(1,int(2*r)))
    for x,y in(a,b):s.d.ellipse([x-r,y-r,x+r,y+r],fill=c)
  def limb(s,a,b,w1,w2,c):
    A=s.p(a);B=s.p(b);r1=w1*s.k*S/2;r2=w2*s.k*S/2;L=math.dist(A,B) or 1;nx=-(B[1]-A[1])/L;ny=(B[0]-A[0])/L
    s.d.polygon([(A[0]+nx*r1,A[1]+ny*r1),(B[0]+nx*r2,B[1]+ny*r2),(B[0]-nx*r2,B[1]-ny*r2),(A[0]-nx*r1,A[1]-ny*r1)],fill=c)
    for(x,y),r in((A,r1),(B,r2)):s.d.ellipse([x-r,y-r,x+r,y+r],fill=c)
  def flat(s,a,b,w1,w2,c): # 像 limb，但 b 那端是平的（褲管）
    A=s.p(a);B=s.p(b);r1=w1*s.k*S/2;r2=w2*s.k*S/2;L=math.dist(A,B) or 1;nx=-(B[1]-A[1])/L;ny=(B[0]-A[0])/L
    s.d.polygon([(A[0]+nx*r1,A[1]+ny*r1),(B[0]+nx*r2,B[1]+ny*r2),(B[0]-nx*r2,B[1]-ny*r2),(A[0]-nx*r1,A[1]-ny*r1)],fill=c);s.d.ellipse([A[0]-r1,A[1]-r1,A[0]+r1,A[1]+r1],fill=c)
  def blob(s,ps,c,n=3): # 圓滑的多邊形
    for _ in range(n):ps=[q for a,z in zip(ps,ps[1:]+ps[:1]) for q in(mix(a,z,.25),mix(a,z,.75))]
    s.poly(ps,c)
  def ci(s,q,r,c):
    x,y=s.p(q);r*=s.k*S;s.d.ellipse([x-r,y-r,x+r,y+r],fill=c)
  def el(s,q,rx,ry,c):
    x,y=s.p(q);rx*=s.k*S;ry*=s.k*S;s.d.ellipse([x-rx,y-ry,x+rx,y+ry],fill=c)
  def box(s,x0,y0,x1,y1,c,r=3):s.d.rounded_rectangle([*s.p((x0,y0)),*s.p((x1,y1))],r*S*s.k,fill=c)
  def poly(s,ps,c):s.d.polygon([s.p(q) for q in ps],fill=c)
  def tx(s,q,t,c='#4c5a61',z=14,a='mm'):
    t=cut(t)
    if not t.strip():return
    z=int(z*1.4) if z<17 else z;s.d.text((q[0]*S,q[1]*S),t,font=ImageFont.truetype(FT,z*S,index=3),fill=c,anchor=a,stroke_width=3*S if z>13 else 2*S,stroke_fill=BG)
  def gx(s,q,t,c='#4c5a61',z=14,a='mm'):
    t=cut(t)
    if not t.strip():return
    z=int(z*1.4) if z<17 else z;s.d.text((q[0]*S,q[1]*S),t,font=ImageFont.truetype(FT,z*S,index=3),fill=c,anchor=a) # 地面上的字，不描邊
  def at(s,q):x,y=s.p(q);return(x/S,y/S)
  def dash(s,a,b,w=2.2,c='#7b8a92',g=7):
    L=math.dist(a,b);n=max(1,int(L/g))
    for i in range(0,n,2):s.ln(mix(a,b,i/n),mix(a,b,min(1,(i+.9)/n)),w,c)
  def out(s):return s.im.resize((s.w,s.h),Image.LANCZOS)
def mix(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*t
def ik(a,b,l1,l2,sg):
  dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy) or .01;m=min(L,l1+l2-.3)
  b=(a[0]+dx/L*m,a[1]+dy/L*m);x=(l1*l1-l2*l2+m*m)/(2*m);h=math.sqrt(max(0,l1*l1-x*x))
  return (a[0]+dx/L*x-dy/L*h*sg,a[1]+dy/L*x+dx/L*h*sg),b
def pol(o,ang,l):return(o[0]+l*math.sin(math.radians(ang)),o[1]-l*math.cos(math.radians(ang)))
def foot(c,an,pitch=0,col=SHOE,flip=0): # 側面的鞋子。pitch 0＝平踩、腳尖朝右；flip＝腳底翻到另一面
  far=col!=SHOE;a=math.radians(pitch)
  def f(x,y):
    if flip:y=-y
    return(an[0]+x*math.cos(a)-y*math.sin(a),an[1]+x*math.sin(a)+y*math.cos(a))
  c.blob([f(*q) for q in((-7,-8),(5.5,-8),(8,-3),(15,0),(22.5,3),(25,7.5),(23,10.5),(-7.5,10.5),(-9,3))],SHOEF if far else SHOE,2)
  c.ln(f(-6.3,9.9),f(22.4,9.9),3.4,'#cfd8da' if far else '#ffffff');c.ln(f(-5.6,-6.8),f(4.6,-6.8),2.2,'#cfd8da' if far else '#ffffff')
  for x,y in((9,-1.6),(12.6,-.2)):c.ln(f(x,y),f(x-1.6,y+3.4),1.3,'#cfd8da' if far else '#ffffff')
def shank(c,k,an,far=0):
  q=SKF if far else SK;c.limb(k,an,15,9.5,q);d=math.dist(k,an) or 1;n=(-(an[1]-k[1])/d,(an[0]-k[0])/d);W=((0,7.4),(.16,7.5),(.34,7.4),(.55,6.5),(.8,5.2),(1,4.7));P=[[mix(k,an,t) for t,_ in W]]*1;L=[(p[0]+n[0]*w*z,p[1]+n[1]*w*z) for z,o in((1,1),(-1,-1)) for p,w in list(zip(P[0],[w for _,w in W]))[::o]];c.poly(L,q)
def thigh(c,h,k,far=0): # 大腿＋膝蓋，褲管停在膝蓋上面
  c.limb(h,k,21,15.4,SKF if far else SK);c.flat(h,mix(h,k,.68),24,21,PTF if far else PT)
def leg(c,hip,an,far=0,sg=-1,pitch=0,k=None):
  if k is None:k,an=ik(hip,an,62,60,sg)
  shank(c,k,an,far);foot(c,an,pitch,SHOEF if far else SHOE);thigh(c,hip,k,far);return k
def ohand(c,w,a,far=0,th=1,wide=1): # 張開的手：手掌、四指、拇指（th＝拇指在哪一側）
  q=SKF if far else SK
  for d,l in((-4,12),(-1.4,14.5),(1.4,14),(4,11.5)):c.limb(pol(pol(w,a,3),a+90,d*wide),pol(pol(w,a,3+l),a+90,d*wide*1.2),3.3,2.7,q)
  c.limb(pol(w,a,-2),pol(w,a,5),9.5,10.5 if wide==1 else 8,q)
  if th:c.limb(pol(pol(w,a,0),a+90*th,3),pol(pol(w,a,7),a+90*th,8.5),4,3.2,q)
def arm(c,sh,hd,far=0,sg=1,el=None):
  if el is None:el,hd=ik(sh,hd,40,38,sg)
  k=SKF if far else SK
  c.limb(el,hd,11,8,k);c.ci(hd,5.5,k);c.limb(sh,el,14,11,k);c.limb(sh,mix(sh,el,.5),17,15,SHF if far else SH)
def sarm(c,sh,a,far=0,b=None,th=1,wide=1): # 直臂、手張開；b＝前臂另外的方向
  z=a if b is None else b;e=pol(sh,a,40);h=pol(e,z,34);arm(c,sh,h,far,el=e);ohand(c,h,z,far,th,wide);return e,h
def head(c,sh,hd,face=1):
  c.ci(hd,15,SK);a=math.atan2(hd[1]-sh[1],hd[0]-sh[0]);bx,by=c.p(hd);r=16*c.k*S;d=math.degrees(a)
  c.d.pieslice([bx-r,by-r,bx+r,by+r],d-120*(face>0)-20*(face<0),d+20*(face>0)+120*(face<0),fill=HAIR)
  c.ci(pol(hd,d+90+88*face,15),3,SK)
def torso(c,hip,sh,hd,face=1):
  hd=mix(sh,hd,.88)
  c.limb(mix(sh,hd,.15),mix(sh,hd,.65),11,10,SKF)
  c.limb(hip,mix(hip,sh,.2),25,24,PT);c.limb(mix(hip,sh,.18),mix(hip,sh,.9),24,31,SH);head(c,sh,hd,face)
def fhead(c,h,back=0):
  if back:c.ci(h,15.5,HAIR);return
  c.ci(h,15,SK);x,y=c.p(h);r=16*c.k*S;c.d.pieslice([x-r,y-r,x+r,y+r],185,355,fill=HAIR)
  for e in(-5,5):c.ci((h[0]+e,h[1]+3),1.6,HAIR)
def fshoe(c,f,a=180): # 正面（或從上方）看的鞋子，a＝小腿方向
  F=lambda x,y:pol(pol(f,a,y),a-90,x)
  c.blob([F(-5.6,-6),F(5.6,-6),F(7.6,3),F(7.4,10.5),F(-7.4,10.5),F(-7.6,3)],SHOE,2);c.ln(F(-5.8,10),F(5.8,10),3.2,'#ffffff');c.ln(F(-4.4,-5),F(4.4,-5),2.2,'#ffffff')
  for y in(-1,2.4):c.ln(F(-2.6,y),F(2.6,y),1.3,'#ffffff')
def front(c,x,hy,feet,which=(0,1)):
  for i in which:
    q=(-1,1)[i];f=feet[i];h=(x+q*10,hy);k=mix(h,f,.5);a=math.degrees(math.atan2(f[0]-k[0],k[1]-f[1]));shank(c,k,f);fshoe(c,f,a);thigh(c,h,k)
def fbody(c,x,sy,hy):
  c.limb((x,sy-16),(x,sy),12,13,SKF);c.poly([(x-25,sy),(x+25,sy),(x+17,hy-8),(x-17,hy-8)],SH);c.limb((x-20,sy+3),(x+20,sy+3),14,14,SH);c.limb((x-11,hy-2),(x+11,hy-2),20,20,PT)
def ground(c,y=314):c.box(-400,y,1000,y+300,GR,0)
def ez(u):return .5-.5*math.cos(math.pi*max(0,min(1,u)))
def rep(u,a=.08,up=.38,hold=.22,dn=.28): # 停→動→停→回
  if u<a:return 0
  u-=a
  if u<up:return ez(u/up)
  if u<up+hold:return 1
  return 1-ez((u-up-hold)/dn)
def keys(u,K): # [(時間, 值…)]
  for(a,*x),(b,*y)in zip(K,K[1:]):
    if u<=b:
      t=ez((u-a)/((b-a) or 1));return[mix(p,q,t) for p,q in zip(x,y)]
  return list(K[-1][1:])
def table(c,x0,x1,y,g=314):
  for x in(x0+18,x1-18):c.box(x-4,y+8,x+4,g,EQ)
  c.box(x0,y,x1,y+12,BED,4)
def gauge(c,o,a0,v,sg,r=44,L=92,lab='0 度',txt=None,lr=None,tr=None,mn=8): # mn＝角度小於這個就不寫數字，免得壓在身上
  # 0 度虛線、現在的線、黃色扇形、數字；sg＝往哪邊轉（pol 的方向）
  a1=a0+sg*v;x,y=c.p(o);R=r*c.k*S;lo,hi=sorted((a0,a1))
  if hi-lo>1:c.d.arc([x-R,y-R,x+R,y+R],lo-90,hi-90,fill=HOT,width=int(6*S))
  c.dash(o,pol(o,a0,L));c.ln(o,pol(o,a1,L*.96),2.2,HOT);c.ci(o,4,HOT)
  if lab:c.tx(c.at(pol(o,a0,lr or L+16)),lab,z=14)
  if txt or v>=mn:c.tx(c.at(pol(o,(a0+a1)/2,tr or r+27)),txt or f'{round(v)}°',INK,24)
def view(c,t):c.tx((14,24),vcut(t),z=15,a='lm')
def plate(c,q,r=26):c.ci(q,r,CB);c.ci(q,r*.72,EQ);c.ci(q,r*.28,EQL)
