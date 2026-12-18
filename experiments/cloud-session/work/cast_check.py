import sys,pathlib
sys.path.insert(0,'characters')
src=pathlib.Path('characters/draw_cast.py').read_text()
exec(src[:src.index('night(c,')])
from engine import kit as dk,cast
from PIL import Image
CAST=[(n,x,s,p) for (n,_,s,p),x in zip(CAST,[144,422,1226,1498,1774])]
night(c,[('oval',x,575,225,610,.93) for _,x,_,_ in CAST]+[('oval',831,524,405,700,1)])
for x in (144,422,824,1226,1498,1774): add_light(c,x,160,190,'#FCA311',45)
finish(surf);vignette(c,.5)
exec(src[src.index('import numpy as np'):src.index('S = 0.95')] if False else src[src.index('import numpy as np'):src.index('# characters drawn')])
S=.84;Y=963
exec(src[src.index('# characters drawn'):src.index('# name tags')])
spec=cast.CAST['detective'];arms=('count','hold');x=815;k=1.29
c.drawOval(skia.Rect(x-162,Y-20,x+162,Y+14),fp((0,0,0),145,blur=12))
dk.draw_char(c,x,Y,k,spec,hat=True,eyes='dot',face=-.2,mouth='smirk',brow=.23,brow_lift=.45,arms=arms,rim='#9FB8F0')
dk.magnifier(c,x,Y,k,arms,side=-1,angle=-25,skin=spec['skin'])
dk.notebook(c,x,Y,k,arms,side=1,skin=spec['skin'])
f=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),25)
for n,x,*_ in CAST+[('THE MONEY DETECTIVE',815)]:
 c.drawString(n,x-f.measureText(n)/2,1034,f,fp('#FCA311' if x==815 else '#FFFFFF'))
im=Image.fromarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:,:,:3])
im.save('../work/originals.png');im.resize((960,540)).save('../work/checkcast.jpg',quality=94)
