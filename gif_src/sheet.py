import sys,importlib
from PIL import Image
m=importlib.import_module(sys.argv[1]);ks=sys.argv[3:] or list(m.A)
n=int(sys.argv[2]);o=Image.new('RGB',(480*n,360*-(-len(ks)*2//n)))
i=0
for k in ks:
  for t in(.3,.64):o.paste(m.A[k](t).out(),(480*(i%n),360*(i//n)));i+=1
o.resize((o.width*5//8,o.height*5//8)).save(f'/tmp/{sys.argv[1]}.png')
