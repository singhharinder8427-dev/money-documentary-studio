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
def wallet(x,y,k=1,a=0):
 with g(x,y,k,a):
  box(-45,-31,90,62,'861f28',8);box(-40,-28,82,15,'fff2c4',5)
  box(-46,-24,92,57,red,6);box(-41,-20,82,48,'ff9781',4,1)
  box(14,-6,35,20,'a21e29',5);dot(24,4,6,'ffca57')
  path('fff0cd','-30 1 -23 8 -11 -8',4)
ink='292336';teal='00766e';sun='ffb42e';cream='fff4d9';rust='f65134'
def cut(f,t,l=3):
 path(f,t);path(ink,t+' '+ ' '.join(t.split()[:2]),l)
def eye(x,y,k=1):
 with g(x,y,k):
  o(0,0,12,16,ink);o(0,0,10,14,w);o(4,1,6,10,ink);dot(5,-3,2,w)
def face(i,m):
 if i==0:
  cut('ffaf76','-57 -30 Q-51 -74 18 -60 Q64 -53 61 -6 74 17 57 21 Q50 63 12 66 Q-44 66 -50 29 C-77 30 -82 -9 -57 -5')
  path('db674a','-47 23 Q-24 63 41 53 Q-5 84 -47 23')
  cut(ink,'-58 2 Q-80 -7 -72 -45 -84 -41 Q-75 -71 -41 -74 Q-28 -96 5 -90 47 -78 73 -101 C93 -61 65 -37 30 -42 L 47 -29 Q15 -23 -7 -44 Q-12 -22 -34 -18 L -41 12 -48 12 Q-47 -1 -58 2'.replace('L ',''))
  poly('48dfbd',-58,-47,-15,-76,-25,-58,32,-76,-29,-41,-22,-58)
  path('a34532','-62 9 Q-53 4 -53 17',3)
  eye(-6,2,1.1);eye(38,0,.94)
  poly('e76d48',14,0,29,18,11,18)
  for x in [-31,-23,-15]:dot(x,23+(x==-23)*4,2,'b94a30')
  line(-20,-21,4,-17 if m!=1 else -28,ink,6);line(28,-21,48,-27,ink,5)
 elif i==1:
  cut('f3bf6c','-61 -39 Q-72 -95 -25 -94 49 -94 Q87 -95 81 -39 -61 -39')
  cut('fff8de','-74 54 Q-56 25 -63 -59 Q-65 -92 -39 -94 L 56 -94 Q37 -89 50 -55 C67 0 44 27 69 60 L 50 51 38 65 20 54 7 66 -13 55 -27 65 -41 53 -56 64'.replace('L ',''))
  poly('ecd39e',-73,53,-55,39,56,41,66,57,50,50,38,62,20,52,7,64,-13,53,-27,63,-41,51,-56,62)
  line(-48,-66,31,-66,teal,9)
  for j in range(8):line(-47+j*11,-49,-43+j*11,-49,'a8a485',2)
  for x in [-41,-34,-27,-22,-15,-10,-6,1,7,15,22,29]:line(x,-79,x,-74,ink,2 if x%2 else 4)
  for x in [-18,23]:
   box(x-19,-17,38,34,ink,12);o(x+5,0,5,10,'fffcdb')
  line(-2,-4,6,-4,ink,4);line(-32,-29,-9,-24 if m!=1 else -34,ink,5);line(14,-26,33,-32,ink,5)
  for x in [-45,47]:o(x,19,7,4,'fb946c')
 elif i==2:
  for x in [-51,51]:
   dot(x,-52,29,ink);dot(x,-52,24,'77858d');dot(x,-52,16,'442f3e')
  cut('81979c','-67 -1 Q-62 -59 -19 -63 -27 -77 -5 -71 -3 -86 18 -64 Q61 -59 68 -6 L 82 13 70 13 83 28 Q0 103 -82 25 -70 18 -82 15'.replace('L ',''))
  path(cream,'-76 24 Q-50 -10 -14 -4 Q9 6 33 -5 Q64 -8 78 28 Q2 98 -76 24')
  path(ink,'-73 8 Q-31 -46 11 -12 Q52 -42 74 8 L 43 34 13 10 -35 36'.replace('L ',''))
  eye(-14,1,.86);eye(40,0,.83)
  path(cream,'-30 -25 Q-17 -37 -3 -28',5);line(30,-24,47,-31,cream,5)
  o(13,30,30,19,cream);o(14,18,11,7,ink)
  if m==2:path(ink,'-1 39 Q12 26 28 37',3)
  elif not m:path(ink,'-2 34 Q9 38 14 27 Q20 38 32 30',3)
  else:o(15,37,6,9,ink)
  return
 else:
  dot(-8,0,78,ink);dot(-8,0,75,'bd612d')
  for j in range(-5,6):
   with g(-8,0,1,12*j):line(-66,0,-75,0,ink,2)
  dot(4,0,78,ink);dot(4,0,75,sun);dot(4,0,68,'ffe287');o(4,0,60,60,'b76524',3)
  for j in range(24):
   with g(4,0,1,j*15):dot(0,-65,1.6,'b96b25')
  cut('075b59','-34 15 Q-24 -60 43 -39 54 -16 44 3 Q41 32 17 34 Q-6 34 -24 43 L -36 32'.replace('L ',''))
  eye(2,-6,.8);eye(34,-8,.73)
  poly('ffeabe',16,-5,27,7,15,8)
  if m==2:path(cream,'10 23 Q20 13 30 21',3)
  elif m:o(20,20,6,8,cream)
  else:path(cream,'10 16 Q21 27 31 13',3)
  poly(w,60,-81,64,-64,80,-59,64,-55,60,-38,55,-55,40,-59,55,-64)
  return
 with g(14 if i==0 else 6,34 if i==0 else 27):
  if m==2:path(ink,'-12 4 Q1 -8 14 2',4)
  elif m:o(1,1,8,10,ink)
  else:path(ink,'-13 0 Q4 11 17 -5',4)
def cast(i,x,y,k):
 with g(x,y,k):
  o(0,0,83,9,'29282336')
  if i==2:
   path(ink,'-27 -55 Q-87 -24 -103 -83',39)
   path('81979c','-57 -46 Q-67 -44 -74 -48',33)
   path('81979c','-99 -73 -103 -83',32)
  for j in [-1,1]:
   line(17*j,-79,26*j,-9,ink,19)
   box(26*j-13,-16,33,16,ink,8)
   line(26*j-10,-3,26*j+16,-3,'fff6d2',3)
  cut(teal,'-42 -64 Q-37 -160 -17 -173 L 21 -173 Q42 -146 44 -64 Q6 -56 -42 -64'.replace('L ',''))
  path('065156','-40 -65 -31 -132 Q-18 -69 40 -73 L 43 -65 Q0 -59 -40 -65'.replace('L ',''))
  line(3,-133,3,-66,'064641',2)
  for v in [-113,-93,-74]:dot(10,v,2.5,sun)
  for t in ['-27 -133 Q-73 -96 -36 -82','31 -136 Q49 -76 84 -116']:
   path(ink,t,22);path(teal,t,15)
  dot(-37,-82,11,ink);dot(85,-118,12,ink)
  wallet(87,-139,.5,-12);dot(73,-128,7,ink)
  box(-34,-163,72,27,rust,10);poly(rust,-22,-151,-56,-143,-75,-161,-44,-162)
  with g(0,-212,.98,-5):face(i,0)
names=['Flash','Receipt','Bandit','Mint']
sf=s.Surface(2400,1290);c=sf.getCanvas();c.scale(2,2)
box(0,0,1200,645,'fff6df')
for i,name in enumerate(names):
 x=150+i*300
 box(x-140,10,280,438,['f7dab5','bedfd4','f6cfbd','c6dfef'][i],20)
 txt(x,53,chr(65+i)+'   '+name,24,ink)
 cast(i,x-11,416,1.04)
 with g(x-89,550,.52,4):face(i,1)
 with g(x+6,550,.52,-5):face(i,2)
 cast(i,x+94,605,.34)
im=Image.fromarray(sf.makeImageSnapshot().toarray(colorType=s.kRGBA_8888_ColorType)[:,:,:3]);im.save('cast.png');im.resize((1200,645),Image.Resampling.LANCZOS).save('cast.jpg',quality=97,subsampling=0)
