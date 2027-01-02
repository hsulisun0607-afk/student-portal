from base import *
def stick(c,a,b):c.ln(a,b,4.5,'#b8864b')
# ── FMS ──
def ds(u):
  c=C(1,4,8);ground(c);t=rep(u);an=(232,300);hip=mix((231,178.3),(206.5,258),t);sh=pol(hip,mix(2,24,t),84);hd=pol(sh,mix(4,9,t),33);b=mix((234,26),(243,108),t)
  leg(c,(hip[0]+4,hip[1]),(an[0]+7,an[1]-3),1);arm(c,sh,(b[0]+3,b[1]),1,el=mix(sh,b,.52));leg(c,hip,an);torso(c,hip,sh,hd);arm(c,sh,b,el=mix(sh,b,.52));c.ci(b,5,'#b8864b')
  if t>.9:c.dash((150,252),(290,252),2.2,HOT)
  view(c,'側面・長棍舉過頭');c.tx((464,24),'腳跟不離地',z=15,a='rm');return c
def hs(u):
  c=C(1,20,6);ground(c);x,y,p,lx,ly=keys(u,[(0,232,300,0,0,0),(.08,232,300,0,0,0),(.15,224,262,-4,0,0),(.26,234,206,-10,1,0),(.38,272,206,-14,4,1),(.5,273,300.5,-24,12,5.4),(.64,273,300.5,-24,12,5.4),(.76,272,206,-14,4,1),(.86,234,206,-10,1,0),(.94,224,262,-4,0,0),(1,232,300,0,0,0)]);an=(224,300)
  hip=(222+lx,178.6+ly);sh=pol(hip,1,84);hd=pol(sh,4,33);c.box(250,246,254,314,EQL);leg(c,hip,an,1);c.ci((252,250),4.5,HOT)
  leg(c,(hip[0]+2,hip[1]),(x,y),pitch=p);torso(c,hip,sh,hd);b=(sh[0]-11,sh[1]-7);arm(c,sh,b,el=(sh[0]-9,sh[1]+33));c.ci(b,5,'#b8864b')
  if .5<=u<=.64:
    for d in(-1,1):c.ln((266+d*9,318),(266+d*15,324),2.4,HOT)
    c.ln((266,319),(266,327),2.4,HOT);X,Y=c.at((310,296));c.tx((X,Y),'腳跟點地',SHF,18,'lm')
  view(c,'側面・長棍扛肩');c.tx(c.at((330,250)),'線＝膝下高度',z=14);return c
def il(u):
  c=C(1,10,6);ground(c);c.box(140,309,330,315,'#b8864b',1);t=rep(u);f=(286,296);r=mix((194,287),(194,282),t);hip=mix((240,186),(235,240),t);sh=pol(hip,0,84);hd=pol(sh,3,33)
  leg(c,hip,r,1,pitch=mix(32,48,t));leg(c,(hip[0]+2,hip[1]),f);bx=hip[0]-17
  a2=(bx,hip[1]-6);arm(c,(sh[0]-2,sh[1]),a2,1,el=(sh[0]-34,sh[1]+40));torso(c,hip,sh,hd);stick(c,(bx,hd[1]-34),(bx,hip[1]+16));a1=(bx,hd[1]+18);arm(c,sh,a1,el=(sh[0]+22,sh[1]-28))
  view(c,'側面・長棍貼背');c.tx((464,24),'後膝碰到前腳跟後方',z=15,a='rm');return c
def sm(u):
  from rom import back
  c=C(1.25,-60,-44);ground(c);t=rep(u,.1,.25,.4,.2);x,sy,hy=240,116,198;hi,lo=back(c,x,sy,hy,t,1)
  if t>.9:
    for q in(hi,lo):c.dash((q[0]+10,q[1]),(x+66,q[1]),2,INK)
    c.ln((x+62,hi[1]+2),(x+62,lo[1]-2),3.4,HOT);X,Y=c.at((x+69,(hi[1]+lo[1])/2));c.tx((X,Y),'兩拳距離',INK,20,'lm')
  # 手掌長怎麼量：手腕橫紋到中指指尖（Jacob 2027-01-02 21:32 說看不懂後加的）
  o,R=(84,128),62;c.d.ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],fill='#ffffff');z=C(3.6,o[0]-10-360,o[1]+34-360,bg='#ffffff');z.limb((100,122),(100,99),10,9.6,SK)
  for d,l in((-4.3,15),(-1.45,17.6),(1.45,16.8),(4.2,13.6)):z.limb((100+d*.95,92),(100+d*1.25,100-l-1.5),3.2,2.5,SK)
  z.blob([(95.2,101),(94.6,95),(94.6,89),(97,87.6),(103,87.6),(105.2,89),(105.6,95),(104.8,101)],SK,3);z.limb((104,97),(109,91),4.2,3.2,SK);z.limb((109,91),(110.6,87.6),3.2,2.6,SK);z.ln((95.8,100.4),(104.4,100.4),.7,'#b9744f')
  z.dash((89,100.4),(95.4,100.4),.7,INK);z.dash((89,79.7),(97,79.7),.7,INK);z.ln((90,79.9),(90,100.2),1.2,HOT)
  m=Image.new('L',c.im.size,0);ImageDraw.Draw(m).ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],fill=255);c.im.paste(z.im,(0,0),m);c.d.ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],outline=EQL,width=4*S);c.tx((o[0],o[1]+R+20),'1 個手掌',INK,20)
  view(c,'從背後看・兩手握拳');return c
def as_(u):
  from rom import lie,straight,body,HP,SD
  c=C(1.28,-112,-67);ground(c);v=78*rep(u);lie(c);a=90-v;k=pol(HP,a,62);an=pol(k,a,60);top=118
  for x,l in((HP[0]+31,'大腿中點'),(HP[0]+64,'膝蓋')):c.dash((x,top),(x,268),2);X,Y=c.at((x,278));c.tx((X+(6 if l[0]=='大' else -6),Y),l,z=14,a='rm' if l[0]=='大' else 'lm')
  for x,l in((HP[0]-13,'3 分'),(HP[0]+47.5,'2 分'),(HP[0]+86,'1 分')):X,Y=c.at((x,top-12));c.tx((X,Y),l,INK if l[0]!='3' else '#c43f1f',13)
  straight(c,1);leg(c,HP,an,k=k,pitch=-82-v);body(c);sarm(c,SD,92,th=-1);c.ci(an,5,HOT)
  view(c,'側面・膝蓋伸直抬腿');c.tx((464,24),'看腳踝超過哪條線',z=15,a='rm');return c
def tp(u):
  c=C(1.15,-50,-50);ground(c);t=rep(u);an=(378,289);a=mix(-91,-76,t);hip=pol(an,a,122);sh=pol(hip,a,84);hd=pol(sh,a-3,33);h=(144,307);o=(0,-(13 if 0 else 0))
  w=(h[0]+8,h[1]-4);el=mix(sh,w,.5);el=(el[0]+5*(1-t),min(el[1],300)-2*(1-t));c.limb((sh[0]+5,sh[1]-2),(el[0]+6,el[1]-1),13,11,SKF);c.limb((el[0]+6,el[1]-1),(w[0]+6,w[1]-1),11,9,SKF)
  k=pol(an,a,60);shank(c,k,an);foot(c,an,90,flip=1);thigh(c,hip,k);torso(c,hip,sh,hd,-1);arm(c,sh,w,el=el);ohand(c,(w[0]-2,w[1]+3),-90,th=0,wide=.55)
  if t>.9:c.ln(an,sh,2.4,'#ffffff')
  view(c,'側面・從趴著整個推起');c.tx((464,24),'身體一直線，腰不下沉',z=15,a='rm');return c
def rs(u):
  c=C(1.1,-30,-26);ground(c);e,=keys(u,[(0,0),(.08,0),(.28,1),(.4,1),(.58,-1),(.7,-1),(.92,0),(1,0)]);hip=(292,242);sh=(210,234);hd=(178,228)
  arm(c,(sh[0]+4,sh[1]),(sh[0]+4,304),1,el=(sh[0]+6,270));ohand(c,(sh[0]+3,305),-90,1,0,.6);k=(294,303);shank(c,k,(351,290),1);foot(c,(351,290),88,SHOEF,1);thigh(c,(hip[0]+2,hip[1]),k,1)
  # 手肘和膝蓋各留一半厚度，剛好碰到、不重疊
  M=ik(hip,sh,69,46,-1)[0];M=M if M[1]>hip[1] else ik(hip,sh,69,46,1)[0];T=lambda o:math.degrees(math.atan2(M[0]-o[0],o[1]-M[1]))%360;tk,te=T(hip),T(sh)
  if e>=0:ta,sa,ua,fa=mix(180,88,e),mix(77,90,e),180+e*96,180+e*96
  else:ta,sa,ua,fa=mix(180,tk,-e),mix(77,101,-e),mix(180,te,-e),mix(180,te+62,-e)
  an0=pol(hip,ta,62);an=pol(an0,sa,58)
  if an[1]>290:an=(an0[0]+math.sqrt(58**2-(290-an0[1])**2),290)
  shank(c,an0,an);foot(c,an,mix(90,92,abs(e)),flip=1);thigh(c,hip,an0);torso(c,hip,sh,hd,-1);el=pol(sh,ua,40);h=pol(el,fa,34);ha=mix(270,fa,min(1,e*1.5 if e>0 else -e*3));h=(h[0],min(h[1],304-11*max(0,-math.cos(math.radians(ha)))));arm(c,sh,h,el=(el[0],min(el[1],300)));ohand(c,h,ha,th=0,wide=.7)
  if e<-.9:c.ci(M,4.5,HOT)
  view(c,'側面・同側手腳');c.tx((464,24),'手肘剛好碰膝蓋' if e<-.5 else '伸直' if e>.5 else ' ',z=20,a='rm');return c
# ── 肌力 ──
def sq(u):
  c=C(1.05,-14,-12);ground(c);t=rep(u);an=(232,300);hip=mix((234,178.3),(206.1,252.1),t);sh=pol(hip,math.degrees(math.asin((mix(244.2,250,t)-hip[0])/84)),84);hd=pol(sh,mix(6,16,t),33);b=(sh[0]-10,sh[1]-4)
  leg(c,(hip[0]+4,hip[1]),(an[0]+7,an[1]-3),1);leg(c,hip,an);torso(c,hip,sh,hd);arm(c,sh,(b[0]+3,b[1]+3),el=pol(sh,180+mix(6,38,t)*.55+14,38));plate(c,b)
  if t>.9:c.dash((150,252),(306,252),2.2,HOT);c.tx((100,214),'大腿和地面平行',z=14)
  view(c,'側面');c.gx((240,346),'以槓鈴示意',INK,14);return c
def bp(u):
  c=C(1.2,-80,-50);ground(c);t=rep(u);hip=(262,234);sh=(178,232);hd=(145,229);b=mix((182,150),(200,202),t);c.box(118,249,290,261,BED,4)
  for x in(140,268):c.box(x-4,260,x+4,314,EQ)
  leg(c,(hip[0]+3,hip[1]),(330,299),1,k=(322,240));leg(c,hip,(322,302),k=(318,243));el=ik(sh,b,42,40,1)[0]
  arm(c,(sh[0]+2,sh[1]),(b[0]+2,b[1]),1,el=(el[0]+2,el[1]));torso(c,hip,sh,hd);arm(c,sh,b,el=el);plate(c,b,24);view(c,'側面');c.gx((240,346),'以槓鈴示意',INK,14);c.tx((464,24),'槓碰到胸口再推直',z=15,a='rm');return c
def dl(u):
  c=C(1.05,-14,-12);ground(c);t=1-rep(u,.14,.34,.24,.26);an=(226,300);hip=mix((227,178.3),(180,232),t);ta=mix(2,64,t);sh=pol(hip,ta,84);hd=pol(sh,mix(4,50,t),33);b=mix((247,176),(255,288),t)
  leg(c,(hip[0]+4,hip[1]),(an[0]+7,an[1]-3),1);leg(c,hip,an);torso(c,hip,sh,hd);el=mix(sh,b,.52);plate(c,b);arm(c,sh,b,el=el);view(c,'側面');c.gx((240,346),'以槓鈴示意',INK,14);c.tx((464,24),'背保持平',z=15,a='rm');return c
def gr(u):
  c=C(1.1,-90,-36);ground(c);t=rep(u);hip=(190,238);c.box(156,251,224,262,EQ,4)
  for z in(164,216):c.box(z-4,260,z+4,314,EQ)
  for f,o in((1,5),(0,0)):leg(c,(hip[0]+o,hip[1]-o/2),(252+o,302-o/2),f,k=(252+o,239-o/2))
  sh=pol(hip,0,84);hd=pol(sh,4,33);torso(c,hip,sh,hd);el=(sh[0],sh[1]+40);h=(el[0]+38,el[1]);c.box(h[0]+2,h[1]-11,h[0]+12,h[1]+13,CB,2);c.ci((h[0]+7,h[1]-14),8,EQ);arm(c,sh,h,el=el);c.limb(h,(h[0]+9,h[1]),11,11,SK)
  # 右邊放大看手
  o=(352,190);z=C(1,0,0);z.im=c.im;z.d=c.d;R=100
  lay=C(1,0,0,bg='#ffffff');d=lay;W0=(o[0]-8,o[1]+22);q=5*t
  d.box(o[0]-130,0,o[0]+130,400,'#ffffff',0);d.limb((o[0]-130,W0[1]),(W0[0]-34,W0[1]),44,34,SK)
  d.box(o[0]-20,o[1]-34,o[0]-9,o[1]+74,CB,4);d.box(o[0]-20,o[1]+64,o[0]+44,o[1]+76,CB,4);d.box(o[0]-20,o[1]-36,o[0]+44,o[1]-24,CB,4);d.box(o[0]+33,o[1]-34,o[0]+44,o[1]+74,CB,4);d.box(o[0]+15-q,o[1]-20,o[0]+25-q,o[1]+62,EQL,4)
  d.ci((o[0]+12,o[1]-58),25,EQ);d.ci((o[0]+12,o[1]-58),20,'#ffffff');d.ln((o[0]+12,o[1]-58),pol((o[0]+12,o[1]-58),-120+200*t,15),3.4,SH);d.ci((o[0]+12,o[1]-58),3,INK)
  # 手：從手背這一側看。拇指在上面，四根手指從指節往前包住握把
  P=lambda x,y:(W0[0]+x,W0[1]+y);LN='#cf8f6b'
  d.limb(P(-26,-10),P(-4,-25),19,16,SKF);d.limb(P(-4,-25),P(17-q,-29),15,11.5,SKF);d.limb(P(11-q,-31),P(17-q,-31.6),4.6,3.8,'#e9c3ab')
  for (y0,y1,l,a,b) in((20,24,26,12.5,10.5),(8,10,28,14,12),(-5,-4.5,30,14.5,12.5),(-18,-18,27,14.5,12.5)): # 小指到食指，上面的蓋住下面的
    e=P(l-q,y1);d.limb(P(2,y0),e,a+1.8,b+1.8,LN);d.limb(P(2,y0),e,a,b,SK);d.ci((e[0]+b*.12,e[1]),b*.34,'#d89a75');d.ci((e[0]-b*.12,e[1]-.3),b*.34,SK)
  d.blob([P(-46,-17),P(-28,-19),P(-12,-24),P(0,-25),P(5,-18),P(6,-5),P(6,8),P(4,20),P(-2,26),P(-14,24),P(-30,18),P(-46,17)],SK,3)
  for y in(-18,-5,8,20):d.ln(P(4,y-2.4),P(4.8,y),1.3,'#d89a75');d.ln(P(4.8,y),P(4,y+2.4),1.3,'#d89a75')
  m=Image.new('L',c.im.size,0);ImageDraw.Draw(m).ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],fill=255);c.im.paste(lay.im,(0,0),m);c.d.ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],outline=EQL,width=4*S)
  X,Y=c.at((h[0]+17,h[1]));c.d.line([(X*S,Y*S),((o[0]-R+1)*S,(o[1]-6)*S)],fill=EQL,width=3*S);c.tx((o[0],56),f'{round(42*t)} kg',INK,30);c.tx((o[0],318),'用力握到底' if t>.5 else '手肘 90 度',z=16);view(c,'側面・坐姿');return c
# ── 跳躍 ──
def jb(c,x,y,d,pitch=0):
  # d＝蹲的深度 0–1，y＝離地高度
  an=(x,301-y-7*min(1,pitch/48));hip=(x-2-30*d,an[1]-121.8+54.8*d);sh=pol(hip,2+34*d,84);hd=pol(sh,4+12*d,33)
  leg(c,(hip[0]+3,hip[1]),(an[0]+5,an[1]-2),1,pitch=pitch);leg(c,hip,an,pitch=pitch);torso(c,hip,sh,hd);h=mix(hip,sh,.16);arm(c,sh,(h[0]+4,h[1]),el=(mix(sh,h,.5)[0]-26,mix(sh,h,.5)[1]+2));return hd
def jump(kind):
  K=dict(cmj=[(0,0,0),(.2,0,0),(.285,0,1),(.33,0,0),(.43,62,0),(.53,0,0),(.58,0,.5),(.72,0,0),(1,0,0)],sj=[(0,0,0),(.06,0,0),(.2,0,1),(.5,0,1),(.54,0,0),(.63,56,0),(.72,0,0),(.765,0,.45),(.88,0,0),(1,0,0)])[kind]
  def f(u):
    c=C(.94,14,34);ground(c);y,d=keys(u,K)
    for a,b in zip(K,K[1:]):
      if a[0]<=u<=b[0] and (a[1]>0 or b[1]>0):q=(u-a[0])/(b[0]-a[0]);y=b[1]*(1-(1-q)**2) if b[1]>0 else a[1]*(1-q*q);d=0
      elif a[0]<=u<=b[0] and a[2]==1 and b[2]==0:d=1-((u-a[0])/(b[0]-a[0]))**1.5 # 蹬地越來越快
    jb(c,226,y,d,48*min(1,y/16))
    if y>3:
      c.dash((270,309),(330,309),2);c.dash((270,309-y),(330,309-y),2);c.ln((312,309),(312,309-y),3,HOT);X,Y=c.at((326,309-y/2));c.tx((X,Y),'高度',INK,22,'lm')
    view(c,'側面・手插腰');t='蹲下馬上跳' if kind=='cmj' else '停住 2–3 秒' if .2<u<.5 else '直接往上跳' if u>=.5 else '先蹲好'
    c.tx((464,24),t,z=20,a='rm');return c
  return f
def dj(u):
  c=C(.92,28,38);ground(c);c.box(96,270,176,314,EQ,2);c.gx(c.at((136,292)),'箱子','#ffffff',15)
  tip='一腳往前跨出' if u<.28 else '雙腳一起落地' if u<.39 else '馬上一起往上跳' if u<.65 else ' ';G=.35
  if u<G: # 跨出去、落下；兩腳分開畫
    A=(164,142,4,206,250,-4,147,254,12);Z=(218,182.5,4,222,301,0,227,299,0)
    if u<=.27:hx,hy,ln,nx,ny,np,fx,fy,fp=keys(u,[(0,138,135.3,2,140,257,0,145,255,0),(.07,138,135.3,2,140,257,0,145,255,0),(.17,142,137,2,176,238,-8,145,255,0),(.27,*A)])
    else: # 下落：高度照自由落體（時間平方），兩腳在空中並攏
      q=(u-.27)/(G-.27);w=q*q;B=[mix(a,b,q) for a,b in zip(A,Z)];hx,hy,ln,nx,ny,np,fx,fy,fp=B;hy=mix(A[1],Z[1],w);ny=mix(A[4],Z[4],w);fy=mix(A[7],Z[7],w);np=mix(-4,26,math.sin(math.pi*q));fp=mix(12,0,q)+22*math.sin(math.pi*q)
    hip=(hx,hy);sh=pol(hip,ln,84);hd=pol(sh,ln+3,33);leg(c,(hx+3,hy),(fx,fy),1,pitch=fp);leg(c,hip,(nx,ny),pitch=np);torso(c,hip,sh,hd);h=mix(hip,sh,.16);m=mix(sh,h,.5);arm(c,sh,(h[0]+4,h[1]),el=(m[0]-26,m[1]+2))
  else:
    K=[(G,222,0,.05),(G+.035,222,0,.4),(G+.065,222,0,0),(G+.165,224,66,0),(G+.27,226,0,0),(G+.33,226,0,.45),(G+.45,226,0,0),(1,226,0,0)];x,y,d=keys(u,K)
    if G+.065<u<G+.165:q=(u-G-.065)/.1;y=66*(1-(1-q)**2)
    if G+.165<=u<G+.27:q=(u-G-.165)/.105;y=66*(1-q*q)
    jb(c,x,y,d,40*min(1,y/16))
    if y>3:c.dash((284,309),(344,309),2);c.dash((284,309-y),(344,309-y),2);c.ln((326,309),(326,309-y),3,HOT);X,Y=c.at((340,309-y/2));c.tx((X,Y),'高度',INK,22,'lm')
  view(c,'側面・手插腰');c.tx((464,24),tip,z=20,a='rm');return c
# ── 跑步 ──
def runner(p,walk=0,amp=1):
  # 面向右的跑者，回傳透明圖；p＝步態週期
  c=C(.62,-62,-22,None,(150,190));b=0 if walk else amp*9*(.5-.5*math.cos(4*math.pi*(p-.17)));hip=(220,188-b);sh=pol(hip,4 if walk else 2+11*amp,84);hd=pol(sh,8 if walk else 4+8*amp,33)
  def st(q):
    q%=1;A,Bk=(34,-34) if walk else (38,-60)
    if not walk: # 著地只佔三分之一，其餘時間腳在空中：先往後踢高、再往前帶
      if q<.34:w=q/.34;return(hip[0]+mix(A,Bk,w),300-7*max(0,w-.6)/.4),max(0,w-.55)*100
      a,dy,pt=keys((q-.34)/.66,[(0,Bk,7,45),(.3,-62,72,78),(.62,20,62,30),(.84,58,26,-6),(1,A,0,-8)]);return(hip[0]+a,300-dy-b*.6),pt
    if q<.5:
      w=q/.5;y=300;return(hip[0]+mix(A,Bk,w),y-(0 if walk else 6*abs(w-.5)*2*(w>.5))),max(0,w-.6)*90
    w=(q-.5)/.5;return(hip[0]+mix(Bk,A,ez(w)),300-(18 if walk else 66)*math.sin(math.pi*w)**.8*(1.0 if w<.5 else .8)),mix(50,-8,w)
  st0=st
  def st(q):
    f,t=st0(q);return(mix(hip[0]+2,f[0],amp),mix(301,f[1],amp)),t*amp
  def am(q,far):
    a=(24 if walk else 50)*math.cos(2*math.pi*(q if walk else q-.05))-(0 if walk else 8);a*=amp;e=pol(sh,180-a,38);arm(c,sh,pol(e,180-a-(25 if walk else 12+76*amp),34),far,el=e)
  am(p,1);a,t=st(p+.5);leg(c,hip,a,1,pitch=t);a,t=st(p);leg(c,hip,a,0,pitch=t);torso(c,hip,sh,hd);am(p+.5,0);return c.im
def put(c,x,y,p,dr=1,walk=0,z=1,amp=1): # x,y＝腳底中心（畫面座標），z＝縮放
  im=runner(p,walk,amp);f=max(.22,abs(dr));im=im.resize((max(1,int(im.width*z*f)),int(im.height*z)),Image.LANCZOS) if z!=1 or f<1 else im
  if dr<0:im=im.transpose(Image.FLIP_LEFT_RIGHT)
  cx=(220*.62-62)*S*z*f;cx=cx if dr>0 else im.width-cx;c.im.paste(im,(int(x*S-cx),int(y*S-(309*.62-22)*S*z)),im);c.d=ImageDraw.Draw(c.im)
def fade(f,at=.93): # 最後一小段淡回第一格，重播時不會跳
  def g(u):
    c=f(u)
    if u>at:c.im=Image.blend(c.im.convert('RGB'),f(0).im.convert('RGB'),ez((u-at)/(1-at)))
    return c
  return g
def line(c,x,t='',y0=250,y1=336,col='#ffffff'):c.d.line([(x*S,y0*S),(x*S,y1*S)],fill=col,width=5*S);c.gx((x,y1+12),t,INK,14) if t else 0
def track(c,y=262):c.d.rectangle([0,y*S,W*S,H*S],fill=GR)
def sp(u):
  c=C();track(c,250);line(c,90,'起點',250,330);line(c,350,'終點',250,330,HOT);t=max(0,min(1,(u-.1)/.76));x=mix(78,452,t**1.25);put(c,x,300,.12+t*7,z=.5,amp=min(1,t/.08)*min(1,max(.35,(1-t)/.12)))
  c.tx((240,60),f'{3.1*min(1,max(0,(x-78)/272)):.1f} 秒',INK,34);c.tx((240,98),'過終點線才減速',z=16);c.gx((220,342),'22.75 m',INK,14);return c
def pa(u):
  c=C();track(c,250);L,M,R=76,240,404
  for x in(L,M,R):line(c,x,'',250,326)
  c.gx((M,338),'中線',INK,14);c.gx((158,338),'4.57 m',INK,14);c.gx((322,338),'4.57 m',INK,14)
  A=R-10;B=L+10;x,g=keys(u,[(0,M,0),(.1,M,0),(.3,A,A-M),(.66,B,A-M+A-B),(.88,M,2*(A-M)+A-B-(B-L)*0+0),(1,M,2*(A-M)+A-B)]);tot=2*(A-M)+A-B
  tr=lambda q,w=.035:max(-1,min(1,(u-q)/w));dr=-tr(.3) if u<.48 else tr(.66);amp=min(1,max(0,(u-.1)/.05),max(0,(.9-u)/.06));amp*=max(.45,min(1,min(abs(u-.3),abs(u-.66))/.05))
  put(c,x,300,.12+7*g/tot,dr,amp=amp)
  c.tx((240,48),'① 往一側 4.57 m' if u<.3 else '② 折返 9.14 m' if u<.66 else '③ 回中線 4.57 m',INK,24);c.tx((240,82),'每條線都要碰到',z=16);return c
def shut(c,u,laps,L=70,R=410,m=10): # 來回跑：位置、朝向（轉身時連續）、第幾段、累計段數
  q=min(u,.9999)*laps;n=int(q);w=q-n;v=w*w*(3-2*w)*.35+w*.65;d=1 if n%2==0 else -1;T=.07;dr=d*min(1,w/T,(1-w)/T);return(mix(L+m,R-m,v) if d>0 else mix(R-m,L+m,v)),(dr or .01*d),n,n+v
def s300(u):
  c=C();track(c,250);line(c,60,'起點',250,330);line(c,420,'',250,330);c.gx((240,342),'22.86 m（25 碼）',INK,14);x,d,n,g=shut(c,u,12,60,420);put(c,x,300,.12+g*2,d,z=.5)
  c.tx((240,48),f'第 {n//2+1} 趟來回',INK,26);c.tx((240,84),'來回 6 趟，腳要碰線',z=16);return c
def ift(u):
  F=.6;c=C();L,T,R,B=34,118,446,318;c.d.rectangle([0,96*S,W*S,H*S],fill=GR);c.d.rectangle([L*S,T*S,R*S,B*S],fill='#dcb083');ln=lambda *p:c.d.line([(a*S,b*S) for a,b in p],fill='#ffffff',width=3*S)
  ln((240,T),(240,B));M=(T+B)/2;rr=26;c.d.ellipse([(240-rr)*S,(M-rr)*S,(240+rr)*S,(M+rr)*S],outline='#ffffff',width=3*S)
  for x,s in((L,1),(R,-1)):
    c.d.rectangle([min(x,x+s*84)*S,(M-35)*S,max(x,x+s*84)*S,(M+35)*S],outline='#ffffff',width=3*S,fill='#cf9c6b');q=x+s*84;c.d.arc([(q-26)*S,(M-26)*S,(q+26)*S,(M+26)*S],-90 if s>0 else 90,90 if s>0 else 270,fill='#ffffff',width=3*S)
    bx=x+s*22;rr=92;c.d.arc([(bx-rr)*S,(M-rr)*S,(bx+rr)*S,(M+rr)*S],-76 if s>0 else 104,76 if s>0 else 256,fill='#ffffff',width=3*S);c.d.line([(x*S,(M-89)*S),((bx+s*23)*S,(M-89)*S)],fill='#ffffff',width=3*S);c.d.line([(x*S,(M+89)*S),((bx+s*23)*S,(M+89)*S)],fill='#ffffff',width=3*S)
    c.d.line([((x+s*16)*S,(M-10)*S),((x+s*16)*S,(M+10)*S)],fill=INK,width=3*S);c.ci((x+s*22,M),5,SH)
  # A、C＝底線，B＝中線（14 m）；線旁邊 3 公尺是緩衝區，嗶聲響時要在區裡（A、C 在場內側，B 兩側都有）
  m=(R-L)/28;ov=Image.new('RGBA',c.im.size,(0,0,0,0));od=ImageDraw.Draw(ov);Z=[(L,L+3*m),(240-3*m,240+3*m),(R-3*m,R)]
  # 一輪：A→B→C→B→A，每一段一聲嗶；最後往前走到最近的線
  q=min(u/F,1)*4.5 if u<F else 4.5;n=int(q);w=q-n;N=[L+4,240,R-4,240,L+4,240];x=mix(N[n],N[n+1],w) if u<F else mix(mix(N[4],N[5],.5),N[5],min(1,(u-F)/.35));d=1 if N[n+1]>N[n] else -1;e=abs(x-(R-4))/14 if n in(1,2) else abs(x-(L+4))/14 if n>=3 else 9;d=d*max(.01,min(1,e))
  hit=(0,1,2,1,0)[n] if u<F and w<.21 else -1
  for i,(a,b) in enumerate(Z):od.rectangle([a*S,T*S,b*S,B*S],fill=(255,194,26,215 if i==hit else 95))
  c.im.paste(ov,(0,0),ov);c.d=ImageDraw.Draw(c.im)
  for a in(L,240,R):c.d.line([(a*S,T*S),(a*S,B*S)],fill='#ffffff' if a==240 else INK,width=5*S)
  ln((L,T),(R,T));ln((L,B),(R,B))
  for a,t,g in((L,'A','底線'),(240,'B','中線'),(R,'C','底線')):c.ci((a,T-13),12,INK);c.gx((a,T-14),t,'#ffffff',17);c.gx((min(max(a,40),440),B+13),g,INK,13)
  c.gx((137,B+13),'14 m',INK,13);c.gx((343,B+13),'14 m',INK,13);put(c,x,M+18,.12+3*q if u<F else (u-F)*12,d if u<F else 1,0 if u<F else 1,.34)
  if u<F and w<.5:c.gx((min(max(N[n],L+28),R-28),T+24),'嗶！',INK,24)
  c.tx((240,30),'跑 30 秒：A→B→C→B→A' if u<F else '走 15 秒',INK,22);c.tx((240,64),'嗶聲響時，人要在黃色區裡（線旁邊 3 公尺）' if u<F else '往前走到最近的線，從那裡開始下一級',z=14);return c
def gasp(m,b): # 跑完：m 0＝站直、1＝彎腰雙手扶膝蓋；b＝呼吸起伏
  c=C(.62,-62,-22,None,(190,190));hip=(mix(220,192,m),mix(188,203,m)+b*1.5*m);ang=mix(2,66,m)-b*5*m;sh=pol(hip,ang,84);hd=pol(sh,mix(4,92,m)-b*9*m,33)
  f1,f2=(mix(222,218,m),301),(mix(222,232,m),mix(301,299,m));k2=leg(c,(hip[0]+3*m,hip[1]),f2,1);k1=ik(hip,f1,62,60,-1)[0]
  def am(k,far):
    e0=pol(sh,180,38);h0=pol(e0,168,34);h=mix(h0,(k[0]+3,k[1]-7),m);e=mix(e0,ik(sh,h,40,38,-1)[0],m);arm(c,sh,h,far,el=e)
  am(k2,1);leg(c,hip,f1);torso(c,hip,sh,hd);am(k1,0);return c.im,c.at(hd)
def r12(u):
  c=C();track(c,262);E1,E2=.52,.62;v=1680/E1;w=max(0,min(1,(u-E1)/(E2-E1)));s=v*min(u,E1)+v*(E2-E1)*(w-w*w/2);N=7
  for i in range(N):x=(i*80-s)%(N*80)-40;c.d.rectangle([x*S,318*S,(x+40)*S,323*S],fill='#ffffff')
  m=ez((u-E2)/.07) if u>E2 else 0
  if u<=E2:put(c,210,306,s/210,amp=1-ez(w))
  else:
    b=math.sin((u-E2)*2*math.pi*17);im,hd=gasp(m,b);cx=(220*.62-62)*S;ox,oy=int(210*S-cx),int(306*S-(309*.62-22)*S);c.im.paste(im,(ox,oy),im);c.d=ImageDraw.Draw(c.im);hx,hy=ox/S+hd[0],oy/S+hd[1]
    if m>.9:
      for n in range(3): # 汗滴、喘氣
        q=((u-E2)*13+n/3)%1;X,Y=hx-3+n*6,hy+11+q*(300-hy);r=2.6;c.d.ellipse([(X-r)*S,(Y-r)*S,(X+r)*S,(Y+r*1.5)*S],fill='#5bb3d6')
      if b<.2:
        for n in range(2):c.d.arc([(hx+14+n*8)*S,(hy-3)*S,(hx+30+n*8)*S,(hy+15)*S],-50,50,fill='#8fa3ab',width=int(2.4*S))
      c.tx((318,188),'呼…呼…' if b<.2 else '呼…',z=16)
  t=min(1,u/(E1+.03));c.d.rounded_rectangle([70*S,112*S,410*S,124*S],6*S,fill='#c3cfca');c.d.rounded_rectangle([70*S,112*S,(70+12+328*t)*S,124*S],6*S,fill=HOT);q=int(12*t*60+.001);col=SHF if t==1 else INK
  c.tx((140,44),'時間',z=14);c.tx((140,76),f'{q//60}:{q%60:02d}',col,30);c.tx((340,44),'跑了多遠',z=14);c.tx((340,76),f'{round(2480*t/10)*10} 公尺',col,30);c.gx((240,346),'12 分鐘內盡量跑遠' if t<1 else '時間到，停下來記距離',INK,14);return c
# ── 身體組成 ──
def body(u):
  c=C(1.02,-4,-4);ground(c);hip=(207,173);sh=pol(hip,1,84);hd=pol(sh,4,33);c.box(168,303,300,316,EQ,4);c.box(282,112,296,308,EQ,3)
  c.ln((289,150),(262,150),7,EQ);c.blob([(252,98),(262,94),(276,142),(266,146)],CB,1);c.ln((255,101),(266,141),3,'#dfe8ea')
  arm(c,(sh[0]+3,sh[1]),(258,172),1,el=(232,140));c.ln((256,176),(282,186),3,CB);c.ln((254,163),(262,181),6,CB)
  leg(c,(hip[0]+4,hip[1]),(213,293),1);leg(c,hip,(206,293.5));torso(c,hip,sh,hd);arm(c,sh,(250,178),el=(222,144));c.ln((246,169),(254,187),6,CB);c.ln((252,183),(282,196),3,CB);c.ci((250,178),5.5,SK)
  c.d.rounded_rectangle([330*S,112*S,450*S,124*S],6*S,fill='#c3cfca');c.d.rounded_rectangle([330*S,112*S,(342+108*u)*S,124*S],6*S,fill=HOT);c.tx((390,92),'測量中',z=15);view(c,'側面・人面對機器，站直不動');c.tx((14,54),'手臂離開身體',z=15,a='lm');return c
A=dict(ds=ds,hs=hs,il=il,sm=sm,tp=tp,rs=rs,sq=sq,bp=bp,dl=dl,gr=gr,cmj=jump('cmj'),sj=jump('sj'),dj=fade(dj),sp=fade(sp),pa=pa,ift=fade(ift,.96),r12=fade(r12,.965),s300=s300,mm=body)
A['as']=as_
