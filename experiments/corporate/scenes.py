import skia as s, random, math, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from contextlib import contextmanager
from pose import draw_detective
from engine import direction

random.seed(32)
R = random.randint
pick = random.choice
surface = s.Surface(3840, 2160)
c = surface.getCanvas()
c.scale(4, 4)


def col(f):
    return int(f, 16) + (0xFF000000 if len(f) == 6 else 0)


def grad(y, z, *f):
    return s.GradientShader.MakeLinear([(0, y), (0, z)], [col(i) for i in f])


def p(f, l=0, b=0):
    q = s.Paint(AntiAlias=True)
    if isinstance(f, str):
        q.setColor(col(f))
    else:
        q.setShader(f)
    if l:
        q.setStyle(s.Paint.kStroke_Style)
        q.setStrokeWidth(l)
        q.setStrokeCap(s.Paint.kRound_Cap)
        q.setStrokeJoin(s.Paint.kRound_Join)
    if b:
        q.setMaskFilter(s.MaskFilter.MakeBlur(s.BlurStyle.kNormal_BlurStyle, b))
    return q


@contextmanager
def g(x, y, k=1, a=0):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.scale(k, k)
    yield
    c.restore()


def box(x, y, u, v, f, d=0, l=0, b=0):
    c.drawRoundRect(s.Rect.MakeXYWH(x, y, u, v), d, d, p(f, l, b))


def o(x, y, u, v, f, l=0, b=0):
    c.drawOval(s.Rect.MakeXYWH(x - u, y - v, u * 2, v * 2), p(f, l, b))


def dot(x, y, u, f):
    o(x, y, u, u, f)


def line(x, y, u, v, f="302632", l=2):
    c.drawLine(x, y, u, v, p(f, l))


def path(f, t, l=0):
    q = s.Path()
    it = iter(t.replace("C", "C ").replace("Q", "Q ").split())
    q.moveTo(float(next(it)), float(next(it)))
    for a in it:
        if a == "C":
            q.cubicTo(*[float(next(it)) for _ in range(6)])
        elif a == "Q":
            q.quadTo(*[float(next(it)) for _ in range(4)])
        else:
            q.lineTo(float(a), float(next(it)))
    if not l:
        q.close()
    c.drawPath(q, p(f, l))


def poly(f, *v):
    path(f, " ".join(map(str, v)))


ink = "18161b"
gold = "fca311"
skin = "e9b98f"


def edged(t, f, l=6):
    path(f, t)
    path(ink, t + " " + " ".join(t.split()[:2]), l)


def disk(x, y, u, f, l=6):
    dot(x, y, u, f)
    o(x, y, u, u, ink, l)

B,L,P,O,D=box,line,poly,o,dot
I='202132';W='fff5dc';T='147d81';A='ffb53c';F='e45c42'
font=s.Typeface.MakeFromFile('../../fonts/BarlowCondensed-Bold.ttf')
def txt(x,y,t,n,f=W):
 ft=s.Font(font,n);ft.setSubpixel(True);c.drawString(t,x-ft.measureText(t)/2,y+n*.35,ft,p(f))
def rect(x,y,w,h,f,r=3,l=2):
 B(x,y,w,h,f,r);B(x,y,w,h,I,r,l)
def sky(night=False):
 B(0,0,960,540,grad(0,400,*(['152248','545185','ea8566'] if night else ['46badd','fff2ca'])))
 for layer in range(2):
  for x in range(-10,985,47+layer*21):
   y=R(24,222)+layer*75
   f=pick(['293357','182846','224467'] if night else ['57869a','80adbc','7997a8'])
   B(x,y,64,470,f);B(x+12,y-12,31,16,f);L(x+21,y,x+21,y-34,f,2)
   B(x,y,14,445,'30322646')
   for i in range(x+5,x+63,10):
    for j in range(y+8,452,13):
     B(i,j,6,8,pick(['ffce7e','26345a','283d66','778fc2'] if night else ['8fcada','b3dbe0','6e98aa']))
  B(0,0,960,540,'2718345a' if night else '50ffefca')
def windows(n=False):
 sky(n)
 for x in range(0,1000,163):
  P('19ffffff',x,0,x+56,0,x-61,392,x-117,392)
  B(x,0,10,410,I);B(x,0,2,410,'758c99')
 B(0,310,960,7,I);B(0,395,960,20,I)
def floor(y,f,h):
 B(0,y,960,540-y,grad(y,540,f,h))
 for x in range(-800,1700,130):L(480+(x-480)*.27,y,x,540,'35332b42',1)
 for t in [.1,.29,.61]: L(0,y+t*(540-y),960,y+t*(540-y),'39383747',1)
def employee(x,y,k,i,gesture=0):
 sk=['9e5b39','e7ae80','c27a51','f1bc92','764330'][i%5]
 hair=['211b28','bc7236','352432','dcd5c3','241c27'][i%5]
 suit=['285273','207d83','634563','45526a','af413c'][i%5]
 with g(x,y,k):
  O(7,0,51,6,'78211b2a',0,3)
  for z in (-1,1):
   L(z*12,-49,z*17,-4,I,10);L(z*16,-4,z*23,-4,I,11)
  rect(-30,-117,60,81,suit,7,3)
  P('fcf6df',-19,-116,17,-116,0,-64);P(F if i%2==0 else I,-6,-111,6,-111,3,-102,6,-76,0,-64,-6,-76,-3,-102)
  for z in [-1,1]:
   P('373343',z*12,-114,z*23,-95,z*16,-90,z*21,-83,0,-57)
   a,b=(z*51,-131) if z==gesture else (z*41,-54)
   L(z*28,-99,z*46,-81,I,4);L(z*46,-81,a,b,I,4)
   if z==gesture:rect(a-9,b-23,18,33,'38455c')
   elif z==1: B(a-10,b-1,20,16,I,4,3);rect(a-23,b+7,46,31,'7b4535');B(a-4,b+17,8,5,A)
   disk(a,b,6,sk,2)
  if i%5 in (1,4):B(-43,-192,86,88,hair,14);D(33,-182,17,hair)
  rect(-39,-183,78,69,sk,29,3)
  B(-39,-187,78,30,sk,6)
  path(hair,'-41 -147 Q-53 -196 -24 -193 Q48 -207 40 -152 L'.replace(' L',' 24 -173 Q-7 -162 -32 -169'))
  if i%5==0:
   for j in range(6):D(j*13-31,-183+R(-4,4),12,hair)
  for z in (-1,1):
   disk(z*14,-147,8,'fffaf5',2);D(z*14+(2 if i%2 else -2),-147,4.5,I);D(z*14,-149,1.6,W)
   L(z*14-6,-160,z*14+6,-162,I,2)
   if i%3==0:B(z*14-13,-158,26,21,I,4,2)
  O(-24,-134,6,2.5,'95fffbe6',0,1)
  path(I,'-7 -125 Q0 -131 8 -126',2)
def plant(x,y,k):
 with g(x,y,k):
  O(2,0,46,5,'60323140')
  for i in range(-5,6):
   with g(0,-45,R(76,107)/100,i*12):
    path(pick(['17675f','338562','509e63']),'0 0 Q-32 -50 0 -104 Q25 -63 0 0');L(0,0,0,-80,'6384ca96',2)
  P('e1b087',-34,-54,34,-54,24,0,-24,0);B(-36,-57,72,10,W,2)
def hero(x,y,h,m,a,u,v,flip=False):
 with g(x,y):
  if flip:c.scale(-1,1)
  draw_detective(c,0,0,h,m,a,u,v)
def wall():
 sky()
 for start,width in [(0,296),(700,309)]:
  B(start,0,width,355,'c0a38b')
  for j in range(0,345,57):
   for i in range(start+10,start+width-18,41):
    B(i,j,28,44,'f2d9b6');B(i+3,j+3,22,41,'435869');L(i+13,j,i+13,j+44,'ab937d',2)
   B(start,j+47,width,7,'937769')
  B(start,161,width,187,'806f65')
  for i in range(start,start+width,68):
   B(i,162,40,177,'ffdeab');B(i+29,162,12,176,'ba9174')
   for a in range(6):L(i+4+a*4,174,i+4+a*4,332,'d8b188',1)
   for y in [164,331]:B(i-4,y,48,11,'f9d4a5',2)
  B(start,139,width,25,'f4d7b0')
  B(start,135,width,5,'745754')
 for j in range(13):B(0,345-j*3,310-j*2,3,['b18c73','eed2af'][j%2])
 floor(343,'6f7681','363549')
 for i in range(-3,8):P('f7dfb6',i*130,544,i*130+66,544,295+i*57,395,264+i*57,395)
 for j in range(10):employee(35+j*94,359+R(-4,4),R(36,51)/100,j,j%3-1)
 B(0,0,960,372,'1effe2ab')
 for i in range(13):B(717,40+i*6,136,6,'bd3c3c' if i%2==0 else W)
 B(717,40,64,42,'2a4062')
 for i in range(7):
  for j in range(4):D(723+i*9,45+j*10,1.6,W)
 L(714,34,714,159,I,5);D(714,33,5,A)
 with g(771,398):
  O(0,0,171,12,'90211a20',0,5)
  rect(-164,-77,338,66,'f6a318',17)
  P('ffbe24',-133,-73,-55,-128,73,-128,143,-73)
  P('253a52',-112,-79,-51,-121,-7,-121,-7,-79)
  P('405769',2,-121,71,-121,124,-79,2,-79)
  rect(-35,-147,82,20,W);txt(5,-137,'TAXI',16,I)
  B(-155,-74,313,7,'ffda65');txt(10,-43,'NYC   T',20,I)
  for z in [-105,110]:
   disk(z,-17,28,I,2);disk(z,-17,15,'a6afaf',3);D(z,-17,6,I)
  B(-162,-63,26,13,W,6);B(151,-61,22,14,F,4)
 for i in range(2):employee(164+i*123,426+i*11,.94,i+1,1-i)
 L(79,0,79,486,I,11);L(75,0,75,486,'536472',2)
 with g(171,75,1,-6):
  rect(-128,-28,256,56,'15554b',4,4);B(-123,-23,246,46,W,3,1);txt(-2,0,'WALL ST',46)
 rect(56,147,48,113,I,8)
 for j,f in enumerate(['ff5835','574636','294440']):D(80,168+35*j,14,f)
 O(80,168,20,20,'85ff6531',0,10)
 hero(522,493,391,'paper',-9,-6,6)
def coffee(x,y,k):
 with g(x,y,k):
  O(5,2,26,5,'50222a37');P('fff6e0',-18,-48,18,-48,13,0,-13,0);B(-17,-34,34,22,'a7623f',2);B(-21,-53,42,8,I,3)
def boardroom():
 windows();floor(397,'8ea2aa','d5c8ae')
 for x in [0,865]:
  B(x,0,96,403,'89523b')
  for j in range(0,96,9):B(x+j,0,3,402,'522d2a')
 B(0,0,960,34,I)
 for x in [42,507]:B(x,11,392,6,'fffad5',3)
 rect(102,58,437,245,'132944',9,5)
 txt(318,89,'Q3   /   EARNINGS REVIEW',24)
 L(127,112,512,112,'5f8291')
 for x,title,nums,f,hs in [(221,'SALES','+18%','53dfc1',[27,40,51,76]),(418,'PROFIT','−12%','ff765d',[78,66,50,35])]:
  txt(x,135,title,18,'b0d1de');txt(x,168,nums,39,f)
  for j,h in enumerate(hs):B(x-65+j*34,275-h,26,h,f,2)
  L(x-76,276,x+76,276,W)
 plant(878,414,.94)
 hero(665,430,332,'point',-4,-6,-2)
 for x,i in [(98,3),(821,4)]:
  rect(x-74,243,148,180,'273451',19)
  employee(x,549,1.45,i)
 P('633829',-220,550,248,355,717,355,1180,550)
 P(grad(355,540,'e3a56d','905339'),-210,540,248,355,717,355,1170,540)
 for x in range(-150,1200,97):L(480+(x-480)*.36,356,x,540,'39965a41',2)
 for x in [130,802]:
  rect(x-68,345,136,80,'475568',5);D(x,385,10,'b8cad0');B(x-73,424,146,7,I,2)
 coffee(267,445,.97);coffee(687,422,.85)
 with g(471,461,1,-8):
  rect(-93,-43,186,96,W);txt(-34,-24,'QUARTERLY',16,I)
  for j in range(4):B(-75,-4+j*10,73,3,'7295a4')
  for j in range(4):B(13+j*15,-8+j*7,11,46-j*7,F)
  L(82,-19,104,42,I,6)
def bank():
 B(0,0,960,540,grad(0,360,'f5dcae','b3876d'))
 floor(350,'f9dfbb','b39b8d')
 for i in range(6):
  x=23+161*i
  B(x,36,123,297,'856449',60);B(x+5,42,113,280,grad(50,311,'b7e4ec','ffefbf'),56)
  for j in range(2):L(x+41+j*40,52,x+41+j*40,302,'806452',4)
  for y in [98,156,214]:L(x,y,x+123,y,'806452',4)
  P('53fff9c6',x,351,x+113,351,x-99,540,x-316,540)
 rect(80,58,471,78,'194a46',6,4)
 B(86,64,459,66,'f3ce83',4,2)
 txt(316,95,'FEDERAL SQUARE BANK',42)
 disk(827,89,53,'fff4cf',6)
 for j in range(12):
  with g(827,89,1,j*30):L(0,-45,0,-38,I,3)
 L(827,89,829,58,I,4);L(827,89,851,98,I,6)
 B(0,151,960,12,'70513d')
 for x in [101,310,519,728]:
  B(x-91,164,183,121,'813e8294')
  B(x-91,164,183,19,'62433a');txt(x,173,'TELLER   0'+str(1+(x-101)//209),13)
  if x!=310:employee(x,340,.72,x%5)
  for dx in [-98,94]:B(x+dx,154,9,145,'93613a');B(x+dx,156,3,142,'ffdb80')
 B(0,281,960,85,'86553a')
 for j in range(0,960,87):B(j+4,295,80,60,'bb8052',4,2)
 B(0,280,960,13,'473337');B(0,279,960,4,'eece9e')
 for x in [245,375]:L(x,216,310,181,I,2)
 with g(310,232,1,-4):
  rect(-87,-25,174,50,'b8372f',4);B(-82,-20,164,40,W,2,1);txt(0,0,'CLOSED',39)
 plant(915,379,1.1)
 for x,y,k,i in [(190,391,.74,2),(123,422,.92,0),(40,455,1.14,1),(842,438,1.01,3),(947,480,1.39,4)]:employee(x,y,k,i,1 if i%2 else 0)
 for x,y,a,b in [(192,429,403,472),(403,472,488,535),(759,491,1010,549)]:
  path('922a39',f'{x} {y-92} Q{(x+a)/2} {b-18} {a} {b-92}',10)
 for x,y in [(192,429),(403,472),(488,535),(759,491)]:
  O(x+12,y,38,7,'52333351');O(x,y,24,5,'85542e')
  B(x-6,y-99,12,96,'b27c35');B(x-3,y-99,3,93,'fff1a4')
  disk(x,y-104,13,'cc933a',2);D(x-4,y-108,5,'ffe9a2')
 hero(609,491,385,'call',-6,-7,1)
def crate(x,y,w,h,f,n=''):
 rect(x,y,w,h,f,1,2)
 for j in range(7,int(w)-3,10):
  B(x+j,y+5,5,h-10,'46211c30');L(x+j,y+6,x+j,y+h-5,'55fff3b7',1)
 for i in [x+3,x+w-5]:
  for j in [y+3,y+h-5]:B(i,j,3,3,I)
 if n:
  B(x+w*.12,y+h*.33,w*.76,h*.36,'24384c');txt(x+w*.5,y+h*.51,n,h*.26)
def port():
 B(0,0,960,540,grad(0,321,'565290','fe8974','ffd487'))
 D(431,239,87,'fff5bc');D(431,239,96,'55fff59d')
 for i in range(30):B(R(0,930),R(85,264),R(34,174),R(2,6),'42ffdb9a',3)
 for x in range(0,970,17):B(x,R(259,290),26,60,'915365')
 for x in [7,130,547,766,865]:
  for i in [0,52]:L(x+i,304,x+24,180,'5b445c',5)
  L(x-20,209,x+98,209,'5b445c',7);L(x+24,180,x+98,209,'5b445c',2)
 B(0,301,960,133,grad(301,412,'ac656d','374e69'))
 for j in range(380):
  x=R(0,950);y=R(302,411);B(x,y,R(7,59),R(1,3),pick(['ffba69','ffe194']) if abs(420-x)<R(32,98) else '657b758c')
 P('2d304e',-12,276,344,276,300,329,0,329)
 B(0,313,310,12,'9e3c44')
 for i in range(6):
  for j in range(2):crate(i*48,255-j*21,47,21,pick(['864250','d87a47','37606d']))
 B(32,188,53,88,'ffcf90');B(24,193,70,14,I)
 for x in range(29,94,12):B(x,195,7,9,'ffb957')
 L(47,189,47,148,I,3)
 for x in (761,923):
  L(x,0,x-64,401,'492b45',34);L(x-13,0,x-77,401,'bb4a36',10)
 for j in range(5):L(753-j*12,j*80,896-j*12,j*80+80,'512f45',9)
 B(0,0,960,38,'3a2d47')
 for j in range(16):L(60*j,33,60*j+42,0,'9d4241',8)
 for x in [135,370]:
  for dx in [-6,6]:L(x+dx,0,x+dx,94,I,3)
 B(99,86,304,13,I);B(107,87,290,6,A)
 crate(100,99,303,119,'10787f','PACIFIC   047')
 for x in range(0,961,96):L(x,365,x,415,I,5)
 for y in [365,388]:L(0,y,960,y,I,4)
 B(0,410,960,130,grad(410,540,'9b7165','523947'))
 for x in range(-70,1100,41):P('ffc455',x,490,x+21,490,x-5,513,x-26,513)
 for x in [74,166]:
  employee(x,446,.86,x%5)
  O(x,289,36,19,A);B(x-41,289,82,7,'ffc839',3)
  B(x-22,360,44,7,'ffcc34')
 hero(611,483,337,'glass',6,-6,-6)
 crate(813,336,212,116,'c25032');crate(783,452,218,115,'304566')
 for x,y in [(478,110),(523,67),(469,87)]:
  path(I,f'{x-12} {y-4} Q{x-4} {y-5} {x} {y+3} Q{x+4} {y-6} {x+12} {y-6}',2)
def audit():
 windows(True)
 for j in range(200):
  x=R(0,960);y=R(0,371);L(x,y,x-3,y+9,'4aa1e4ff',1)
 B(0,0,960,400,'49111936')
 rect(20,156,320,182,'1b3b4b',7,5)
 B(30,166,300,19,'466277')
 txt(125,175,'ACCOUNTS PAYABLE     /     JUNE',12)
 for i in range(6):
  y=194+i*22
  B(38,y,282,17,'85522030' if i in [1,2] else '344c64')
  D(47,y+8,3,F if i in [1,2] else '7cd5b7')
  txt(123,y+8,'INV   '+str([823,824,824,825,826,827][i]),12)
  txt(266,y+8,['$1,284','$8,400','$8,400','$7,580','$2,600','$1,250'][i],12)
 for i in range(5):
  x=795+i*33
  rect(x,218+i%2*11,32,184,['345472','8c4b51','0f6573'][i%3])
  B(x+6,245,20,52,W,1);disk(x+16,328,8,I,1)
 hero(636,621,593,'lens',-11,-6,7)
 B(0,382,960,158,grad(382,540,'815043','382338'))
 P('3bffb142',106,202,176,150,625,526,40,526)
 O(303,461,304,61,'5fffb94b',0,28)
 for x,a in [(226,-7),(421,6)]:
  with g(x,457,1,a):
   B(-91,-57,186,143,'67392723',3)
   rect(-94,-65,183,147,'fff2ca',2)
   txt(-49,-45,'INVOICE',19,I);txt(52,-45,'#824',22,'ab2b24')
   O(52,-44,32,17,'c43226',2)
   for i in range(4): B(-79,-19+i*8,83-i%2*23,3,'948671')
   txt(48,-2,'$8,400',23,I);L(-78,19,73,19,I)
   for i in range(3):B(-78,31+8*i,146,2,'beac8e')
 coffee(808,471,1.55)
 for i in range(4):
  rect(843,471-i*19,181,19,['295c65','ae5947'][i%2]);B(849,475-i*19,153,9,W)
 O(49,467,70,11,I)
 L(49,461,9,255,I,15);L(9,255,123,135,I,15)
 for x,y in [(9,255),(123,135)]:disk(x,y,12,'526781',4)
 with g(137,154,1,-32):
  P('276063',-24,-26,24,-26,64,34,-64,34)
  O(0,34,64,10,'fff788');O(0,37,60,14,'baffcd4d',0,12);D(0,36,13,'fff8dd')
if __name__=='__main__':
 import sys
 out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
 fs=[wall,boardroom,bank,port,audit]
 direction.check(Path.cwd(),json.load(open('script.json')),[dict(draw=fn,dur=1/30,beats=[],action=act) for fn,act in zip(fs,['read the morning selloff','point to the falling profit','notice the closure','watch the hoist','compare matching numbers'])],30)
 for i,fn in enumerate(fs,1):
  random.seed(i);fn()
  im=Image.fromarray(surface.makeImageSnapshot().toarray(colorType=s.ColorType.kRGBA_8888_ColorType)).convert('RGB')
  for w,ext in [(1920,'png'),(960,'jpg'),(320,'thumb.jpg')]:im.resize((w,w*9//16),Image.Resampling.LANCZOS).save(out/f'{i}.{ext}',quality=96)
