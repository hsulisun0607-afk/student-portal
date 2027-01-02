import rom,act,base,os
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as P
SEC=dict(j_sex=5,j_sad=5,j_shb=5,j_efl=4.5,j_eex=4.5,j_epr=4.5,j_esu=4.5,j_sir=5,j_ser=5,j_cro=4,j_sfl=5,j_sab=5,j_shd=5,mm=2,bs=4.2,rs=4,cmj=3.8,sj=4.2,dj=4.2,sp=3.8,pa=4.2,s300=13,ift=13,r12=9.5,hs=4) # 幾秒一輪，其他 3 秒；每秒 20 格
A={**rom.A,**act.A}
def go(k):
  f=A[k];ms=50 if k!='s300' else 60;N=int(SEC.get(k,3)*1000/ms)
  fr=[f(i/N).out() for i in range(N)];pal=Image.new('RGB',(480,1080))
  for i,z in enumerate((0,.3,.6)):pal.paste(fr[int(N*z)],(0,360*i))
  pal=pal.quantize(64);pl=pal.getpalette()[:192]
  for h in(base.BG,base.SK,base.SKF,base.SH,base.SHF,base.PT,base.PTF,base.SHOE,base.HAIR,base.EQ,base.EQL,base.CB,base.HOT,base.GR,base.INK,base.BED,'#4c5a61','#7b8a92','#b8864b','#ffffff'):pl+=[int(h[i:i+2],16) for i in(1,3,5)]
  pal=Image.new('P',(1,1));pal.putpalette(pl+pl[:3]*(256-len(pl)//3))
  q=[x.quantize(palette=pal,dither=0) for x in fr];q[0].save(f'out/{k}.gif',save_all=True,append_images=q[1:],duration=ms,loop=0,optimize=True);return k,os.path.getsize(f'out/{k}.gif')
if __name__=='__main__':
  with P() as p:R=dict(p.map(go,A))
  print(len(R),sum(R.values())//1024,'KB max',max(R.items(),key=lambda x:x[1]))
