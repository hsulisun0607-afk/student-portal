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
def straight(c,far=0,pitch=-84): # 平放在床上的直腿
  h=(HP[0]+(3 if far else 0),HP[1]+(0 if far else 0));k=(h[0]+62,h[1]+2.5);leg(c,h,(k[0]+60,h[1]+5),far,pitch=pitch,k=k)
def prone(c): # 趴著，雙手疊在額頭下面
  hd=(154,221);c.limb((SD[0]-4,SD[1]+4),(150,243),13,11,SKF);c.limb((150,243),(138,240),11,9,SKF);torso(c,HP,SD,hd,-1)
  e=(147,243);c.limb(e,(133,239),11,9,SK);ohand(c,(136,239),-84,th=0,wide=.6);c.limb((SD[0]-2,SD[1]+3),e,15,12,SK);c.limb((SD[0]-1,SD[1]+2),mix((SD[0]-1,SD[1]+2),e,.5),18,16,SHF)
def phone(c,h,a,k=1): # 手機側邊貼在頭頂，螢幕朝你（Jacob 2027-01-02 09:37：頸椎屈曲、伸展、側屈要畫）；k＝近看時放大
  q=lambda x,y:pol(pol(h,a,14+y*k),a+90,x*k)
  c.poly([q(-15.5,1.5),q(-14,0),q(14,0),q(15.5,1.5),q(15.5,14.5),q(14,16),q(-14,16),q(-15.5,14.5)],INK);c.poly([q(-12.6,2),q(12.6,2),q(12.6,14),q(-12.6,14)],'#dfe8ea');c.ln(q(14,7),q(14,9),.9*k,'#8d999f')
def fphone(c,o,a,k=1):phone(c,pol(o,a+90,-14-8*k),a+90,k) # 背面平貼，整支看得到；a＝長邊方向
def aphone(c,o,a,s=1,l=24,w=6.5,k=1):p=pol(o,a,l);phone(c,pol(p,a+90*s,w-14),a+90*s,k) # 長邊貼著手臂；s＝貼在哪一側
def pback(c,o,a,k=.85): # 手機背面（螢幕朝身體）
  q=lambda x,y:pol(pol(o,a,y*k),a+90,x*k);c.poly([q(-7.5,-14.5),q(-6,-16),q(6,-16),q(7.5,-14.5),q(7.5,14.5),q(6,16),q(-6,16),q(-7.5,14.5)],INK);c.ci(q(-3.6,11.8),1.7*k,'#8d999f');c.ci(q(.6,11.8),1.7*k,'#8d999f')
NL,LN='#f6d3bb','#cf8f6b'
def palm(c,w,a,th,k=1): # 手心這面（照 Jacob 2027-01-02 21:19 拍的拿法）：手機下緣靠在掌心，中間三指在背面看不到，大拇指和小指扣住兩邊
  q=lambda l,d:pol(pol(w,a,l*k),a+90*th,d*k)
  c.blob([q(*z) for z in((-7,-5),(-2,-7),(5,-9.6),(13,-10.6),(20,-9),(20,7),(14,10.4),(8,12),(2,9.6),(-3,6.4),(-7,5))],SK,3)
  for z in(((2.5,1.5),(5.5,3.6),(9.5,4.4)),):
    for x,y in zip(z,z[1:]):c.ln(q(*x),q(*y),.8*k,LN)
  c.limb(q(11,-8.4),q(17,-9),5.6*k,5.2*k,LN);fphone(c,q(23.4,0),a,.88*k)
  c.limb(q(10,-8.3),q(16.5,-9.2),5.4*k,4.9*k,SK);c.limb(q(16.5,-9.2),q(23.5,-8.3),4.9*k,4*k,SK)
  c.limb(q(6,8.4),q(13.4,11),7.4*k,5.9*k,SK);c.limb(q(13.4,11),q(20.6,8.6),5.9*k,4.4*k,SK);c.limb(q(19.4,9.3),q(21,8.7),2*k,1.7*k,NL)
def bhand(c,w,a,th,k=.7): # 手背這面：中間三指伸直貼著手機背面，大拇指和小指在兩邊
  q=lambda l,d:pol(pol(w,a,l*k),a+90*th,d*k);pback(c,q(23.4,0),a,.88*k)
  c.limb(q(6,8),q(12.6,10.2),6.4*k,5.2*k,SKF);c.limb(q(12.6,10.2),q(18.6,8.4),5.2*k,4*k,SKF);c.limb(q(11,-7.6),q(17.4,-9),5.4*k,4.2*k,SKF)
  F=((-4.3,26.4),(4.5,26),(.1,29.4))
  for d,l in F:c.limb(q(11,d),q(l,d*.92),5.5*k,4.7*k,LN)
  c.blob([q(*z) for z in((-7,-4.8),(-2,-6),(5,-8.4),(12,-9.4),(15.5,-7),(15.5,6),(12,8.4),(5,8.4),(-2,5.8),(-7,4.8))],SK,3)
  for d,l in F:c.limb(q(11,d),q(l,d*.92),4.7*k,3.9*k,SK);c.limb(q(l-.9,d*.92),q(l+.3,d*.92),2.1*k,1.8*k,NL)
def inset(c,o,R=50,th=-1): # 放大看怎麼拿
  c.d.ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],fill='#ffffff');f=R/50*1.75;z=C(f,o[0]-f*100,o[1]+R*.5-f*100,bg='#ffffff');z.limb((100,130),(100,100),13,10.4,SK);palm(z,(100,98),0,th)
  m=Image.new('L',c.im.size,0);ImageDraw.Draw(m).ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],fill=255);c.im.paste(z.im,(0,0),m);c.d.ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],outline=EQL,width=4*S)
def wr(o,a):return pol(o,a,74)
def mark2(c,v,V,q,m): # 自動記錄：嗶＝歸零，嗶嗶＝記好了
  c.tx(q,'嗶' if v<.5 else '嗶嗶' if v>V-.5 else '',INK,26)
def hold2(u):return rep(u,.24,.22,.3,.18) # 起始停一下（歸零）、做到底停一下（記錄）
def mark(c,v,V,q): # 用網站量：起始姿勢歸零、做到底記錄（Jacob 2027-01-02 12:20）。手機全程都畫（15:34）
  t='開始測量' if v<.5 else '記錄' if v>V-.5 else ''
  if t:c.tx(q,t,HOT if 0 else INK,26)
  return True
def sfl(u):
  c=C(1.28,-107,-67);ground(c);v=170*hold2(u);lie(c);bent(c);body(c);sarm(c,SD,90-v,th=0);bhand(c,wr(SD,90-v),90-v,-1);inset(c,(414,74),th=1);mark2(c,v,170,(292,62),0)
  gauge(c,SD,90,v,-1,r=52,L=106,lr=122);view(c,'側面・仰臥');return c
def sex(u):
  c=C(1.28,-107,-67);ground(c);v=55*hold2(u);lie(c,x1=384);pleg(c,91.5);body(c,1);sarm(c,SD,90-v,th=0);bhand(c,wr(SD,90-v),90-v,1);inset(c,(414,74));mark2(c,v,55,(292,62),0);gauge(c,SD,90,v,-1,r=58,L=106,lr=126,mn=27);view(c,'側面・俯臥');return c
def pleg(c,a=90,bend=0,far=0): # 趴著的腿：a＝大腿方向，bend＝膝蓋彎幾度；腳尖朝下、懸在床邊
  h=(HP[0]+(3 if far else 0),HP[1]-(2 if far else 0));k=pol(h,a,62);an=pol(k,a-bend,60);shank(c,k,an,far);foot(c,an,62+(a-90)-bend,SHOEF if far else SHOE,1);thigh(c,h,k,far);return k,an
def bedtop(c,x=240,w=150):c.box(x-w/2,14,x+w/2,352,BED,10)
def fig(c,x,sy,hy,legs=(0,1),feet=None,back=0):
  front(c,x,hy,feet or((x-15,hy+120),(x+15,hy+120)),legs);fbody(c,x,sy,hy);fhead(c,(x,sy-27),back)
def sab(u):
  c=C(1,0,0);ground(c);v=170*hold2(u);x,sy,hy=240,112,194;sarm(c,(x-24,sy+4),186,th=-1);fig(c,x,sy,hy,feet=((x-17,302),(x+17,302)));o=(x+24,sy+4);sarm(c,o,180-v,th=0);palm(c,wr(o,180-v),180-v,-1,.7);inset(c,(84,92));mark2(c,v,170,(392,60),0)
  gauge(c,o,180,v,-1,r=50,L=92,lab='');c.tx((x+46,sy+96),'0 度',a='lm');view(c,'正面・站姿');return c
def pin(c,w,a): # 從正面看掌心朝身體的手：手機夾在手和身體中間，只看到側邊（Jacob 2027-01-02 21:06）
  q=lambda l,d:pol(pol(w,a,l),a+90,d)
  c.limb(q(1,5.6),q(27,5.6),5.6,5.6,'#eef3f1');c.limb(q(1,5.6),q(27,5.6),3.6,3.6,INK);c.limb(q(3,7),q(25,7),1.3,1.3,'#dfe8ea')
  c.limb(q(-2,0),q(6,.6),9,8.6,SK);c.limb(q(5,.4),q(18,1.6),7.6,5,SK);c.limb(q(0,-1),q(10,.6),4.6,3.8,SKF);c.limb(q(0,-1.2),q(9.4,.2),3.8,3.1,SK)
def sad(u):
  c=C(1.5,-118,-75);ground(c,402);v=42*hold2(u);x,sy,hy=240,108,190;sarm(c,(x-24,sy+4),186,th=-1);fig(c,x,sy,hy,feet=((x-17,298),(x+17,298)));o=(x+24,sy+4);sarm(c,o,180+v,th=1);bhand(c,wr(o,180+v),180+v,1,.84);inset(c,(84,92));mark2(c,v,42,(392,60),0);gauge(c,o,180,v,1,r=62,L=104,lab='',tr=100);c.tx(c.at((x+38,sy+106)),'0 度',a='lm');view(c,'正面・站姿');return c
def srot(sg,V):
  def f(u):
    c=C(.8,-78,74);v=V*hold2(u);top=True;ground(c);lie(c,x1=408);bent(c);body(c);o=(SD[0]+3,SD[1]-4);a=sg*v;w=pol(o,a,44)
    c.ci(o,13.5,SHF);c.ci(o,10.5,SKF);c.limb(o,w,18.5,11.5,SKF);c.limb(o,w,16,9.5,SK);bhand(c,w,a,-1);inset(c,(206,92),42,1);mark2(c,v,V,(104,70),0);gauge(c,o,0,v,sg,r=70,L=96,mn=34,tr=94)
    # 右邊：從頭頂看，上臂往側邊打開 90 度、前臂朝上
    d=C(1,0,0);d.im=c.im;d.d=c.d;X,Y=352,252;d.box(X-62,Y+24,X+92,Y+34,BED,4)
    for x in(X-46,X+74):d.box(x-4,Y+33,x+4,326,EQ)
    d.el((X,Y),42,23,SH);n=(X+38,Y+4);e=(n[0]+40,n[1]);z=math.cos(math.radians(v));h=(e[0],e[1]-44*z)
    def fore():
      g=1+.35*math.sin(math.radians(v))*(1 if sg<0 else -.6)
      d.limb(e,h,13*min(1,.9+.1*g),9.5*g,SK if sg<0 else SK)
      d.limb((h[0]+1,h[1]),(h[0]+1.5,h[1]-17*z),7.6*g,5*g,SKF);d.limb((h[0],h[1]),(h[0],h[1]-15*z),6.6*g,4.6*g,SK);d.limb((h[0]-.5,h[1]-1),(h[0]-2.6,h[1]-11*z),4.4*g,3.6*g,SK) # 掌心朝身體中線，從頭頂看到拇指側
    def edge(): # 手機從側面看是一條：螢幕朝旁邊的教練
      cs,sn=math.cos(math.radians(v)),math.sin(math.radians(v));y0,y1=e[1]-71*cs-6*sn,e[1]-45*cs+6*sn
      x=e[0]-6;d.box(x-3,y0,x+1.4,y1,INK,1.5);d.box(x-3.4,y0+1.5,x-1.8,y1-1.5,'#dfe8ea',.5)
      d.tx((x-20,(y0+y1)/2),'手機',z=12)
    if sg>0:fore()
    d.limb(n,e,16,13,SK);d.limb(n,mix(n,e,.5),18,16,SH)
    if sg<0:
      fore()
      if top:edge()
    else:
      d.ci(e,7,SK)
      if top:edge()
    d.ci((X,Y-4),17,HAIR);d.ci((X,Y-22),4,SK);d.d.pieslice([(X-16)*S,(Y-20)*S,(X+16)*S,(Y+12)*S],215,325,fill=SK)
    c.gx((X+14,346),'上臂往側邊打開 90 度',INK,13);c.tx((X+30,Y-82),'往腳的方向倒' if sg>0 and v>12 else '往頭的方向倒（朝你）' if v>12 else '前臂朝天花板',z=14)
    c.d.line([(262*S,44*S),(262*S,322*S)],fill='#c3cfca',width=2*S);view(c,'側面・仰臥');c.tx((276,24),'從頭頂看',z=15,a='lm');x,y=c.at((o[0],o[1]));c.tx((x+34,y+46),'手肘在這',z=13);c.d.line([(x*S,(y+4)*S),((x+10)*S,(y+36)*S)],fill='#4c5a61',width=int(1.5*S));return c
  return f
def cross(c,cx,Y=222): # 床、身體（胸口朝上）、另一邊手臂；頭最後用 crown 畫，因為離你最近
  c.box(cx-152,Y+25,cx+40,Y+38,BED,5)
  for x in(cx-134,cx+20):c.box(x-4,Y+36,x+4,330,EQ)
  sarm(c,(cx-42,Y+14),-94,b=-91,th=0);c.limb((cx-40,Y+12),(cx-63,Y+15.5),19,16,SHF)
  c.blob([(cx-50,Y-2),(cx-34,Y-17),(cx-12,Y-24),(cx+12,Y-24),(cx+34,Y-17),(cx+50,Y-2),(cx+48,Y+17),(cx+28,Y+25),(cx-28,Y+25),(cx-48,Y+17)],SH,2);c.ln((cx,Y-20),(cx,Y-12),1.6,SHF)
def crown(c,cx,Y=222): # 從頭頂看的頭：臉朝天花板
  c.el((cx-16,Y+3),3.2,5,SKF);c.el((cx+16,Y+3),3.2,5,SKF);c.ci((cx,Y+2),16.5,SK);c.ci((cx,Y-15),3.4,SK);c.blob([(cx-16,Y-3),(cx-9,Y-9),(cx,Y-10.5),(cx+9,Y-9),(cx+16,Y-3),(cx+17,Y+9),(cx+9,Y+19),(cx-9,Y+19),(cx-17,Y+9)],HAIR,2);c.ci((cx+2,Y+3),2.6,'#4a352b')
def shb(u):
  c=C(1.25,-20,-66);ground(c,330);v=32*hold2(u);cx=184;Y=222;o=(cx+42,Y+4);cross(c,cx,Y);sarm(c,o,90+v,th=0);bhand(c,wr(o,90+v),90+v,-1);c.limb(o,pol(o,90+v,20),19,17,SHF);inset(c,(416,84),46,1);mark2(c,v,32,(312,62),0);crown(c,cx,Y);gauge(c,o,90,v,1,r=60,L=108,lr=124,tr=92);view(c,'從頭頂看・仰臥');c.tx((464,24),'手臂往地板的方向放',z=15,a='rm');return c
def shd(u):
  c=C(1.25,-20,-66);ground(c,330);v=125*hold2(u);cx=184;Y=222;o=(cx+42,Y+2);cross(c,cx,Y);z=90-v;sarm(c,o,z,th=0);bhand(c,wr(o,z),z,-1);c.limb(o,pol(o,z,20),19,17,SHF);crown(c,cx,Y)
  inset(c,(416,84),46,1);mark2(c,v,125,(312,50),0)
  gauge(c,o,90,v,-1,r=60,L=100,lr=118,tr=88);view(c,'從頭頂看・仰臥');c.tx((464,24),'往另一側肩膀抱過去',z=15,a='rm');return c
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
  for f,o in((1,6),(0,0)):leg(c,(hip[0]+o,hip[1]-o/3),(hip[0]+62+o,302-o/3),f,k=(hip[0]+61+o,hip[1]+2-o/3))
def ribbon(c,P,W,col): # 沿著脊椎畫圓滑的身體，不會一圈一圈
  L=[];R=[]
  for i,q in enumerate(P):
    a=P[max(0,i-1)];z=P[min(len(P)-1,i+1)];d=math.dist(a,z) or 1;n=(-(z[1]-a[1])/d,(z[0]-a[0])/d);w=W[i]/2;L.append((q[0]+n[0]*w,q[1]+n[1]*w));R.append((q[0]-n[0]*w,q[1]-n[1]*w))
  c.blob(L+R[::-1],col,3)
T1,T12='脖子根部','背腰交界'
def spine(sg,A1): # 腰靠著矮椅背不動
  def f(u):
    c=C(1.2,-34,-58);ground(c);t=hold2(u);a1=sg*A1*t;hip=(200,238);c.box(168,251,236,262,EQ,4);c.box(168,204,176,262,EQ,3)
    for z in(174,230):c.box(z-4,260,z+4,314,EQ)
    sit(c,hip);P=chain(hip,0,a1);hd=pol(P[-1],a1*1.12+4,28);sh=P[-1];top=pol(sh,a1,9)
    c.limb(mix(sh,hd,.15),mix(sh,hd,.65),11,10,SKF);c.limb(hip,P[1],26,25,PT);ribbon(c,[pol(P[1],180,7)]+P[1:]+[top],[25,26,27,28,29.5,31,31,24],SH);head(c,sh,hd)
    ch=lambda n,l=0:pol(pol(P[5],a1+90,n),a1,l);phone(c,ch(1.5),a1+90) # 長邊靠胸口、螢幕朝側面（Jacob 2027-01-02 20:02）
    h=ch(33,-9);el=pol(sh,a1+150,38);c.limb(el,h,12,9,SK)
    for l in(-14.5,-10.8,-7.1,-3.4):c.limb(ch(33,l),ch(26.5,l+.6),4.2,3.6,SKF);c.limb(ch(33,l),ch(26.5,l+.6),3.5,3,SK)
    c.ci(h,5.6,SK);c.limb(sh,el,14,12,SK);c.limb(sh,mix(sh,el,.55),17.5,15.5,SHF)
    w=pol(P[5],a1-90,15);gauge(c,w,0,a1*sg,sg,r=58,L=78,lab='',txt=' ',tr=84);x,y=c.at(w);c.tx((x-20,y-96),'0 度',z=14) if sg>0 else c.tx((x+24,y-98),'0 度',z=14)
    X=400 if sg>0 else 380;mark2(c,abs(a1),A1,(X,64),0);c.tx((X,112),f'{round(abs(a1))}°',INK,34);x,y=c.at((168,232));c.tx((x-8,y),'腰靠椅背不動',z=14,a='rm');view(c,'側面・坐姿');return c
  return f
def tface(c,h,v): # 正面的臉，跟著身體歪
  c.ci(h,15,SK);X,Y=c.p(h);r=16*c.k*S;c.d.pieslice([X-r,Y-r,X+r,Y+r],185+v,355+v,fill=HAIR)
  for e in(-5,5):c.ci(pol(pol(h,v+90,e),v+180,3),1.6,HAIR)
def tlf(u): # 從正面看：手機背面平貼胸口（Jacob 2027-01-02 20:02）
  c=C(1.14,-34,-14);ground(c);t=hold2(u);a1=26*t;x,sy,hy=240,104,186;fsit(c,x,hy)
  P=chain((x,hy-2),0,a1);sh=P[-1];hd=pol(sh,a1*1.05,27);c.limb(sh,mix(sh,hd,.65),12,11,SKF);c.limb((x-11,hy-2),(x+11,hy-2),20,20,PT)
  ribbon(c,[pol(P[1],180,8)]+P[1:]+[pol(sh,a1,6)],[35,36,38,41,45,50,56,34],SH);tface(c,hd,a1);q5=pol(P[5],a1,-4);fphone(c,q5,a1)
  for z in(-1,1):
    q=pol(pol(sh,a1+90*z,23),a1,-3);e=pol(q,180+a1-z*16,37);h=pol(pol(q5,a1+90*z,9),a1,-5);c.limb(e,h,11,8.5,SK);c.ci(h,5.2,SK)
    for l in(-9,-5.4,-1.8):c.limb(pol(h,a1,l+5),pol(pol(h,a1,l+5.4),a1-90*z,5.6),3.6,3,SK)
    c.limb(q,e,15,12,SK);c.limb(q,mix(q,e,.55),17.5,15.5,SH)
  w=P[4];gauge(c,w,0,a1,1,r=70,L=96,lab='',txt=' ',tr=90);X,Y=c.at(pol(w,0,108));c.tx((X-4,Y),'0 度',z=14);mark2(c,a1,26,(410,66),0);c.tx((410,116),f'{round(a1)}°',INK,34);view(c,'正面・坐姿');return c
def hturn(c,hd,t): # 趴跪時的頭（頭頂朝右）：t＝0 臉朝地，t＝1 臉轉向你
  c.ci(hd,15,SK);x,y=c.p(hd);r=16*c.k*S;m=mix(-50,0,t);w=mix(78,72,t);c.d.pieslice([x-r,y-r,x+r,y+r],m-w-mix(14,0,t),m+w,fill=HAIR)
  c.ci((hd[0]-2,hd[1]+15-13*t),3,SK)
  for z in(-5,5):
    y=z+17*(1-t)
    if abs(y)<12.5:c.ci((hd[0]-3,hd[1]+y),1.6*min(1,(12.5-abs(y))/3),HAIR)
def tro(u):
  c=C();ground(c);v=45*hold2(u)
  # 側面：大腿垂直地面、撐地的手伸直垂直地面，背打平
  F=lambda *p:[(x,y-19*(x-90)/78) for x,y in p];hip,sh,kn=(90,243),(168,239),(90,304);hd=(200,242);c.limb(sh,(168,272),14,11,SKF);c.limb((168,272),(168,305),11,8,SKF);c.limb((167,308),(184,310),8,5,SKF)
  an=(33,290);shank(c,kn,an);foot(c,an,84);thigh(c,hip,kn);t=v/45
  c.limb(hip,mix(hip,sh,.2),25,24,PT);c.limb((sh[0]+4,sh[1]),(hd[0]-6,hd[1]),11,10,SKF);hd=(200,242);top=(166,mix(244,222,t))
  c.blob(F((hip[0]+14,231),(128,mix(238,232,t)),(top[0]-4,top[1]),(178,top[1]+8),(182,258),(172,275),(128,267),(hip[0]+14,256)),SH,3)
  if t>.25:c.blob(F((128,mix(256,246,t)),(166,mix(250,232,t)),(176,256),(166,272),(128,265)),SHF if 0 else '#f5683f',3)
  hturn(c,hd,t);sh=(164,mix(236,218,t));e2=(mix(176,180,t),mix(270,190,t));h2=(mix(156,154,t),mix(271,247,t));c.limb((h2[0]-1,h2[1]-mix(3,12,t)),(h2[0]-1,h2[1]+mix(3,12,t)),3.4,3.4,INK);c.limb(e2,h2,11,8,SK);c.ci(h2,5,SK);c.limb(sh,e2,15,11,SK);c.limb(sh,mix(sh,e2,.55),17.5,15.5,SHF)
  c.dash((118,236),(118,308),2,HOT);c.tx((30,206),'大腿垂直地面',z=14,a='lm')
  # 從頭頂看：後面是兩邊的大腿和膝蓋
  X0,Y0=360,232;X,Y=pol((X0-34,Y0),90-v,34);R=lambda r,w=0:pol(pol((X,Y),90-v,r),-v,w)
  for z in(-1,1):c.limb((X0+z*17,Y0+20),(X0+z*18,302),21,16,SKF);c.flat((X0+z*15,Y0+12),(X0+z*17.5,284),24,21,PTF)
  c.limb((X0-13,Y0+4),(X0+13,Y0+4),34,34,PTF);a=(X0-34,Y0);c.limb(a,(X0-34,272),15,12,SKF);c.limb((X0-34,272),(X0-34,304),12,9,SKF);c.limb((X0-38,309),(X0-30,309),9,9,SKF);c.limb(R(-32),R(32),40,40,SH)
  s=R(34);e=R(62,-14);h=R(13,-31);phone(c,pol((X,Y),180-v,5.5),180-v);c.limb(e,h,11,8.5,SK);c.ci(h,5.4,SK);c.limb(R(13,-31),R(5,-29),4,3.4,SK);c.limb(R(13,-27),R(5,-25.5),4,3.4,SK);c.limb(s,e,15,11,SK);c.limb(s,mix(s,e,.55),17.5,15.5,SHF);mark2(c,v,45,(354,44),0);c.ci((X,Y+2),16,HAIR)
  gauge(c,(X,Y),90,v,-1,r=74,L=94,lab='',txt=f'{round(v)}°' if v>8 else ' ',tr=100);c.tx((456,Y+14),'0 度',z=13)
  c.d.line([(226*S,40*S),(226*S,300*S)],fill='#c3cfca',width=2*S);c.gx((113,338),'側面');c.gx((353,338),'從頭頂看');return c
# 髖
def hfl(u):
  c=C(1.28,-112,-67);ground(c);v=118*hold2(u);lie(c);straight(c,1);a=90-v;k=pol(HP,a,62);an=pol(k,a+v*1.02,60);leg(c,HP,an,k=k,pitch=-82+v*.02+ (v>20)*0);body(c);sarm(c,SD,92,th=-1);aphone(c,HP,a,-1,44,10) if mark(c,v,118,(404,58)) else 0;gauge(c,HP,90,v,-1,r=52,L=92,lab='',txt=' ');c.tx((404,110),f'{round(v)}°',INK,34);c.tx(c.at((396,206)),'0 度');view(c,'側面・仰臥');return c
def hex_(u):
  c=C(1.28,-112,-67);ground(c);v=20*hold2(u);lie(c,x1=384);pleg(c,91.5,far=1);pleg(c,90-v);prone(c);aphone(c,HP,90-v,-1,44,10) if mark(c,v,20,(300,70)) else 0;gauge(c,HP,90,v,-1,r=92,L=130,lab='0 度',lr=158,tr=112);view(c,'側面・俯臥');return c
def hshoe(c,f,a=180,far=0,k=1): # 從腳跟看的鞋子，大小和 fshoe 一樣
  F=lambda x,y:pol(pol(f,a,y*k),a-90,x*k);W='#cfd8da' if far else '#ffffff'
  c.blob([F(-5.4,-6),F(5.4,-6),F(6.6,2),F(7.2,10.5),F(-7.2,10.5),F(-6.6,2)],SHOEF if far else SHOE,2);c.ln(F(-5.8,10),F(5.8,10),3.2*k,W);c.ln(F(-4.2,-5),F(4.2,-5),2.2*k,W);c.ln(F(0,-2.5),F(0,3),2.4*k,W)
def bleg(c,h,a,far=0): # 從背後看的直腿
  k=pol(h,a,62);an=pol(k,a,58);shank(c,k,an,far);hshoe(c,an,a,far);thigh(c,h,k,far)
class Turn: # 把站著的人轉成躺著：同一套畫法，只換座標
  def __init__(t,c,o,a,sx=1):t.c,t.o,t.a,t.sx=c,o,a,sx
  def T(t,q):return pol(pol(t.o,t.a,q[1]),t.a-90,q[0]*t.sx)
  def limb(t,a,b,*w):t.c.limb(t.T(a),t.T(b),*w)
  def flat(t,a,b,*w):t.c.flat(t.T(a),t.T(b),*w)
  def poly(t,P,q):t.c.poly([t.T(x) for x in P],q)
  def blob(t,P,*w):t.c.blob([t.T(x) for x in P],*w)
  def ci(t,a,*w):t.c.ci(t.T(a),*w)
  def ln(t,a,b,*w):t.c.ln(t.T(a),t.T(b),*w)
def hside(ab,V): # 側躺、從背後看（仰臥時腿是平的移動，手機的重力感應量不到）
  def f(u):
    c=C(1.28,-107,-67);ground(c);v=V*hold2(u);table(c,112,430,249);t=Turn(c,(188,222),95,.86);T,B=(270,218),(270,238)
    lo=t.T((-20,3));c.limb(lo,(150,242),14,11,SKF);c.limb((150,242),(126,243),11,8,SKF);ohand(c,(124,243),270,1,0)
    if ab:bleg(c,B,90,1);bleg(c,T,90-v)
    else: # 上面的腳彎起來踩在前面
      k=(318,214);shank(c,k,(324,234),1);hshoe(c,(324,234),168,1);thigh(c,T,k,1);bleg(c,B,90-v)
    fbody(t,0,0,86);fhead(t,(0,-27),1);sarm(c,t.T((17,6)),98,th=0)
    o=T if ab else B
    if mark(c,v,V,(150,70)):aphone(c,o,90-v,-1,46 if ab else 54,9.5)
    gauge(c,o,90,v,-1,r=88,L=134,lab='0 度' if ab else '',lr=152,tr=108);view(c,'從背後看');return c
  return f
def hrot(sg,V):
  def f(u):
    c=C(1.2,-48,-52);ground(c,330);v=V*hold2(u);x,sy,hy=240,120,202;c.box(x-90,212,x+90,226,BED,4)
    for z in(-72,72):c.box(x+z-4,224,x+z+4,330,EQ)
    sarm(c,(x-24,sy+4),196,b=176,th=-1);sarm(c,(x+24,sy+4),164,b=184);fbody(c,x,sy,hy);fhead(c,(x,sy-27));K=[(x-(20 if sg>0 else 32),222),(x+20,222)] # 外旋時另一腳往旁邊讓開，兩腳一樣長（Jacob 2027-01-02 20:04）
    for i,(k,a) in enumerate(zip(K,(180,180-sg*v))):
      an=pol(k,a,62);shank(c,k,an,int(i==0 and sg<0))
      fshoe(c,an,a);c.limb((x+(-10,10)[i],hy+2),k,24,20,PT if i else PTF);c.ci(pol(k,180,4),8.4,SK if i or sg>0 else SKF)
    aphone(c,K[1],180-sg*v,-sg,35,7) if mark(c,v,V,(396,64)) else 0;gauge(c,K[1],180,v,-sg,r=46,L=84,lab='',tr=74);c.tx(c.at((K[1][0],322)),'0 度',z=13);view(c,'正面・坐在床邊');return c
  return f
def kfl(u):
  c=C(1.28,-112,-67);ground(c);v=130*hold2(u);lie(c,x1=384);pleg(c,91.5,far=1);k,_=pleg(c,91,v);prone(c);aphone(c,k,91-v,-1,42,6.5) if mark(c,v,130,(120,70)) else 0
  gauge(c,k,90,v,-1,r=36,L=84,lab='',tr=60);c.tx(c.at((k[0]+104,k[1]-2)),'0 度');view(c,'側面・俯臥');return c
def kex(u):
  c=C(1.28,-130,-67);ground(c);w=90*hold2(u);v=90-w;table(c,112,331,249);far=pol((HP[0]+65,HP[1]-2),178,58);leg(c,(HP[0]+3,HP[1]-2),far,1,k=(HP[0]+65,HP[1]-2));k=(HP[0]+62,HP[1]+1);an=pol(k,90+v,60);leg(c,HP,an,k=k,pitch=v-82);body(c);sarm(c,SD,92,th=-1);aphone(c,k,90+v,-1,36,7) if mark(c,w,90,(404,60)) else 0
  gauge(c,k,180,w,-1,r=42,L=80,lab='',txt=f'{round(w)}°' if w>6 else ' ',tr=72);c.tx(c.at((k[0]-26,k[1]+74)),'0 度',z=14);view(c,'側面・仰臥，小腿懸在床尾外');return c
# 踝
def lowshoe(c,an,pitch): # 近看用的低筒鞋：腳踝露出來，鞋口避開小腿，勾腳、壓腳都不會卡到
  a=math.radians(pitch);f=lambda x,y:(an[0]+x*math.cos(a)-y*math.sin(a),an[1]+x*math.sin(a)+y*math.cos(a))
  c.ci(an,5,SK);c.limb(f(0,0),f(-3,4),10,10,SK);c.limb(f(0,0),f(8,4.5),10,8,SK)
  c.blob([f(*q) for q in((-8.6,3),(-5,3.6),(-.5,5.4),(4,4),(7.5,.2),(10,.8),(15.5,3),(22.5,4.6),(25,7.8),(23.5,10.5),(-7.6,10.5),(-9,7))],SHOE,3)
  c.ln(f(-6.6,10.3),f(22.8,10.3),3.2,'#ffffff')
  for x,y in((10.6,1.9),(13.8,3.1)):c.ln(f(x,y),f(x-1.5,y+3),1.2,'#ffffff')
def sole(c,an,p): # 手機長邊貼著腳底
  a=math.radians(p);x,y=8,10;h=(an[0]+x*math.cos(a)-y*math.sin(a),an[1]+x*math.sin(a)+y*math.cos(a));phone(c,pol(h,p,14),180+p,.8)
def adf(u):
  c=C(2.3,-640,-330);v=18*hold2(u);c.box(100,240,352,250,BED,3);c.limb((270,228),(312,228),21,16,SK);c.flat((262,228),(297,228),24,21,PT);an=(372,228);shank(c,(312,228),an);lowshoe(c,an,-90-v);sole(c,an,-90-v) if mark(c,v,18,(404,50)) else 0;gauge(c,an,0,v,-1,r=27,L=36,lab='',tr=42);c.tx(c.at((an[0]+9,an[1]-38)),'0 度',a='lm');view(c,'側面・仰臥，只看小腿和腳');c.tx((14,54),'自己用力把腳背往上勾',z=15,a='lm');return c
def apf(u):
  c=C(2.3,-640,-330);v=48*hold2(u);c.box(100,240,352,250,BED,3);c.limb((270,228),(312,228),21,16,SK);c.flat((262,228),(297,228),24,21,PT);an=(372,228);shank(c,(312,228),an);lowshoe(c,an,-90+v);sole(c,an,-90+v) if mark(c,v,48,(404,50)) else 0;gauge(c,an,0,v,1,r=27,L=36,lab='',tr=40);c.tx(c.at((an[0]-9,an[1]-37)),'0 度',a='rm');view(c,'側面・仰臥，只看小腿和腳');return c
def side(c,o,R,on=1): # 小圖：從側面看（坐著、腳尖朝右），手機直立，長邊橫貼在前腳掌下面。o、R 是畫面座標
  f=R/50*1.95;z=C(f,o[0]-f*107,o[1]-f*106);an=(100,100);z.limb((100,50),(100,84),19,13,SK);z.limb((100,84),an,13,9.5,SK);lowshoe(z,an,0)
  if on:z.ln((116,113.2),(116,126),2.6,INK)
  B=[(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S];m=Image.new('L',c.im.size,0);ImageDraw.Draw(m).ellipse(B,fill=255);c.im.paste(z.im,(0,0),m);c.d.ellipse(B,outline=EQL,width=4*S)
def wshoe(c,f,a=180,far=0,k=1): # 近看用的正面鞋子，形狀和 fshoe 一樣
  F=lambda x,y:pol(pol(f,a,y*k),a-90,x*k);W='#cfd8da' if far else '#ffffff'
  c.blob([F(-5.6,-6),F(5.6,-6),F(7.6,3),F(7.4,10.5),F(-7.4,10.5),F(-7.6,3)],SHOEF if far else SHOE,2);c.ln(F(-5.8,10),F(5.8,10),3.2*k,W);c.ln(F(-4.4,-5),F(4.4,-5),2.2*k,W)
  for y in(-1,2.4):c.ln(F(-2.6,y),F(2.6,y),1.3*k,W)
def heel(sg,V): # 坐在床邊、小腿垂下、腳懸空，從正面看左腳；手機直立、長邊橫貼前腳掌（Jacob 2027-01-03 01:51 改坐姿：手機平放量不到）
  def f(u):
    c=C(1.5,-120,-60);v=V*hold2(u);c.box(60,24,420,56,BED,6)
    for x,a,far,y in((196,0,1,168),(276,v*sg,0,168)):
      an=(x,y);co=SKF if far else SK;W=((44,17),(64,16.5),(84,17.6),(104,16.6),(126,12.8),(148,9.4),(168,8.2),(184,8.4));d=y-184
      c.blob([(x-w,Y+d) for Y,w in W]+[(x+w,Y+d) for Y,w in W[::-1]],co,3);c.ln((x,y-4),(x,y),16,co);wshoe(c,pol(an,180+a,14),180+a,far,2.05)
      c.limb((x+(8 if far else -8),22),(x,48),48,40,PTF if far else PT);c.ci((x,64),14.5,co)
    o=(276,168);c.ln((276,76),o,2.2,HOT);n=180+sg*v;on=mark(c,v,V,(408,104));gauge(c,o,180,v,sg,r=64,L=74,lab='',tr=79)
    if on:phone(c,pol(o,n,23.6),n,1.1)
    side(c,(410,214),58,on);c.tx(c.at((276,271)),'0 度',z=13);c.tx(c.at((226,271)),'內側',z=14);c.tx(c.at((322,271)),'外側',z=14);view(c,'正面・坐在床邊，只看小腿和腳');return c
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
  c=C(1.28,-100,-67);ground(c);v=mix(12,-12,rep(u));table(c,112,292,249);k2=pol((HP[0]-2,HP[1]-3),-38,62);an2=pol(k2,112,54);leg(c,(HP[0]-2,HP[1]-3),an2,1,k=k2,pitch=-68)
  a=90-v;k=pol(HP,a,62);an=pol(k,176,60);leg(c,HP,an,k=k,pitch=-8);body(c);arm(c,SD,(k2[0]+10,k2[1]+6),sg=1);aphone(c,HP,a,-1,44,10)
  if v<-11.5:c.tx((392,70),'記錄',INK,26)
  gauge(c,HP,90,abs(v),-1 if v>0 else 1,r=88,L=128,lab='',txt=' ',tr=100);c.tx(c.at((421,218)),'水平＝0',z=14);n=round(v);X,Y=c.at((392,150));c.tx((X,Y),f'{"−" if n<0 else "+" if n>0 else ""}{abs(n)}',INK,34);c.tx((X,Y+30),'低於水平' if n<0 else '高於水平' if n>0 else ' ',z=15);view(c,'側面・躺在床尾');return c
# 腕：側面看屈曲伸展，從上方看橈偏尺偏（右手掌心朝下，拇指在上面那側）
def hand(c,w,a):
  q=lambda l,d=0:pol(pol(w,a,l),a+90,d)
  return q
def wside(sg,V):
  def f(u):
    c=C(1.5,-110,-120);ground(c,330);v=V*hold2(u);table(c,60,250,238,330);w=(266,222);c.limb((60,222),(150,222),30,28,SH);c.limb((140,222),w,25,16,SK)
    a=90+sg*v;k=pol(w,a,34);c.limb(w,k,16,15,SK);f1=pol(k,a+(14 if sg>0 else 4),20);c.limb(k,f1,13,10,SK);c.limb(f1,pol(f1,a+(26 if sg>0 else 8),16),10,8,SK);t=pol(w,a,14);c.limb(t,pol(t,a+22,24),10,8,SKF)
    aphone(c,w,a,-1,26,8.5,1.35) if mark(c,v,V,(130,70)) else 0;gauge(c,w,90,v,sg,r=46,L=82,lr=98,tr=70);view(c,'側面・掌心朝下');return c
  return f
def wtop(sg,V): # 前臂側放桌上、拇指朝上，看到手背（2027-01-02 12:48 改：掌心朝下時手是平的移動，手機量不到）
  def f(u):
    c=C(1.5,-110,-120);ground(c,330);v=V*hold2(u);table(c,60,246,238,330);w=(266,220);c.limb((60,219),(150,220),34,32,SH);c.limb((140,220),w,30,20,SK);a=90+sg*v
    q=lambda l,d:pol(pol(w,a,l),a+90,d)
    bhand(c,pol(w,a,6),a,-1,2)
    inset(c,(404,72),th=1);mark2(c,v,V,(130,70),0)
    gauge(c,w,90,v,sg,r=82,L=98,lr=112,tr=104);return c
  return f
# 頸椎
def cside(sg,V):
  def f(u):
    c=C(1.14,-6,-36);ground(c,314);v=V*hold2(u);hip=(196,246);c.box(170,258,236,269,EQ,4);c.box(170,152,180,266,EQ,3);[c.box(z-4,266,z+4,314,EQ) for z in(177,229)];sh=(194,162);b=(194,150);hd=pol(b,sg*v,25)
    leg(c,hip,(260,303),k=(258,247));torso(c,hip,sh,pol(sh,0,33));c.ci((194,133),17,BG);c.ci(pol(sh,0,29),20.5,BG);c.box(170,152,180,200,EQ,3)
    c.limb((194,150),mix(b,hd,.6),12,11,SKF);c.limb((194,164),(194,166),30,30,SH);head(c,b,hd);phone(c,hd,sg*v);mark(c,v,V,(390,66));arm(c,sh,(226,226),el=(192,204))
    gauge(c,b,0,v,sg,r=63,L=78,lab='',txt=f'{round(v)}°' if v>6 else ' ',tr=86);c.tx(c.at((b[0]+(-39 if sg>0 else 39),b[1]-66)),'0 度',z=14);view(c,'側面・坐姿');return c
  return f
def cfront(u):
  c=C(1.14,-34,-3);ground(c);v=40*hold2(u);x,sy,hy=240,104,186;c.box(x-41,sy-5,x+41,hy+14,EQ,7);fsit(c,x,hy);sarm(c,(x-24,sy+4),188,th=-1);sarm(c,(x+24,sy+4),172);b=(x,sy-3);q=b
  N=[(x,sy+6),b]
  for i in range(1,5):q=pol(q,v*i/4,1.9);N.append(q)
  h=pol(q,v,15.5);N.append(pol(q,v,6))
  for a,z in zip(N,N[1:]):c.limb(a,z,14,14,SKF)
  c.poly([(x-25,sy),(x+25,sy),(x+17,hy-8),(x-17,hy-8)],SH);c.limb((x-20,sy+3),(x+20,sy+3),14,14,SH);c.limb((x-11,hy-2),(x+11,hy-2),20,20,PT)
  c.ci(h,15,SK);X,Y=c.p(h);r=16*c.k*S;c.d.pieslice([X-r,Y-r,X+r,Y+r],185+v,355+v,fill=HAIR)
  for e in(-5,5):c.ci(pol(pol(h,v+90,e),v+180,3),1.6,HAIR)
  phone(c,h,v);mark(c,v,40,(400,66))
  gauge(c,b,0,v,1,r=61,L=73,lab='',txt=f'{round(v)}°' if v>6 else ' ',tr=80);c.tx(c.at((x-38,b[1]-60)),'0 度',z=14);view(c,'正面・坐姿');c.tx((464,24),'肩膀不聳起來',z=15,a='rm');return c
def ctop(u): # 仰臥，從頭頂看（Jacob 2027-01-02 10:08 改躺姿，才能用水平儀量）
  c=C(1.75,-180,-166);ground(c,344);v=70*hold2(u);X,Y=240,232
  c.box(X-84,Y+25,X+84,Y+36,BED,5)
  for x in(X-68,X+68):c.box(x-4,Y+34,x+4,360,EQ)
  for z in(-1,1):c.limb((X+z*46,Y+13),(X+z*50,Y+17),19,15,SHF)
  c.blob([(X-50,Y-2),(X-34,Y-17),(X-12,Y-24),(X+12,Y-24),(X+34,Y-17),(X+50,Y-2),(X+48,Y+17),(X+28,Y+25),(X-28,Y+25),(X-48,Y+17)],SH,2);c.ln((X,Y-20),(X,Y-12),1.6,SHF)
  o=(X,Y+5);R=lambda x,y:pol(pol(o,v,-y),v+90,x) # 頭跟著轉，x 往右、y 往下（還沒轉時）
  for z in(-1,1):c.ci(R(z*19,1),3.4,SKF)
  c.ci(o,19,SK);c.ci(R(0,-19),3.7,SK);c.blob([R(*q) for q in((-18.5,-4),(-10,-11),(0,-13),(10,-11),(18.5,-4),(19.5,8),(10,19.5),(-10,19.5),(-19.5,8))],HAIR,2)
  if mark(c,v,70,(392,70)):phone(c,pol(o,v,6),v) # 橫放額頭，兩次都一樣
  gauge(c,o,0,v,1,r=47,L=62,lr=72,tr=62,mn=12);view(c,'從頭頂看・仰臥');return c
# 肘、前臂
def efl(u):
  c=C(1.28,-107,-67);ground(c);v=140*hold2(u);lie(c);straight(c,1);straight(c);body(c);e=pol(SD,90,42);h=pol(e,90-v,34);arm(c,SD,h,el=e);bhand(c,h,90-v,-1);inset(c,(414,74),th=1);mark2(c,v,140,(292,62),0);gauge(c,e,90,v,-1,r=50,L=80,lab='',tr=74);c.tx(c.at((e[0]+98,e[1]-14)),'0 度',z=14);view(c,'側面・仰臥');return c
def eex(u):
  c=C(1.28,-107,-67);ground(c);v=90*hold2(u);lie(c);straight(c,1);straight(c);body(c);o=(SD[0]+2,SD[1]-4);e=pol(o,92,42);h=pol(e,v,34);c.ci((e[0]-3,e[1]+12),7,EQL);arm(c,o,h,el=e);bhand(c,h,v,-1);inset(c,(414,74),th=1);mark2(c,v,90,(292,62),0);gauge(c,e,0,v,1,r=52,L=76,lr=90,mn=36,tr=80);view(c,'側面・仰臥');return c
def fsit(c,x,hy): # 正面坐在椅子上的腿
  c.box(x-48,hy+8,x+48,hy+19,EQ,4)
  for z in(-40,40):c.box(x+z-4,hy+18,x+z+4,314,EQ)
  for z in(-1,1):k=(x+z*19,hy+16);shank(c,k,(k[0],hy+108));fshoe(c,(k[0],hy+110));c.limb((x+z*11,hy+2),k,24,20,PT);c.ci((k[0],k[1]+5),8.6,SK)
def grip(c,w,a,th,k=1): # 自然握住（Jacob 2027-01-02 21:40 指定肘旋前旋後用這個）：從手心這面看：背面貼掌心、上緣朝手指，大拇指和指尖扣住兩邊（Jacob 2027-01-02 19:57）
  q=lambda l,d:pol(pol(w,a,l*k),a+90*th,d*k);NL='#f6d3bb'
  c.blob([q(-5,-4.4),q(-5,4.4),q(3,6.2),q(9,7),q(15,6),q(15,-7),q(7,-7),q(2,-5.4)],SKF,3);fphone(c,q(14.5,0),a,.86*k)
  for l,d,z in((9.2,-6.6,2.9),(12.8,-7,3.1),(16.4,-6.9,3),(19.8,-6.3,2.7)):c.limb(q(l-.6,d-1.1),q(l+.3,d+2.4),z*k,(z-.5)*k,SK);c.limb(q(l+.2,d+1.9),q(l+.3,d+2.5),1.3*k,1.2*k,NL)
  c.limb(q(1,5),q(8.5,7.6),4.6*k,4*k,SK);c.limb(q(8.5,7.6),q(14.6,5.6),4*k,3.1*k,SK);c.limb(q(13.6,5.8),q(14.8,5.4),1.7*k,1.5*k,NL)
def inset2(c,o,R): # 從身體內側看：手機直立，四指扣前側、大拇指扣後側，前臂從右邊水平過來（Jacob 2027-01-02 21:42）
  c.d.ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],fill='#ffffff');f=R/50*2.05;z=C(f,o[0]-4-f*100,o[1]+R*.36-f*100,bg='#ffffff');z.limb((142,102),(101,99.5),14.5,12,SK);grip(z,(100,100),0,1)
  m=Image.new('L',c.im.size,0);ImageDraw.Draw(m).ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],fill=255);c.im.paste(z.im,(0,0),m);c.d.ellipse([(o[0]-R)*S,(o[1]-R)*S,(o[0]+R)*S,(o[1]+R)*S],outline=EQL,width=4*S)
def esp(sg,V):
  # 正面看：受測的是右手（畫面左邊），手機側立在手心、拇指朝上是 0。轉到底才放手機，旋前貼手背、旋後貼手心，轉完手機都在上面（Jacob 2027-01-02 11:57、12:00）
  def f(u):
    c=C(1.16,26,-18);ground(c);v=V*hold2(u);x,sy,hy=250,104,186;fsit(c,x,hy)
    sarm(c,(x+24,sy+4),172);fbody(c,x,sy,hy);fhead(c,(x,sy-27));s=(x-24,sy+4);e=(x-33,sy+44);c.limb(s,e,15,13,SK);c.limb(s,mix(s,e,.55),17.5,15.5,SHF)
    a=sg*v;Q,R=(94,222),80
    X,Y=c.at(e);c.d.line([(X*S,Y*S),((Q[0]+R-2)*S,(Q[1]-8)*S)],fill=EQL,width=3*S)
    def hand1(c): # 照 Jacob 2027-01-02 21:50 傳的照片：手機直立、螢幕朝正前方，手掌在背面，四指尖扣左邊、大拇指扣右邊
      q=lambda l,d:pol(pol(e,a,l),a+90,d)
      c.blob([q(*z) for z in((3,-6),(3,6),(-3,8.6),(-10,8.2),(-14,4.5),(-12,-3),(-8,-7))],SKF,3)
      for o,z in((.7,LN),(0,SK)):c.limb(q(-9,6.6),q(-2.5,9.2),6+o,5+o,z);c.limb(q(-2.5,9.2),q(3.6,7.4),5+o,3.9+o,z)
      fphone(c,q(3,0),a,1)
      for l,d,w in((3.2,-7.6,3.7),(-1.1,-8,4),(-5.5,-7.8,3.9),(-9.5,-7,3.4)):
        for o,z in((.7,LN),(0,SK)):c.limb(q(l+.9,d-1.6),q(l,d+2.6),w+o,w-.5+o,z)
        c.limb(q(l+.1,d+1.5),q(l,d+2.9),1.9,1.7,NL)
      for o,z in((.7,LN),(0,SK)):c.limb(q(1,8.3),q(4.2,6.9),4.3+o,3.8+o,z)
      c.limb(q(3.6,7),q(5,6.5),1.9,1.7,NL)
    hand1(c)
    k=3.7;z=C(k,Q[0]-k*e[0],Q[1]-k*e[1],bg='#ffffff');hand1(z)
    m=Image.new('L',c.im.size,0);ImageDraw.Draw(m).ellipse([(Q[0]-R)*S,(Q[1]-R)*S,(Q[0]+R)*S,(Q[1]+R)*S],fill=255);c.im.paste(z.im,(0,0),m);c.d.ellipse([(Q[0]-R)*S,(Q[1]-R)*S,(Q[0]+R)*S,(Q[1]+R)*S],outline=EQL,width=4*S)
    pass
    mark2(c,v,V,(Q[0]-4,46),0)
    gauge(c,e,0,v,sg,r=50,L=62,lab='',txt=' ',tr=72);X,Y=c.at(e);c.tx((X-104,Y-62),f'{round(v)}°',INK,30);c.tx((X,Y-92),'0 度',z=14);view(c,'正面');return c
  return f
A=dict(j_efl=efl,j_eex=eex,j_epr=esp(1,80),j_esu=esp(-1,80),j_cfl=cside(1,45),j_cex=cside(-1,55),j_clf=cfront,j_cro=ctop,j_wfl=wside(1,75),j_wex=wside(-1,65),j_wrd=wtop(-1,20),j_wud=wtop(1,30),j_sfl=sfl,j_sex=sex,j_sab=sab,j_sad=sad,j_sir=srot(1,70),j_ser=srot(-1,80),j_shb=shb,j_shd=shd,j_tfl=spine(1,35),j_tex=spine(-1,22),j_tlf=tlf,j_tro=tro,j_hfl=hfl,j_hex=hex_,j_hab=hside(1,42),j_had=hside(0,22),j_hir=hrot(1,38),j_her=hrot(-1,40),j_kfl=kfl,j_kex=kex,j_adf=adf,j_apf=apf,j_aiv=heel(1,30),j_aev=heel(-1,14),bs=bs,th=th)
