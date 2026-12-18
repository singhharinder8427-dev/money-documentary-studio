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
def leg(x,y,u,v,a,b):
 line(x,y,u,v,ink,9);line(u,v,a,b,ink,9);line(a-3,b,a+12,b,ink,11)
def body(x,y,k,f,kind='shirt',rot=0):
 with g(x,y,k,rot):
  t='-32 0 C-34 -27 -25 -85 -13 -93 Q0 -101 14 -93 Q35 -70 32 0 Q0 11 -32 0'
  path(f,t);path('340f1728','-31 0 Q-32 -63 -15 -87 Q-22 -27 -6 -12 Q16 -6 32 -13 L 32 0 Q0 12 -31 0'.replace('L ',''))
  if kind=='suit':
   poly(w,-18,-92,0,-32,19,-92);poly('af4233',-6,-87,6,-87,3,-78,6,-54,0,-34,-5,-53,-3,-78)
   for i in [-1,1]:poly('536474',0,-28,29*i,-62,20*i,-69,28*i,-78,14*i,-90)
  if kind=='cop':
   poly('253f55',-21,-90,0,-61,21,-90)
   poly('ffc255',7,-56,22,-56,20,-46,14,-41,8,-46)
   line(-21,-48,-7,-48,w,3)
  if kind=='coat':
   box(-34,-91,70,20,'de542d',9);box(11,-80,16,50,'c64726',3)
   for j in range(3):dot(-3,-57+19*j,3,w)
def arm(x,y,u,v,a,b):
 line(x,y,u,v,ink,7);line(u,v,a,b,ink,7);dot(a,b,7.5,ink)
def head(x,y,k,h='tuft',m='smile',look=1,a=0):
 with g(x,y,k,a):
  dot(0,2,63,'3e2e38');dot(0,0,62,grad(-18,63,'fffdf3','fff9e9','f6e2c6'))
  if h in ['tuft','grey']:
   path(ink if h=='tuft' else '90837a','-57 13 Q-77 -10 -61 -40 -71 -41 Q-58 -60 -36 -60 Q-40 -68 -32 -77 Q-22 -65 -4 -68 C30 -82 69 -65 65 -41 Q69 -16 28 -21 Q39 -25 40 -36 Q13 -13 -9 -22 Q-6 -24 0 -33 Q-26 -17 -44 -26 Q-45 0 -57 13')
  if h=='hat':
   path('d59236','-58 -28 Q-55 -95 3 -84 Q59 -82 61 -26');box(-76,-38,153,21,'f5b445',10)
   for i in range(-65,70,10):line(i,-35,i,-20,'d69531',2)
   dot(-12,-86,15,'f1ac38')
  if h=='cop':
   path('304e63','-59 -25 -77 -60 Q-3 -110 77 -60 60 -25');box(-61,-43,123,12,'c58d43',3)
   o(-6,-30,70,12,'182435');poly('ffca60',-14,-67,12,-67,10,-50,0,-45,-12,-51)
  if h=='bob':
   path('6c352a','-60 15 Q-79 -48 -32 -65 Q25 -95 59 -47 Q78 -20 62 28 47 3 44 -17 Q22 -11 -16 -41 Q-26 -20 -49 -13')
   dot(36,-58,27,'6c352a')
  for i in [-1,1]:
   u=i*18+look*13
   if m=='joy':path(ink,f'{u-6} 5 Q{u} -6 {u+6} 5',3.7)
   else:o(u,4,4.6,7,ink)
   if m in ('wow','fear','stern'):
    d=6 if m=='stern' else -6
    line(u-i*7,-11+d,u+i*6,-12-d,ink,3)
   if m in ('joy','smile'):o(i*36+look*9,16,9,4,'66ff8e72')
  with g(look*12,0):
   if m=='smile':path(ink,'-12 23 Q0 36 14 21',3)
   if m=='joy':path(ink,'-18 19 Q0 25 18 19 C15 46 -13 46 -18 19');o(0,34,8,3,'dc6d66')
   if m=='wow':o(0,26,7,9,ink)
   if m=='stern':line(-10,25,10,24,ink,3)
   if m=='fear':path(ink,'-10 29 Q-2 16 12 25',3.5)
  if m=='fear':path('60b8cb','-42 -5 C-43 -2 -56 18 -43 17 Q-32 17 -42 -5')
def street():
 box(0,0,960,540,'f8dfad')
 for x,y,u,f in [(0,0,201,'b69580'),(211,40,129,'d4b99e'),(346,111,106,'e3cfad'),(482,73,134,'d4baa3'),(624,40,357,'efdbba')]:
  box(x,y,u,407-y,f)
  for j in range(x+10,x+u-13,28):
   for t in range(y+12,366,44):box(j,t,15,28,'776c6861')
 box(0,361,960,180,'e0c4a2')
 for y in [370,388,421,478]:line(0,y,960,y,'b99679')
 for j in range(-6,7):line(462+j*50,360,462+j*214,540,'bf9e82')
 for j in range(20):
  x=R(0,960);y=R(364,387);f=pick(['6c6057','565056','98775c'])
  dot(x,y-61,15,f);box(x-10,y-52,21,34,f,6);line(x-6,y,x-5,y-22,f,5);line(x+6,y,x+5,y-22,f,5)
 soften(2.4)
 for x in [626,733,840,947]:
  box(x-39,-10,78,365,'c8a383')
  for i in range(6):box(x-36+i*12,27,7,308,'ead5b2',3)
  for i in range(3):box(x-40-i*3,325+i*10,80+i*6,10,'eed7af' if i%2==0 else 'b88d70')
 for j in range(5):box(561-j*24,355+j*15,520,15,grad(355+j*15,367+j*15,'fff0ce','c59a78'))
 line(145,-8,145,490,'313c37',17);box(107,407,76,94,'313c37',17)
 with g(196,104,1,-6):
  box(-180,-44,362,88,'10644d',9);box(-174,-38,350,76,w,6,2);txt(-25,19,'WALL',55,w);txt(116,14,'ST',37,w)
 o(469,471,147,12,'674f3640')
 with g(459,368,1.58):
  leg(-12,0,-37,38,-59,47);leg(12,0,34,21,46,65)
  body(0,0,1,'344154','suit',9)
  arm(-12,-68,-45,-29,-71,-34);arm(31,-56,59,-42,81,-67)
  box(78,-105,24,43,'302436',5);box(81,-101,18,32,'9dd299',2)
  head(20,-134,1,'tuft','smile',1,6)
  box(-90,-33,35,22,ink,5,5);box(-117,-20,87,56,'834529',5);line(-115,1,-32,1,'562c20',3);box(-80,-4,11,12,'f5b85a')
 wallet(674,369,.94,26)
 for j in range(3):line(603+16*j,295,619+16*j,319,'fff1c4',4)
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
 poly('7c4837',0,363,432,363,501,417,0,417)
 for j in range(8):poly('d69555',j*58,364,j*58+55,364,j*62+59,397,j*62,397)
 box(52,417,44,100,'70483b');box(396,416,38,64,'70483b')
 with g(300,380,1.42):
  leg(0,0,59,6,67,63);leg(8,-5,74,-7,99,38)
  body(0,0,1,'df5d38',rot=-10)
  head(-14,-128,1,'tuft','joy',1,-9)
  arm(13,-63,34,-37,56,-62);arm(-25,-55,3,-25,42,-41)
 path(ink,'341 335 Q590 -50 746 168',6)
 line(746,168,746,292,'475c53',1.6)
 dot(746,230,12,'fffdea');o(746,234,11,7,red)
 for i in range(3):o(745,399,50+i*34,7+i*7,'e7ffea',2)
 line(746,287,746,315,ink,1.7)
 wallet(746,323,1.13,-17)
 for i in range(12):
  x=R(693,819);y=R(366,398);line(x,y,x+R(-10,11),y-9,'fffaeb',3)
 for i in range(51):
  with g(R(0,960),R(30,530),R(.4,1.2),R(0,170)):o(0,0,7,3,'ffc5c0')
def winter():
 box(0,0,960,540,grad(0,410,'9dbaca','f1f2ed'))
 for x in range(0,995,131):
  y=R(73,168)
  box(x,y,126,402-y,pick(['b49692','cfa783','8696a4']))
  poly('faf8eb',x-15,y,x+62,y-72,x+141,y)
  for i in range(3):
   for j in range(3):box(x+14+i*38,y+16+j*66,23,39,'ffdb91')
 for x in [75,371,489,875,277]:
  for j in range(4):
   y=111+58*j;u=32+j*12
   poly('427371',x,y-49,x-u,y+50,x+u,y+50)
   poly('edf4ef',x,y-49,x-u*.73,y+23,x+u*.73,y+23)
 box(0,363,960,179,'e6f4f5')
 for i in range(65):o(R(0,960),R(372,540),R(12,72),R(1,5),'67abcedd')
 soften(3)
 for j in range(4):
  o(461-28*j,464-17*j,15,4,"8097b6ce")
 box(525,72,480,321,'8e5039')
 for j in range(18):box(531+25*j,98,22,287,'ae6540')
 box(500,72,478,64,'275f50',7)
 path('fffdf6','490 87 Q502 43 600 57 Q650 40 721 55 Q786 26 963 54 980 102 Q770 80 490 87')
 for i in range(11):
  x=519+i*44;v=140+22*math.sin(i*.32);line(x,130,x,v,ink);o(x,v,19,21,'88ffc46b',0,7);dot(x,v,7,'fff6ba')
 with g(810,355,1.08):
  body(0,0,1,'496957');head(0,-111,1,'bob','smile',-1,6)
  arm(-21,-36,-54,-13,-93,-44)
 box(505,347,473,160,'9b5330',6)
 for i in range(5):box(512,356+29*i,449,23,'c67c44')
 box(487,341,490,21,'67382e',4)
 box(593,380,245,98,'275449',5)
 txt(715,416,'HOT COCOA',27,w);txt(715,461,'$3',38,'ffda80')
 for x,y in [(697,292),(874,304),(929,304)]:
  poly('fff4cf',x-21,y,x+21,y,x+16,y+38,x-16,y+38)
  box(x-23,y-6,46,9,'5a3632',4);box(x-20,y+8,40,17,'bc4638')
  path('cbfffae2',f'{x} {y-13} C{x-14} {y-32} {x+19} {y-32} {x} {y-56}',3)
 o(302,491,139,13,'8190b2c8')
 with g(306,399,1.55):
  leg(-14,0,-22,32,-25,60);leg(13,0,25,31,28,59)
  body(0,0,1,'247d80','coat')
  arm(-23,-58,-51,-22,-22,-17);arm(25,-64,53,-41,84,-58)
  head(0,-134,1,'hat','fear',1,8)
 wallet(529,480,.74,-14)
 o(522,501,58,8,'fffefa')
 for i in range(316):
  x=R(0,960);y=R(0,540)
  if 194<x<409 and 165<y<279:continue
  dot(x,y,R(1,4),'cfffffff')
def night():
 box(0,0,960,540,grad(0,440,'454344','717667','413535'))
 box(0,0,318,284,'283a51')
 for j in range(56):dot(R(0,318),R(0,270),R(2,9),pick(['adc9df','fb9276','556679']))
 for j in range(11):box(0,j*25,323,9,'282536')
 box(0,268,325,23,'332630')
 for j in range(3):
  box(709,32+j*117,262,110,'464a41',3)
  box(792,68+j*117,74,27,'d0c3a8');box(804,105+j*117,50,9,ink)
 soften(3)
 box(368,142,233,90,'314947',4);box(375,149,219,76,'b5a579',2,2)
 txt(484,183,'POLICE',29,'f1e4b7');txt(484,209,'PRECINCT  12',15,'efd19f')
 line(479,0,479,62,ink,8)
 poly(grad(96,494,'80fff7bf','18ffca6b'),378,87,582,87,896,453,55,453)
 path('1f3230','362 91 Q405 44 451 42 451 27 504 27 504 42 Q563 49 600 91')
 o(481,91,119,13,'fff7b0');o(480,103,122,22,'88ffcc7a',0,18)
 for x in [214,756]:box(x-119,242,239,218,'6c3434',35)
 with g(228,411,1.53):
  body(0,0,1,'c16933');head(0,-111,1,'tuft','wow',1,-6)
  arm(20,-38,53,-19,86,-50)
 with g(731,410,1.55):
  body(0,0,1,'50778b','cop');head(0,-114,1,'cop','stern',-1,6)
  arm(-23,-37,-59,-19,-108,-45)
 box(0,402,960,140,grad(402,540,'c8945e','89523e','4b3231'))
 o(465,462,356,62,'70ffe6a5',0,19)
 with g(478,371,1,-6):
  box(-108,-88,216,184,'60fff5d8',5);box(-108,-88,216,184,'eccda5',5,2)
  box(-108,-86,216,38,'fff2d6',3);txt(0,-59,'EVIDENCE',24,'a13730');line(-106,-43,106,-43,'a13730')
  wallet(0,19,1.57,13)
  poly('67ffffff',-106,-40,-62,-40,-99,90)
  poly('67ffffff',93,-39,107,-39,59,91,46,91)
 dot(570,351,14,ink)
 with g(812,490,1,6):
  box(-104,-47,208,110,'ecd09b')
  box(-90,-54,176,103,'ffefcc')
  for j in range(6):line(-70,-34+j*12,45,-34+j*12,'937d66',1)
  line(-48,23,98,-20,ink,8)
for i,scene in enumerate([street,spring,winter,night],1):
 r.seed(i);sf=s.Surface(1920,1080);c=sf.getCanvas();c.scale(2,2);scene()
 pix=sf.makeImageSnapshot().toarray(colorType=s.kRGBA_8888_ColorType)[:,:,:3].astype('f')
 pix+=np.random.default_rng(i).normal(0,2,(1080,1920,1))
 im=Image.fromarray(np.clip(pix,0,255).astype('uint8'));im.save(f'{i}.png');im.resize((960,540),Image.Resampling.LANCZOS).save(f'{i}.jpg',quality=96)
