from base import *
# 仰臥：頭在左、腳在右
HP,SD,HD=(272,232),(188,232),(155,229)
def lie(c,prone=0,far=None,knees=0,x1=430,hx=None):
  table(c,112,x1,249)
  if far is not None:sarm(c,(SD[0]+2,SD[1]),far,1)
def body(c,prone=0):torso(c,HP,SD,HD,-1 if prone else 1)
def bent(c,far=1):
  if far:leg(c,(HP[0]+4,HP[1]-2),(352,238),1,pitch=8)
  leg(c,HP,(346,241),pitch=8)
def straight(c,far=0,pitch=-82):leg(c,HP if not far else (HP[0]+2,HP[1]-3),(HP[0]+121,HP[1]+(3 if not far else 0)),far,pitch=pitch)
def sfl(u):
  c=C(1.28,-107,-67);ground(c);v=170*rep(u);lie(c);bent(c);body(c);sarm(c,SD,90-v);gauge(c,SD,90,v,-1,r=52,L=96);view(c,'側面・仰臥');return c
def sex(u):
  c=C(1.28,-107,-67);ground(c);v=55*rep(u);lie(c,x1=384);pleg(c,91.5);body(c,1);sarm(c,SD,90-v);gauge(c,SD,90,v,-1,r=58,L=100,lab='');c.tx(c.at((330,196)),'0 度');view(c,'側面・俯臥');return c
def pleg(c,a=90,bend=0,far=0): # 趴著的腿：a＝大腿方向，bend＝膝蓋彎幾度；腳尖朝下、懸在床邊
  h=(HP[0]+(3 if far else 0),HP[1]-(2 if far else 0));k=pol(h,a,62);an=pol(k,a-bend,60);foot(c,an,58+(a-90)-bend,'#d5dcdf' if far else SHOE,1)
  c.limb(k,an,15,10,SKF if far else SK);c.limb(h,mix(k,an,.12),23,17,PTF if far else PT);return k,an
def bedtop(c,x=240,w=150):c.box(x-w/2,14,x+w/2,352,BED,10)
def fig(c,x,sy,hy,legs=(0,1),feet=None,back=0):
  front(c,x,hy,feet or((x-15,hy+120),(x+15,hy+120)),legs);fbody(c,x,sy,hy);fhead(c,(x,sy-32),back)
def sab(u):
  c=C(1,0,12);v=170*rep(u);bedtop(c);x,sy,hy=240,112,194;sarm(c,(x-24,sy+4),182);fig(c,x,sy,hy);o=(x+24,sy+4);sarm(c,o,180-v);gauge(c,o,180,v,-1,r=50,L=92,lr=104);view(c,'從上方看・仰臥');return c
def sad(u):
  c=C(1,0,0);ground(c);v=42*rep(u);x,sy,hy=240,108,190;sarm(c,(x-24,sy+4),186);fig(c,x,sy,hy,feet=((x-17,298),(x+17,298)));o=(x+24,sy+4);sarm(c,o,180+v);gauge(c,o,180,v,1,r=62,L=104,lab='');c.tx((x+50,sy+106),'0 度',a='lm');view(c,'正面・站姿');return c
def srot(sg,V):
  def f(u):
    c=C(1.25,-60,-60);ground(c);v=V*rep(u);lie(c);bent(c);body(c);o=(SD[0]+3,SD[1]-4);a=sg*v;w=pol(o,a,44)
    for d,l in((-4.6,13),(-1.6,15.5),(1.6,15),(4.6,12)):c.limb(pol(pol(w,a,5),a+90,d),pol(pol(w,a,5+l),a+90,d*1.25),3.6,3,SK)
    c.limb(pol(w,a,2),pol(w,a,8),11,12,SK);c.limb(pol(w,a+sg*-90,3),pol(pol(w,a,9),a+sg*-90,10),5,4,SKF)
    c.limb(o,w,15,9.5,SK);c.limb(pol(w,a,-5),pol(w,a,-3),11,11,CB);c.ci(o,12,SH);c.ci(o,8.5,SKF);c.ci(o,6,SK)
    gauge(c,o,0,v,sg,r=70,L=92,tr=88);m=pol(o,a,27);q=(o[0]-sg*46,o[1]-58);U=lambda a,b:c.ln(a,b,1.5,'#4c5a61');U((q[0],q[1]+9),m);c.ci(m,2.4,INK);X,Y=c.at(q);c.tx((X,Y),'前臂',INK,17);U((o[0],o[1]+4),(o[0],269));X,Y=c.at((o[0],279));c.tx((X,Y),'手肘（上臂朝向你）',z=14);view(c,'側面・仰臥');return c
  return f
def cross(c,cx=200):
  # 從頭頂看過去的仰臥身體
  c.box(cx-70,246,cx+38,258,BED,4)
  for x in(cx-50,cx+18):c.box(x-4,256,x+4,330,EQ)
  c.el((cx,222),44,24,SH);c.ci((cx,218),17,HAIR);c.ci((cx,200),4,SK);c.d.pieslice([*c.p((cx-16,202)),*c.p((cx+16,234))],215,325,fill=SK)
def shb(u):
  c=C(1.15,-20,-36);ground(c,330);v=32*rep(u);cx=190;o=(cx+40,222);sarm(c,(cx-40,222),-92);cross(c,cx);sarm(c,o,90+v);c.ci(o,9,SH);gauge(c,o,90,v,1,r=58,L=104,lr=122);view(c,'從頭頂看・仰臥');return c
def shd(u):
  c=C(1.15,-20,-20);ground(c,330);v=125*rep(u);cx=190;o=(cx+40,220);sarm(c,(cx-40,222),-92);cross(c,cx);sarm(c,o,90-v,b=-v);c.ci(o,9,SH);gauge(c,o,90,v,-1,r=54,L=100,lr=118,tr=84);view(c,'從頭頂看・仰臥');return c
# 胸椎
def chain(base,a12,a1,l=14):
  P=[base];q=base
  for i in range(6):
    a=a12*(i+1)/3 if i<3 else a12+(a1-a12)*(i-2)/3
    q=pol(q,a,l);P.append(q)
  return P
def stool(c,x,y):
  c.box(x-34,y,x+34,y+11,EQ,4)
  for z in(-24,24):c.box(x+z-4,y+9,x+z+4,314,EQ)
def sit(c,hip,far=0):
  for f,o in((1,5),(0,0)):leg(c,(hip[0]+o,hip[1]-o/2),(hip[0]+62+o,302-o/2),f,k=(hip[0]+62+o,hip[1]+1-o/2))
T1,T12='脖子根部','背腰交界'
def spine(sg,A12,A1):
  def f(u):
    c=C(1.15,-4,-46);ground(c);t=rep(u);a12,a1=sg*A12*t,sg*A1*t;hip=(200,238);stool(c,192,251);sit(c,hip);P=chain(hip,a12,a1);hd=pol(P[-1],a1*1.25+4,33);sh=P[-1]
    c.limb(mix(sh,hd,.15),mix(sh,hd,.65),11,10,SKF);c.limb(P[0],P[1],26,25,PT)
    for i in range(1,6):c.limb(P[i],P[i+1],24+i*1.2,25+i*1.2,SH)
    head(c,sh,hd);el=pol(sh,140+a1,36);arm(c,sh,pol(el,a1-62,30),el=el)
    for q,a,n,y in((P[6],a1,T1,128),(P[3],a12,T12,196)):
      w=pol(q,a-90,16);phone(c,w,a);x1,y1=c.at(pol(w,a-90,5));c.ln(((116-c.ox)/c.k,(y-c.oy)/c.k),((x1-c.ox)/c.k,(y1-c.oy)/c.k),1.4,'#7b8a92')
      c.tx((110,y-9),n,z=15,a='rm');c.tx((110,y+17),f'{abs(round(a))}°',INK,21,'rm')
    c.tx((390,84),'上面 − 下面',z=14);c.tx((390,110),f'{abs(round(a1))} − {abs(round(a12))} =',z=19);c.tx((390,146),f'{abs(round(a1))-abs(round(a12))}°',INK,32);view(c,'側面・坐姿，手機貼兩個地方');return c
  return f
def tlf(u):
  c=C(1.15,-36,-40);ground(c);t=rep(u);a12,a1=12*t,38*t;x=220;stool(c,x,249);P=chain((x,236),a12,a1)
  sh=P[-1];hd=pol(sh,a1*1.15,33);c.limb(mix(sh,hd,.1),mix(sh,hd,.65),12,11,SKF)
  for i in range(1,6):c.limb(pol(P[i],a1*i/6-90,12),pol(P[i],a1*i/6+90,12),22+i,22+i,SH);c.limb(P[i],P[i+1],38+i*2,40+i*2,SH)
  L,R=pol(sh,a1-90,24),pol(sh,a1+90,24)
  for q,z in((L,-1),(R,1)):
    e=pol(q,180+a1-z*16,36);c.limb(q,e,16,13,SH);c.ci(e,6,SK)
  c.limb(L,R,17,17,SH);c.limb((x-12,236),(x+12,236),26,26,PT);c.ci(hd,15.5,HAIR)
  for q,a,n,y in((P[6],a1,T1,118),(P[3],a12,T12,186)):
    phone(c,q,a);x1,y1=c.at(pol(q,a+90,5));c.ln(((358-c.ox)/c.k,(y-c.oy)/c.k),((x1-c.ox)/c.k,(y1-c.oy)/c.k),1.4,'#7b8a92');c.tx((364,y-9),n,z=15,a='lm');c.tx((364,y+17),f'{round(a)}°',INK,21,'lm')
  c.tx((400,236),f'{round(a1)} − {round(a12)} =',z=19);c.tx((400,270),f'{round(a1)-round(a12)}°',INK,32);view(c,'從背後看・坐姿，手機貼兩個地方');return c
def tro(u):
  c=C();ground(c);v=45*rep(u)
  # 側面：腳趾踩地、腳掌垂直地面，臀坐腳跟、前臂著地
  hip,sh=(76,264),(152,254);hd=(184,260);e=(152,302);c.limb(sh,e,14,11,SKF);c.limb(e,(184,304),11,8,SKF)
  foot(c,(62,287),90);c.limb((124,303),(64,289),15,10,SK);c.limb(hip,(124,300),24,18,PT);torso(c,hip,sh,hd,-1)
  t=v/45;e2=(mix(170,162,t),mix(288,216,t));c.limb(e2,(mix(174,174,t),mix(260,250,t)),11,8,SK);c.limb(sh,e2,15,11,SK);c.limb(sh,mix(sh,e2,.5),17,15,SH)
  # 從頭頂看：後面是兩邊的大腿和膝蓋
  X,Y=360,228;R=lambda r,w=0:pol(pol((X,Y),90-v,r),-v,w)
  for z in(-1,1):c.limb((X+z*20,304),(X+z*20,306),15,15,SKF);c.limb((X+z*12,Y+20),(X+z*19,296),23,20,PTF)
  a=R(-34);c.limb(a,(X-44,302),14,12,SKF);c.limb((X-44,304),(X-34,311),12,9,SKF);c.limb(R(-32),R(32),40,40,SH)
  s=R(36);e=pol(s,90-v+18,38);c.limb(e,(X+10,Y-6),11,9,SK);c.limb(s,e,15,11,SK);c.limb(s,mix(s,e,.5),17,15,SH);c.ci((X,Y+2),16,HAIR)
  phone(c,R(0,26),90-v);gauge(c,(X,Y),90,v,-1,r=74,L=94,lab='',txt=f'{round(v)}°' if v>8 else ' ',tr=100);c.tx((456,Y+14),'0 度',z=13)
  c.d.line([(226*S,40*S),(226*S,300*S)],fill='#c3cfca',width=2*S);c.gx((113,338),'側面');c.gx((353,338),'從頭頂看（手機在背上）');return c
# 髖
def hfl(u):
  c=C(1.28,-112,-67);ground(c);v=118*rep(u);lie(c);straight(c,1);a=90-v;k=pol(HP,a,62);an=pol(k,a+v*1.02,60);leg(c,HP,an,k=k,pitch=-82+v*.02+ (v>20)*0);body(c);sarm(c,SD,92);gauge(c,HP,90,v,-1,r=52,L=92,lab='');c.tx(c.at((396,206)),'0 度');view(c,'側面・仰臥');return c
def hex_(u):
  c=C(1.28,-112,-67);ground(c);v=20*rep(u);lie(c,x1=384);pleg(c,91.5,far=1);pleg(c,90-v);body(c,1);sarm(c,SD,92);gauge(c,HP,90,v,-1,r=92,L=130,lab='0 度',lr=158,tr=112);view(c,'側面・俯臥');return c
def hside(sg,V,other):
  def f(u):
    c=C(1.05,-12,8);v=V*rep(u);bedtop(c,240,170);x,sy,hy=240,84,166;T=pol((x+10,hy),180-sg*v,122);O=pol((x-10,hy),180+other*min(1,rep(u)*1+.0 if 0 else 1),122)
    sarm(c,(x-24,sy+4),188);sarm(c,(x+24,sy+4),172);fig(c,x,sy,hy,feet=(O,T));o=(x+12,hy);c.ln((x-20,hy-10),(x+20,hy-10),2.4,HOT);c.ci((x-20,hy-10),3.5,HOT);c.ci((x+20,hy-10),3.5,HOT)
    gauge(c,o,180,v,-sg,r=78,L=132,lab='',tr=104 if V>30 else 108);c.tx(c.at((x+12+(-sg if V>30 else 1)*0,hy+148)),'0 度',z=13);c.tx(c.at((x+36,hy-12)),'骨盆前方突起的連線',z=13,a='lm');view(c,'從上方看・仰臥');return c
  return f
def hrot(sg,V):
  def f(u):
    c=C(1.2,-48,-52);ground(c,330);v=V*rep(u);x,sy,hy=240,120,202;c.box(x-90,212,x+90,226,BED,4)
    for z in(-72,72):c.box(x+z-4,224,x+z+4,330,EQ)
    sarm(c,(x-24,sy+4),196,b=176);sarm(c,(x+24,sy+4),164,b=184);fbody(c,x,sy,hy);fhead(c,(x,sy-32));K=[(x-20,222),(x+20,222)]
    for i,(k,a) in enumerate(zip(K,(180,180-sg*v))):
      if i==0 and sg<0:an=(k[0],k[1]+50);col=SKF;c.limb(k,an,15,10,SKF)
      else:an=pol(k,a,62);c.limb(k,an,15,10,SK)
      b=pol(an,a,9);c.limb(an,b,11,12,SHOE);c.limb((x+(-10,10)[i],hy+2),k,25,21,PT if i else PTF)
    gauge(c,K[1],180,v,-sg,r=46,L=84,lab='',tr=74);c.tx(c.at((K[1][0],322)),'0 度',z=13);view(c,'正面・坐在床邊');return c
  return f
def kfl(u):
  c=C(1.28,-112,-67);ground(c);v=130*rep(u);lie(c,x1=384);pleg(c,91.5,far=1);k,_=pleg(c,91,v);body(c,1);sarm(c,SD,92)
  gauge(c,k,90,v,-1,r=36,L=84,lab='',tr=60);c.tx(c.at((k[0]+104,k[1]-2)),'0 度');view(c,'側面・俯臥');return c
def kex(u):
  c=C(1.28,-130,-67);ground(c);v=90*(1-rep(u));table(c,112,331,249);far=pol((HP[0]+65,HP[1]-2),178,58);leg(c,(HP[0]+3,HP[1]-2),far,1,k=(HP[0]+65,HP[1]-2));k=(HP[0]+62,HP[1]+1);an=pol(k,90+v,60);leg(c,HP,an,k=k,pitch=v-82);body(c);sarm(c,SD,92)
  gauge(c,k,90,v,1,r=40,L=84,lab='',txt=' ',tr=60);c.tx(c.at((k[0]+62,k[1]-16)),'0 度') if v>25 else 0;n=round(v);c.tx((400,84),f'−{n}' if n else '0',INK,32);c.tx((400,116),f'還差 {n} 度伸直' if n else '完全伸直',z=15);view(c,'側面・仰臥，小腿懸在床尾外');return c
# 踝
def adf(u):
  c=C(2.3,-640,-330);v=18*rep(u);c.box(100,240,352,250,BED,3);c.limb((270,228),(312,228),23,18,PT);c.limb((308,228),(370,228),16,11,SK);an=(372,228);foot(c,an,-90-v);gauge(c,an,0,v,-1,r=27,L=36,lab='',tr=42);c.tx(c.at((an[0]+9,an[1]-38)),'0 度',a='lm');view(c,'側面・仰臥，只看小腿和腳');c.tx((14,54),'自己用力把腳背往上勾',z=15,a='lm');return c
def apf(u):
  c=C(2.3,-640,-330);v=48*rep(u);c.box(100,240,352,250,BED,3);c.limb((270,228),(312,228),23,18,PT);c.limb((308,228),(370,228),16,11,SK);an=(372,228);foot(c,an,-90+v);gauge(c,an,0,v,1,r=27,L=36,lab='',tr=40);c.tx(c.at((an[0]-9,an[1]-37)),'0 度',a='rm');view(c,'側面・仰臥，只看小腿和腳');return c
def heel(sg,V):
  def f(u):
    c=C(1.5,-120,-60);v=V*rep(u);c.box(60,20,420,150,BED,6)
    for x,a,far in((196,0,1),(276,v*sg,0)):
      k=(x,60);an=(x,178);co=SKF if far else SK;e=pol(an,180+a,40);side=pol(e,90+a,(-1 if far else 1)*13)
      c.limb(mix(an,e,.55),(side[0],side[1]-2),14,11,'#d5dcdf' if far else '#cfd8dc');c.limb(k,(x,110),34,38,co);c.limb((x,110),an,38,17,co);c.limb((x,20),(x,62),44,38,PTF if far else PT);c.limb(mix(an,e,.2),e,20,24,'#d5dcdf' if far else SHOE)
    o=(276,178);c.ln((276,96),o,2.2,HOT);gauge(c,o,180,v,sg,r=52,L=66,lab='',tr=66);c.tx(c.at((276,265)),'0 度',z=13);c.tx(c.at((236,196)),'內側',z=14);c.tx(c.at((326,196)),'外側',z=14);view(c,'俯臥，從腳跟這面看');return c
  return f
# 背後摸：上臂也會動。t＝0 手還很遠，t＝1 上臂貼近耳朵、手摸到最低。前臂長度固定，手摸多低由上臂決定
def reach(x,sy,t,fist=0):
  def to(e,tx,L,up):
    d=tx-e[0];d=max(-L*.96,min(L*.96,d));return(e[0]+d,e[1]+up*math.sqrt(L*L-d*d))
  s1,s2=(x-22,sy+4),(x+22,sy+4);e1=pol(s1,mix(-46,-4,t),40);e2=pol(s2,180-mix(40,20,t),40)
  return s1,e1,to(e1,x-2,44 if fist else 56,1),s2,e2,to(e2,x+2,38 if fist else 46,-1)
def back(c,x,sy,hy,t,fist=0):
  fig(c,x,sy,hy,feet=((x-17,298),(x+17,298)),back=1);s1,e1,h1,s2,e2,h2=reach(x,sy,t,fist)
  for s,e,h in((s2,e2,h2),(s1,e1,h1)):
    L=math.dist(e,h);w=mix(e,h,(L-(6 if fist else 16))/L);c.limb(e,w,12,8.5,SKF);c.limb(e,w,10.5,7.5,SK)
    if fist:c.ci(h,8,SKF);c.ci(h,7,SK)
    else:c.limb(mix(e,h,(L-13)/L),mix(e,h,(L-7)/L),10,9,SK);c.limb(mix(e,h,(L-8)/L),h,8,5,SK)
    c.limb(s,e,17.5,14,SKF);c.limb(s,e,15,12,SK);c.limb(s,mix(s,e,.55),17.5,15.5,SHF)
  return h1,h2
def solve(x,sy,gap): # 找出兩手差 gap 時的姿勢
  a,b=0,1
  for _ in range(30):
    m=(a+b)/2;r=reach(x,sy,m)
    if r[5][1]-r[2][1]>gap:a=m
    else:b=m
  return a
def bs(u):
  c=C(1.25,-60,-44);ground(c);x,sy,hy=240,116,198;g,=keys(u,[(0,-9),(.1,-9),(.28,-5),(.42,-5),(.54,0),(.66,0),(.76,3),(.9,3),(1,-9)]);h1,h2=back(c,x,sy,hy,solve(x,sy,-g*1.65));n=round(g);X,Y=c.at((x+70,sy+14))
  c.tx((X+62,Y),f'{"−" if n<0 else ""}{abs(n)}',INK,36);c.tx((X+62,Y+34),f'還差 {-n} 公分' if n<0 else '剛好碰到' if n==0 else f'重疊 {n} 公分',z=16);view(c,'從背後看');c.tx((110,86),'左手上',z=15);c.tx((354,232),'右手下',z=15);return c
def th(u):
  c=C(1.28,-100,-67);ground(c);v=mix(12,-12,rep(u));table(c,112,292,249);k2=pol((HP[0]-2,HP[1]-3),-38,62);an2=pol(k2,112,54);leg(c,(HP[0]-2,HP[1]-3),an2,1,k=k2,pitch=20)
  a=90-v;k=pol(HP,a,62);an=pol(k,176,60);leg(c,HP,an,k=k,pitch=18);body(c);arm(c,SD,(k2[0]+10,k2[1]+6),sg=1)
  gauge(c,HP,90,abs(v),-1 if v>0 else 1,r=88,L=128,lab='',txt=' ',tr=100);c.tx(c.at((421,218)),'水平＝0',z=14);n=round(v);X,Y=c.at((392,150));c.tx((X,Y),f'{"−" if n<0 else "+" if n>0 else ""}{abs(n)}',INK,34);c.tx((X,Y+30),'低於水平' if n<0 else '高於水平' if n>0 else ' ',z=15);view(c,'側面・躺在床尾');return c
# 腕：側面看屈曲伸展，從上方看橈偏尺偏（右手掌心朝下，拇指在上面那側）
def hand(c,w,a):
  q=lambda l,d=0:pol(pol(w,a,l),a+90,d)
  return q
def wside(sg,V):
  def f(u):
    c=C(1.5,-110,-120);ground(c,330);v=V*rep(u);table(c,60,250,238,330);w=(266,222);c.limb((60,222),(150,222),30,28,SH);c.limb((140,222),w,25,16,SK)
    a=90+sg*v;k=pol(w,a,34);c.limb(w,k,16,15,SK);f1=pol(k,a+(14 if sg>0 else 4),20);c.limb(k,f1,13,10,SK);c.limb(f1,pol(f1,a+(26 if sg>0 else 8),16),10,8,SK);t=pol(w,a,14);c.limb(t,pol(t,a+22,24),10,8,SKF)
    gauge(c,w,90,v,sg,r=46,L=82,lr=98,tr=70);view(c,'側面・掌心朝下');return c
  return f
def wtop(sg,V):
  def f(u):
    c=C(1.5,-90,-150);v=V*rep(u);c.box(30,120,262,330,BED,6);w=(250,222);c.limb((40,222),(132,222),36,34,SH);c.limb((124,222),w,30,20,SK);a=90+sg*v
    q=lambda l,d:pol(pol(w,a,l),a+90,d)
    c.limb(q(12,-8),q(30,-22),11,10,SKF);c.limb(q(30,-22),q(46,-25),10,8,SKF)
    c.poly([q(0,-10),q(36,-16),q(36,16),q(0,10)],SK)
    for d,l in((-12.5,64),(-4.2,70),(4.2,66),(12.5,56)):c.limb(q(34,d),q(l,d*1.15),8.6,7,SK)
    gauge(c,w,90,v,sg,r=82,L=98,lr=112,tr=104);c.tx(c.at((300,132)),'拇指側',z=14);c.tx(c.at((300,312)),'小指側',z=14);view(c,'從上方看・右手掌心朝下');return c
  return f
# 頸椎
def cside(sg,V):
  def f(u):
    c=C(1.4,-50,-56);ground(c,314);v=V*rep(u);hip=(196,246);c.box(170,258,236,269,EQ,4);c.box(170,152,180,266,EQ,3);[c.box(z-4,266,z+4,314,EQ) for z in(177,229)];sh=(194,162);b=(194,146);hd=pol(b,sg*v,31)
    leg(c,hip,(262,310),k=(258,247));torso(c,hip,sh,pol(sh,0,33));c.ci((194,129),18.5,BG);c.ci(pol(sh,0,33),19.5,BG)
    c.limb((194,150),mix(b,hd,.6),12,11,SKF);c.limb((194,164),(194,166),30,30,SH);head(c,b,hd);arm(c,sh,(226,226),el=(192,204))
    gauge(c,b,0,v,sg,r=54,L=66,lab='',tr=76);c.tx(c.at((b[0]+(-22 if sg>0 else 22),b[1]-66)),'0 度',z=14);view(c,'側面・坐姿');return c
  return f
def cfront(u):
  c=C(1.5,-120,-44);v=40*rep(u);x,sy,hy=240,160,250;c.box(x-60,hy-4,x+60,hy+10,EQ,4);sarm(c,(x-24,sy+4),188);sarm(c,(x+24,sy+4),172);b=(x,sy-8);q=b
  N=[(x,sy+4),b]
  for i in range(1,5):q=pol(q,v*i/4,5.5);N.append(q)
  h=pol(q,v,15);N.append(pol(q,v,6))
  c.poly([(x-25,sy),(x+25,sy),(x+17,hy-8),(x-17,hy-8)],SH);c.limb((x-20,sy+3),(x+20,sy+3),14,14,SH);c.limb((x-11,hy-2),(x+11,hy-2),20,20,PT)
  for a,z in zip(N,N[1:]):c.limb(a,z,13,13,SKF)
  c.ci(h,15,SK);X,Y=c.p(h);r=16*c.k*S;c.d.pieslice([X-r,Y-r,X+r,Y+r],185+v,355+v,fill=HAIR)
  for e in(-5,5):c.ci(pol(pol(h,v+90,e),v+180,3),1.6,HAIR)
  gauge(c,b,0,v,1,r=58,L=76,lab='',tr=82);c.tx(c.at((x-20,b[1]-70)),'0 度',z=14);view(c,'正面・坐姿');c.tx((464,24),'肩膀不聳起來',z=15,a='rm');return c
def ctop(u):
  c=C(1.7,-168,-190);v=70*rep(u);o=(240,232);c.limb((196,238),(284,238),40,40,SH);c.ci(pol(o,v,25),5,SK);c.ci(o,25,SK);X,Y=c.p(o);r=25*c.k*S;c.d.pieslice([X-r,Y-r,X+r,Y+r],v-90+52,v-90+308,fill=HAIR);c.ci(o,17,HAIR)
  gauge(c,o,0,v,1,r=46,L=70,lr=80,tr=66);view(c,'從頭頂看・坐姿');c.tx((464,24),'肩膀不跟著轉',z=15,a='rm');return c
# 肘、前臂
def efl(u):
  c=C(1.5,-130,-130);ground(c);v=140*rep(u);lie(c);bent(c);body(c);e=pol(SD,90,42);h=pol(e,90-v,40);arm(c,SD,h,el=e);gauge(c,e,90,v,-1,r=40,L=74,lab='',tr=64);c.tx(c.at((e[0]+92,e[1]-20)),'0 度',z=14);view(c,'側面・仰臥');return c
def eex(u):
  c=C(2.1,-260,-300);ground(c);v=20*(1-rep(u));lie(c);body(c);o=(SD[0]+2,SD[1]-4);e=pol(o,92,44);h=pol(e,92-v,40);c.ci((e[0]-3,e[1]+12),7,EQL);arm(c,o,h,el=e);a=92;gauge(c,e,a,v,-1,r=34,L=62,lab='',txt=' ',tr=50);x,y=c.at(e);c.tx((x+20,y-106),f'−{round(v)}' if v>=.5 else '0',INK,30);c.tx((x+20,y-74),'還差一點伸直' if v>=.5 else '完全伸直',z=15);view(c,'側面・仰臥');return c
def esp(sg,V):
  # 正面看：受測的是右手（畫面左邊），手握筆，筆尖朝上是 0
  def f(u):
    c=C(1.5,-110,-28);v=V*rep(u);x,sy,hy=250,104,186;c.box(x-60,hy+2,x+60,hy+14,EQ,4);sarm(c,(x+24,sy+4),172);fbody(c,x,sy,hy);fhead(c,(x,sy-32))
    s=(x-24,sy+4);e=(x-32,sy+44);c.limb(s,e,15,13,SK);c.limb(s,mix(s,e,.5),17,15,SH);a=sg*v;c.ln(pol(e,a+180,20),pol(e,a,40),4,'#b8864b');c.ci(e,10.5,SK);t=pol(e,a,9);c.limb(pol(e,a-90,5),pol(t,a+90,5),7,7,SKF)
    gauge(c,e,0,v,sg,r=52,L=66,lab='',txt=' ',tr=72);c.tx(c.at((322,96) if sg>0 else (152,110)),f'{round(v)}°',INK,30);c.tx(c.at((e[0],e[1]-78)),'0 度',z=14) if v>28 or v<1 else None;view(c,'正面・手肘 90 度、握一支筆');return c
  return f
A=dict(j_efl=efl,j_eex=eex,j_epr=esp(1,80),j_esu=esp(-1,80),j_cfl=cside(1,45),j_cex=cside(-1,55),j_clf=cfront,j_cro=ctop,j_wfl=wside(1,75),j_wex=wside(-1,65),j_wrd=wtop(-1,20),j_wud=wtop(1,30),j_sfl=sfl,j_sex=sex,j_sab=sab,j_sad=sad,j_sir=srot(1,70),j_ser=srot(-1,90),j_shb=shb,j_shd=shd,j_tfl=spine(1,12,47),j_tex=spine(-1,8,30),j_tlf=tlf,j_tro=tro,j_hfl=hfl,j_hex=hex_,j_hab=hside(1,42,-0),j_had=hside(-1,22,32),j_hir=hrot(1,38),j_her=hrot(-1,40),j_kfl=kfl,j_kex=kex,j_adf=adf,j_apf=apf,j_aiv=heel(1,30),j_aev=heel(-1,14),bs=bs,th=th)
