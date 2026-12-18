import skia as s,random as r
from characters.lakeside.detective import draw_detective
from engine import kit,cast
from PIL import Image
r.seed(71)
def fill(h):return kit.fp('#'+h)
def box(x,y,w,h,col,d=0):c.drawRoundRect(s.Rect.MakeXYWH(x,y,w,h),d,d,fill(col))
def line(x,y,u,v,h,w):c.drawLine(x,y,u,v,kit.ink(w,'#'+h))
def text(x,y,t,z,h):
 f=s.Font(s.Typeface('DejaVu Sans',s.FontStyle.Bold()),z);c.drawString(t,x-f.measureText(t)/2,y,f,fill(h))
def blur(n):
 im=sf.makeImageSnapshot();c.drawImage(im,0,0,s.SamplingOptions(),s.Paint(ImageFilter=s.ImageFilters.Blur(n,n)))
def monitor(x,y,k,i):
 c.save();c.translate(x,y);c.scale(k,k)
 box(0,0,334,188,'24373a',11);box(8,8,318,171,'164750',6)
 text(70,42,['TECH','ENERGY','BANKS','RETAIL'][i%4],21,'f5edcb')
 green=i%2==0;col='71efb9' if green else 'ff8979'
 text(257,43,['+3.21%','−2.10%','+0.82%','−1.69%'][i%4],23,col)
 for j in range(4):line(17,65+j*31,317,65+j*31,'37606a',1)
 last=134 if green else 80
 for j in range(20):
  z=(139-j*3 if green else 75+j*3)+r.uniform(-19,19)
  line(19+15*j,last,34+15*j,z,col,4);last=z
 c.restore()
def worker(x,y,k,name,i):
 c.drawOval(s.Rect(x-k*121,y-10,x+121*k,y+12),kit.fp('#311f14',90,blur=6))
 kit.draw_char(c,x,y,k,cast.CAST[name],eyes=['dot','wide','half'][i%3],mouth=['o','flat','smile'][i%3],face=.6 if x<800 else -.55,arms=('down','gesture') if i%2 else ('hold','down'),rim='#ffe1a5')
def trading():
 box(0,0,1920,1080,'eed5ac')
 for x in range(0,1920,310):
  box(x,0,280,440,'bae4ea')
  for u in range(x,x+240,60):
   y=r.randint(55,230);box(u,y,58,320,'a2b9c0')
   for v in range(y+10,389,28):box(u+9,v,33,8,'d7e8db')
  box(x,0,22,620,'ffedcf')
 box(0,397,1920,344,'af7250');box(0,731,1920,349,'e9c8a1')
 for u in range(-400,2380,137):line(970+(u-970)*.35,730,u,1080,'be9c7c',2)
 for v in (760,813,895,1029):line(0,v,1920,v,'be9c7c',2)
 for j in range(5):
  x=27+379*j;box(x+178,0,10,86,'37464a');monitor(x,72,1.07,j)
 box(0,279,1920,67,'183e3b')
 for j,t in enumerate(['DOW  ▲ 0.8%','OIL  ▼ 2.1%','USD  ▲ 0.5%','GOLD  ▼ 0.4%','S&P  ▲ 1.3%','EUR  ▼ 0.3%']):text(154+j*323,324,t,33,'99e6ac' if j%2==0 else 'ff9373')
 for i,n in enumerate(['ceo','analyst','investor','worker','banker','analyst','ceo','investor','worker','banker']):
  worker(69+i*198,747,.56,n,i)
 for x in [-78,1000]:
  box(x,633,990,217,'794939',7)
  for j in range(12):box(x+12+j*81,641,72,200,'b97747')
  box(x-13,614,1016,32,'523635',8)
  for j in range(4):
   u=x+j*246+20;box(u+99,553,17,64,'343839');monitor(u,474,.65,j)
 for i,(x,n) in enumerate([(95,'investor'),(411,'analyst'),(1181,'banker'),(1508,'ceo'),(1820,'worker')]):worker(x,886+i*9,.8,n,i)
 blur(3)
 for x in [-130,1583]:
  box(x,963,470,130,'875039');box(x,960,470,21,'bc7348')
  monitor(x+30,794,1.08,1 if x<0 else 2)
 blur(1.7)
for i in [1,2]:
 sf=s.Surface(1920,1080);c=sf.getCanvas()
 if i==1:trading()
 else:
  c.drawImage(s.Image.open('background.png'),0,0);blur(1.65)
 draw_detective(c,761,957,790)
 im=Image.fromarray(sf.makeImageSnapshot().toarray(colorType=s.kRGBA_8888_ColorType)[:,:,:3])
 im.save(f'{i}.png');im.resize((960,540),Image.Resampling.LANCZOS).save(f'{i}.jpg',quality=96)
