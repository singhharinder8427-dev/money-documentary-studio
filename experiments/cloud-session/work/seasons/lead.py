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
ink='242331';paper='fff6df';clay='b7432a';sand='db993f'
def face(mode,cap=True):
 facepath='-62 -54 Q-62 -63 -52 -63 53 -63 Q62 -63 62 -54 62 -5 C62 43 37 74 0 74 C-38 74 -62 43 -62 -5 -62 -54'
 path(paper,facepath);path(ink,facepath,3)
 path('ffe2b9','-60 -5 Q-53 62 11 71 Q-58 73 -60 -5')
 path(ink,'-63 9 Q-75 -14 -69 -49 Q-69 -70 -54 -70 47 -70 Q64 -70 64 -56 62 -16 51 -44 Q37 -31 19 -35 28 -42 26 -49 Q3 -28 -40 -34 -38 -21 -53 -12 -53 10')
 path('b8b6aa','-59 -29 -46 -36 -58 -6')
 o(-58,13,10,11,ink);o(-57,13,8,8,paper)
 if cap:
  with g(0,-43,1,-5):
   path(ink,'-70 -6 C-86 -57 -17 -81 40 -54 Q61 -44 75 -20 L 96 -9 Q99 -1 81 0 28 -4 -68 10'.replace('L ',''))
   path(clay,'-68 -5 C-80 -52 -16 -78 38 -51 Q57 -42 72 -21 Q-16 -24 -68 -5')
   path('e46538','-62 -30 Q-47 -61 7 -56 Q-26 -54 -38 -24')
   path('853028','-67 -2 Q-11 -21 72 -17 L 89 -9 Q-10 -15 -66 6'.replace('L ',''))
   path('ffd780','-60 -8 Q-1 -25 60 -20',2)
   path('7e3025','-7 -57 Q28 -54 35 -21',1.8)
   box(-13,-62,15,6,ink,3)
   line(-47,-17,-42,-3,'ffce54',5);line(-39,-19,-34,-5,'ffce54',3)
 x=[2,10,-2,6][mode]
 with g(x,0):
  for j in [-1,1]:
   u=j*22
   o(u,7 if mode!=1 else 12,4.4,8,ink)
   if mode==2:path(ink,f'{u-10} -13 Q{u} -25 {u+9} -16',4)
   elif j==-1:path(ink,'-34 -11 Q-28 -23 -12 -16',4)
   else:line(11,-7,32,-12 if mode!=3 else -6,ink,4)
  if mode==0:
   path(ink,'-14 33 Q0 37 16 29 Q14 49 1 49 Q-9 49 -14 33')
   path('e6785b','-6 44 Q2 39 10 43 Q2 51 -6 44')
  elif mode==1:line(-9,40,9,37,ink,3.5)
  elif mode==2:o(1,39,7,9,ink)
  else:path(ink,'-12 35 Q3 44 19 29',3.5)
def person(x,y,k,m):
 with g(x,y,k):
  o(0,0,73,7,'2f543d32')
  for j in [-1,1]:
   line(j*14,-83,j*23,-7,ink,9)
   line(j*22,-6,j*22+14,-6,ink,11)
  path(ink,'-37 -75 -25 -177 24 -177 38 -75 4 -75 0 -83 -4 -75')
  poly(sand,-34,-78,-23,-181,22,-181,35,-78,5,-78,0,-90,-6,-78)
  poly('b67031',-34,-78,-23,-173,-14,-121,-21,-78)
  poly(paper,-20,-178,0,-121,20,-178)
  poly(ink,-8,-174,8,-174,4,-160,7,-135,0,-124,-6,-135,-3,-160)
  for j in [-1,1]:
   poly('ffbf58',0,-119,j*35,-152,j*22,-157,j*29,-175,j*14,-175)
   line(0,-120,j*33,-151,'a15c31',2)
  box(-32,-110,64,6,'804028',1);box(-6,-111,13,8,ink,2,2)
  if m==0:
   path(ink,'-23 -151 -49 -118 -26 -105',7)
   path(ink,'24 -149 53 -109 90 -146',7)
   dot(90,-146,8,ink);line(91,-146,93,-163,ink,5)
   dot(-26,-105,8,ink)
  if m==1:
   path(ink,'-23 -151 -44 -118 10 -114',7)
   path(ink,'24 -149 49 -116 64 -129',7)
   with g(28,-130,1,-9):
    box(-36,-24,73,53,'274c4a',4);box(-32,-21,65,45,paper,3)
    line(0,-20,0,26,'ad8a65',1)
    for j in range(4):line(-26,-11+7*j,-6,-11+7*j,'9f795d',1.5)
    line(11,-1,21,9,clay,3);line(21,9,28,-9,clay,3)
   dot(-6,-114,8,ink);dot(64,-129,8,ink)
  if m==2:
   path(ink,'-23 -149 -47 -103 -56 -82',7);dot(-56,-82,8,ink)
   path(ink,'24 -149 54 -111 76 -154',7)
   line(72,-139,87,-187,ink,9)
   dot(94,-206,28,ink);dot(94,-206,25,sand);dot(94,-206,21,ink);dot(94,-206,18,'b0dfd9')
   line(84,-207,95,-218,w,4);dot(76,-154,8,ink)
  with g(0,-237,1,[0,12,-6][m]):face(m)
sf=s.Surface(2400,1420);c=sf.getCanvas();c.scale(2,2)
box(0,0,1200,710,'fff9ea')
for i,(x,f,t) in enumerate([(204,'f4d9ae','Opening the case'),(600,'c0dfd5','Checking the facts'),(996,'f3caba','Spotting a clue')]):
 box(x-192,14,384,476,f,16)
 person(x-14,435,1.16,i)
 txt(x,470,t,18,ink)
for i,t in enumerate(['Speaking','Skeptical','Surprised','Hat off']):
 with g(150+300*i,606,.79):face(i,i!=3)
 txt(150+300*i,695,t,16,ink)
im=Image.fromarray(sf.makeImageSnapshot().toarray(colorType=s.kRGBA_8888_ColorType)[:,:,:3]);im.save('lead.png');im.resize((1200,710),Image.Resampling.LANCZOS).save('lead.jpg',quality=96)
