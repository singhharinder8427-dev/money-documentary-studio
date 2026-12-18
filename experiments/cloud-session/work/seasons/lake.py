import skia as s, math, random as r, re
from contextlib import contextmanager
from PIL import Image
import numpy as np
R=r.uniform;pick=r.choice
ink='302632';w='fff9e9';red='e43631'
def col(f):return int(f,16)+(0xff000000 if len(f)==6 else 0)
def grad(y,z,*f):return s.GradientShader.MakeLinear([(0,y),(0,z)],[col(i) for i in f])
def p(f,l=0,b=0):
 q=s.Paint(AntiAlias=True)
 if isinstance(f,str):q.setColor(col(f))
 else:q.setShader(f)
 if l:q.setStyle(s.Paint.kStroke_Style);q.setStrokeWidth(l);q.setStrokeCap(s.Paint.kRound_Cap);q.setStrokeJoin(s.Paint.kRound_Join)
 if b:q.setMaskFilter(s.MaskFilter.MakeBlur(s.BlurStyle.kNormal_BlurStyle,b))
 return q
@contextmanager
def g(x,y,k=1,a=0):
 c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);yield;c.restore()
def box(x,y,u,v,f,d=0,l=0,b=0):c.drawRoundRect(s.Rect.MakeXYWH(x,y,u,v),d,d,p(f,l,b))
def o(x,y,u,v,f,l=0,b=0):c.drawOval(s.Rect.MakeXYWH(x-u,y-v,u*2,v*2),p(f,l,b))
def dot(x,y,u,f):o(x,y,u,u,f)
def line(x,y,u,v,f=ink,l=2):c.drawLine(x,y,u,v,p(f,l))
def path(f,t,l=0):
 q=s.Path();it=iter(t.replace('C','C ').replace('Q','Q ').split());q.moveTo(float(next(it)),float(next(it)))
 for a in it:
  if a=='C':q.cubicTo(*[float(next(it)) for _ in range(6)])
  elif a=='Q':q.quadTo(*[float(next(it)) for _ in range(4)])
  else:q.lineTo(float(a),float(next(it)))
 if not l:q.close()
 c.drawPath(q,p(f,l))
def poly(f,*v):path(f,' '.join(map(str,v)))
def txt(x,y,t,z,f):
 a=s.Font(s.Typeface.MakeFromName('DejaVu Sans',s.FontStyle.Bold()),z);c.drawString(t,x-a.measureText(t)/2,y,a,p(f))
def soften(k=2):
 im=sf.makeImageSnapshot();c.save();c.resetMatrix();c.drawImage(im,0,0,s.SamplingOptions(),s.Paint(ImageFilter=s.ImageFilters.Blur(k*2,k*2)));c.restore()
def spring():
 box(0,0,960,540,grad(0,306,'85d5db','fffbce'))
 for x,y in [(192,121),(708,92),(901,175)]:
  for j in range(8):dot(x+R(-79,74),y,R(22,46),'fffbe3')
 for i in range(2):
  for x in range(-20,1001,82):o(x,330,134,R(75,148)-i*44,['a3cda0','67aa7c'][i])
 for x in range(0,960,18):dot(x,R(259,281),R(17,40),pick(['8fbb56','508758','97bc6d']))
 soften(3)
 box(0,283,960,260,grad(283,540,'a7ddc9','45afb0','318584'))
 for _ in range(230):
  x=R(0,960);y=R(285,540);o(x,y,R(2,27),R(.35,1.8),pick(['77fffbcb','55397f75']))
 path('774d3d','0 390 Q84 135 13 -42 60 -35 94 101 Q159 70 197 3 222 0 Q172 106 94 124 Q79 249 136 389')
 for i in range(105):
  x=R(-100,474);y=R(-122,72)-x*.095
  dot(x,y,R(25,69),pick(['e8878d','fdabac','ffcfbf','ffded1']))
 for i in range(120):
  x=R(0,428);y=R(0,85)-x*.12;o(x,y,6,3,pick(['fff4db','ff919f','f17790']))
 # pier
 box(0,389,146,56,'774d3d')
 for x in [100,672]:
  box(x,472,49,86,'643d31')
  box(x+2,479,10,66,'986341')
  o(x+23,528,65,7,'9ae6d9',1.6)
 poly('7e4534',0,403,692,403,774,477,774,500,0,500)
 for j in range(10):
  u=j*70;v=j*84-66
  poly('e5a566',u,403,u+68,403,v+82,477,v,477)
  line(u,404,v,475,'f9c887',1.8)
  for z in range(7):
   t=R(.05,.85);dx=R(5,62);x=u+(v-u)*t+dx; y=404+72*t
   line(x,y,x+(v-u)*.12,y+8,'49985436',1)
  o(v+15,466,2,1.3,'744438')
 line(0,477,770,477,'f6bb78',3)
 for x,y,k in [(174,456,.93),(661,444,.72),(48,509,1.5)]:
  with g(x,y,k):
   o(0,2,49,7,'494b342a')
   box(-22,-84,44,86,'80462d',5);box(-18,-76,10,73,'a6643e',3)
   o(0,-84,22,6,'e29d5b');o(0,-84,14,3,'a6603a',1)
   for v in range(3):box(-24,-67+v*6,48,5,'f4ce90',3)
 for _ in range(62):
  x=R(0,960);y=R(0,509)
  with g(x,y,R(.43,1),R(0,175)):o(0,0,7,3,pick(['ffb0b1','ffd0cf','ffe1d5']))
ink='18161b';gold='fca311';skin='e9b98f'
def edged(t,f,l=6):
 path(f,t);path(ink,t+' '+' '.join(t.split()[:2]),l)
def disk(x,y,u,f,l=6):dot(x,y,u,f);o(x,y,u,u,ink,l)
def detective():
 o(815,961,144,17,"690e0714",0,8)
 for xx in (747,883):o(xx,963,39,6,"840f0d16",0,3)
 for x in (747,883):
  box(x-18,836,36,121,ink,5)
  box(x-12,845,24,101,'26262c',3)
  box(x-27,934,54,31,'18181c',14);box(x-27,934,54,31,ink,14,5)
 box(706,516,218,261,'2f2f36',20);box(706,516,218,261,ink,20,6)
 path('222228','904 518 Q924 524 921 546 921 760 907 760')
 edged('706 717 924 717 942 878 688 878','2f2f36')
 poly('222228',907,734,921,734,938,875,693,875,696,867,920,867)
 line(815,732,815,875,ink,5)
 line(725,839,761,818,ink,5);line(868,818,903,839,ink,5)
 box(705,716,218,30,'1c1c21',0,5)
 box(706,718,217,26,'1c1c21');box(799,714,32,32,ink,4,9);box(799,714,32,32,gold,4,5)
 line(838,748,855,766,ink,12)
 edged('758 490 873 490 815 641','f4efe2',4)
 edged('792 528 838 528 828 560 843 624 814 650 788 620 801 560','14213d',5)
 for sign in [-1,1]:
  with g(815,0):
   c.scale(sign,1)
   edged('0 649 78 569 45 554 78 526 32 492','3b3b44',5)
   edged('27 486 57 490 69 522 38 534 17 528','3b3b44',5)
   line(53,528,69,522,'7b93959f',3)
   for y in [663,694]:disk(35,y,8,'222228',4)
 box(798,489,34,28,'cc9a6e')
 # curved stick arms and investigative props
 path(ink,'755 586 Q639 567 660 482',7)
 with g(601,364,1,-26):
  line(0,49,0,134,ink,22);line(0,50,0,134,'64432d',11)
  disk(0,0,59,gold);disk(0,0,45,grad(-43,43,'c8e4fa','94c2e5'),5)
  path('ffffff','-36 -3 Q-33 -30 -9 -35',9);dot(18,26,5,'f5fbff')
 disk(660,482,17,skin)
 with g(856,649,1,8):
  box(-55,-62,110,124,ink,8);box(-49,-57,98,113,'f4efe2',6)
  box(-50,-58,101,14,'14213d',4)
  for i in range(5):line(-34,-24+i*16,26,-24+i*16,'9da5bd',3)
  line(36,-49,36,58,gold,5)
 path(ink,'876 581 Q964 655 870 687',7);disk(870,687,17,skin)
 # flat crown, rounded cheeks and under-chin shadow
 edged('691 287 938 287 938 391 C938 454 892 498 830 498 801 498 C735 498 691 453 691 391','cc9a6e')
 path(skin,'694 293 927 293 927 374 C927 439 877 475 823 475 799 475 Q695 473 694 389')
 path('b6c8e8','695 344 704 338 704 393 Q705 438 736 469 Q694 441 695 386')
 o(733,407,19,9,'52fff6ed',0,5);o(730,404,9,4,'80ffffff',0,2)
 path('2a1a12','694 295 937 291 936 339 900 309 869 299 760 304 694 347')
 for x in (766,843):
  o(x,361,17,21,'fffefa');o(x,361,17,21,ink,4)
  o(x+1,362,9,10,ink);dot(x+4,358,3,'ffffff')
  box(x-33,335,66,54,'3bc9edff',10);box(x-33,335,66,54,ink,10,7.5)
 line(797,356,812,356,ink,5)
 line(750,321,782,321,ink,5);line(826,316,859,314,ink,5)
 path(ink,'781 414 Q802 440 825 426',5)
 # fedora
 o(815,284,189,24,'4a3426');o(815,284,189,24,ink,6)
 edged('705 276 718 183 Q721 156 755 156 Q792 155 815 174 Q834 154 879 156 Q909 155 914 184 927 276','4a3426')
 path(ink,'780 170 Q793 193 782 222',4);path(ink,'845 220 Q835 195 849 170',4)
 o(733,211,9,43,'35fff5e4',0,7)
 edged('698 246 Q809 249 930 246 937 283 Q825 295 692 283',gold)
sf=s.Surface(2880,1620);c=sf.getCanvas();c.scale(3,3);r.seed(2);spring()
with g(467,461,.515):c.translate(-815,-963);detective()
im=Image.fromarray(sf.makeImageSnapshot().toarray(colorType=s.kRGBA_8888_ColorType)[:,:,:3])
im.resize((1920,1080),Image.Resampling.LANCZOS).save('lake.png');im.resize((960,540),Image.Resampling.LANCZOS).save('lake.jpg',quality=97)
