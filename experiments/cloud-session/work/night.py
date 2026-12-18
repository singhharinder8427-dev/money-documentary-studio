import skia as s,random as r, numpy as np
from PIL import Image
R=r.uniform
K='0b1021';A='ffb43e';W='fff0bb';B='263452';T='66ebec';F='ff5667'
def col(h):return int((('ff'+h) if len(h)==6 else h),16)
def p(h,w=0):
 a=s.Paint(AntiAlias=True)
 if isinstance(h,str):a.setColor(col(h))
 else:a.setShader(h)
 if w:a.setStyle(s.Paint.kStroke_Style);a.setStrokeWidth(w);a.setStrokeCap(s.Paint.kRound_Cap)
 return a
def grad(y,z,a,b):return s.GradientShader.MakeLinear([(0,y),(0,z)],[col(a),col(b)])
def box(x,y,w,h,f,d=0,l=0):c.drawRoundRect(s.Rect.MakeXYWH(x,y,w,h),d,d,p(f,l))
def dot(x,y,a,b,f):c.drawOval(s.Rect.MakeXYWH(x-a,y-b,2*a,2*b),p(f))
def glow(x,y,a,f):dot(x,y,a,a,s.GradientShader.MakeRadial((x,y),a,[col(f),col('00'+f[-6:])]))
def line(x,y,u,v,h,w=2):c.drawLine(x,y,u,v,p(h,w))
def poly(h,*v):
 q=s.Path();q.moveTo(*v[:2])
 for i in range(2,len(v),2):q.lineTo(*v[i:i+2])
 q.close();c.drawPath(q,p(h))
def label(x,y,t,z,h):
 f=s.Font(s.Typeface('DejaVu Sans',s.FontStyle.Bold()),z);c.drawString(t,x-f.measureText(t)/2,y,f,p(h))
def city(y,m,h):
 box(0,0,960,540,grad(0,y,'080e29',h))
 for _ in range(130):dot(R(0,960),R(0,y),.7,.7,'99ffffff')
 glow(m,89,162,'66fff7bd');dot(m,89,33,33,W)
 for j,b in enumerate(['55314a71','a51e2b4d','121b34']):
  x=-20
  while x<960:
   w=r.randrange(35,93);u=int(y-R(42,188-j*35))
   box(x,u,w,y-u,b);box(x+8,u-10,16,10,b)
   if r.random()<.3:line(x+15,u,x+15,u-27,b);dot(x+15,u-27,2,2,F)
   for i in range(x+6,x+w-6,12):
    for k in range(u+8,y-6,15):
     if r.random()<.37:box(i,k,6,5,r.choice(['65ffc976','558adcea','35ffffff','97ffae55']))
   x+=w+2
 box(0,y,960,540-y,grad(y,540,'344464',K))
def shine(x,y,h,n=140):
 for i in range(n):
  a=R(0,1);dot(x+R(-1,1)*(12+a*40),y+(540-y)*a,R(2,21),R(.3,1.5),r.choice(['23','47','15'])+h)
def man(x,y,k,back=False,folder=False):
 c.save();c.translate(x,y);c.scale(k,k)
 dot(0,0,82,9,'88030814')
 for i in [-1,1]:
  line(14*i,-65,16*i,-8,K,18);box(17*i-13,-14,27,14,'080910',6)
  line(31*i,-131,44*i,-74,K,21);line(31*i,-131,44*i,-74,B,15);dot(44*i,-72,8,9,'edb37f')
 poly(K,-33,-148,33,-148,44,-38,-44,-38)
 poly(grad(-142,-41,'354560','121929'),-30,-146,29,-146,40,-42,-40,-42)
 box(-36,-87,72,9,K);box(-8,-87,16,9,'c19252',1,2)
 if not back:
  poly('ffecd1',-18,-145,18,-145,0,-99);poly(K,-5,-142,5,-142,3,-129,6,-111,0,-99,-6,-111)
  for i in [-1,1]:poly('52617b',i*28,-145,0,-95,i*32,-119,i*23,-124,i*34,-133)
  if folder:
   c.save();c.rotate(-14);box(6,-102,65,46,'d89a4f',3);box(10,-106,24,7,A,2);label(38,-77,'FILE 07',10,K);line(62,-65,62,-57,K,17);dot(62,-65,9,9,'edb37f');c.restore()
 dot(0,-189,59,56,K);dot(0,-190,56,54,grad(-208,-136,'372737','191425') if back else grad(-215,-145,'ae694d','ffd39a'))
 if not back:
  for i in [-1,1]:
   a=i*20+4;box(a-18,-198,36,23,'fce2c4',6);box(a-18,-198,36,23,K,6,4);dot(a+4,-187,3.8,6,K);line(a-11*i,-202,a+10*i,-208,K,3)
  line(1,-188,7,-188,K,4);line(-5,-158,16,-159,K,3)
 poly(K,-54,-218,-45,-262,-32,-268,0,-263,34,-268,46,-260,54,-218)
 poly(grad(-265,-218,'79503a','352334'),-50,-219,-42,-259,-31,-265,0,-260,32,-265,43,-257,50,-219)
 box(-49,-231,98,12,A,2);dot(0,-217,82,10,K);dot(0,-219,79,6,'57392f');line(-69,-221,-29,-224,'f6ae63',2)
 c.restore()
def lamp(x,y,k):
 c.save();c.translate(x,y);c.scale(k,k)
 line(0,0,0,-302,K,10);line(0,-302,75,-327,K,8);box(53,-333,67,12,K,6);box(60,-322,54,5,W,3)
 poly(grad(-318,0,'6effca70','06ffcf77'),60,-318,114,-318,232,0,-72,0);glow(87,-316,100,'acffb945');dot(87,0,146,12,'33ffc56a');c.restore()
def rain():
 for _ in range(760):
  x=R(0,980);y=R(0,540);line(x,y,x-4,y+10,'2abbddff',.9)
for n in range(5):
 r.seed(n+41);surf=s.Surface(1920,1080);c=surf.getCanvas();c.scale(2,2)
 if n==0:
  city(304,623,'ba6572')
  for i in [-1,1]:
   poly('56617a',480+i*51,304,480+i*710,540,480+i*970,540,480+i*80,304)
   line(480+i*48,304,480+i*676,540,'aeafbf',3)
   for z in [.06,.14,.33,.72]:lamp(480+i*(55+700*z),304+236*z,z)
  for y in [312,325,350,394,470]:
   d=(y-302)*.055;poly(A,480-d,y,480+d,y,480+1.45*d,y+7*d,480-1.45*d,y+7*d)
  for x in [286,418]:shine(x,382,F);glow(x,384,70,'77ff4433')
  dot(352,404,109,11,K)
  for x in [273,403]:box(x,365,28,40,K,5)
  box(261,339,182,54,K,11);poly(K,271,344,297,302,408,302,434,344);poly('535875',284,336,302,309,403,309,419,336)
  box(265,344,174,24,B,6);box(332,370,40,13,'dfc398',2)
  for x in [291,413]:box(x-23,352,46,8,F,3);glow(x,356,45,'acff2020');box(x-20,354,40,3,'ffb089')
  lamp(666,488,1.42);shine(793,475,A);man(791,481,1.13,True);rain()
 if n==1:
  city(319,813,'895586')
  box(0,158,960,221,'482739');box(0,176,960,202,grad(176,378,'162039','514055'))
  for x in range(-30,960,240):
   box(x,215,77,155,K);box(x+5,220,67,149,'285866');dot(x+60,301,4,4,A);label(x+39,253,'0'+str(4+(x+30)//240),16,W)
   box(x+90,224,135,96,K);box(x+96,230,123,84,grad(230,315,'ffae55','9d4e4a'))
   for y in range(232,315,8):box(x+96,y,123,3,'803b2538')
   box(x+155,229,6,86,K);glow(x+39,197,57,'aaffbe54');box(x+25,194,28,6,W)
  box(0,165,960,5,F);box(0,370,960,12,K)
  for x in [102,348,594,840]:shine(x,382,A)
  for x in [115,271]:box(x,76,11,364,K)
  box(40,48,311,104,K,19);box(48,56,295,88,F,14,4);glow(184,96,190,'55ff2255');label(195,119,'MOTEL',68,'ff939d');label(194,118,'MOTEL',66,'ffe5c5')
  box(133,155,134,39,K,4);label(200,181,'VACANCY',20,T);shine(196,411,F);man(665,497,1.46,False,True);rain()
 if n==2:
  city(264,301,'268e9b')
  for x in range(0,960,53):shine(x,264,r.choice([T,A,'7391e5']),71)
  for x in [585,815]:
   line(x,245,x,68,B,12);line(x-85,107,x+107,107,B,10);line(x-76,107,x,68,B);line(x,68,x+101,107,B);line(x-65,108,x-65,164,K);dot(x,68,4,4,F)
  poly(K,355,290,928,290,885,348,399,348);line(386,329,895,329,'b34640',6)
  for i in range(4):
   for j in range(2):
    x=471+i*108;y=199+j*46;box(x,y,106,44,['954348','205b6a','b47743','363c59'][(i+j)%4])
    for u in range(x+4,x+105,9):line(u,y+4,u,y+40,'4408152b',3)
  box(387,233,75,57,'8096a0');box(379,221,92,34,K)
  for x in [389,415,441]:box(x,229,18,15,W)
  label(495,316,'NORTH STAR',15,'aec6ca');glow(422,234,64,'68ffe078')
  poly('342936',0,348,380,348,739,540,0,540)
  for y in range(350,540,23):line(0,y,380+(y-348)*1.86,y,K,4)
  for x,y in [(360,371),(545,475),(67,435)]:box(x,y-86,36,92,K,6);dot(x+18,y-85,18,5,'716054');box(x,y-61,36,6,'92694b')
  man(231,464,1.24,True)
 if n==3:
  city(333,478,'555cb1')
  for side in [0,1]:
   c.save()
   if side:c.translate(960,0);c.scale(-1,1)
   poly('19203a',0,0,365,0,365,336,0,512)
   for x in [48,157,235,294,340]:
    line(x,0,x,510-x*.48,K,9);box(x+6,70,34,101,'313553')
    for y in range(74,170,12):box(x+8,y,30,6,K)
   for y in [180,197,236]:line(0,y,366,280+(y-180)*.27,K,6)
   c.restore()
  for x in [384,420,456,492,528,564]:line(x,264,x,336,K,6)
  line(366,277,594,277,K,7);shine(479,340,T)
  box(71,215,167,54,K,5);label(155,251,'EXIT  →',31,T);glow(150,245,159,'4450ffff')
  man(304,477,1.24)
  poly('52ffe8a4',389,375,393,389,834,508,834,408);dot(815,458,92,48,'66fff5ab')
  box(349,370,48,19,K,5);dot(359,386,10,10,'edb37f');dot(397,380,5,10,W);glow(399,380,55,'baffd97c')
  c.save();c.translate(750,454);c.rotate(-9);box(-55,-25,110,54,'ffcd78',3);poly('cb833c',-55,-22,0,14,55,-22);poly('ffe0a1',-55,-25,0,8,55,-25);dot(0,6,10,9,'ae3234');c.restore()
 if n==4:
  city(389,715,'f98659')
  for x in [520,862]:
   for i in range(-171,171,19):
    y=113+175*(1-(1-abs(i)/171)**2);line(x+i,y,x+i,312,'504157');dot(x+i,y,2,2,W)
   for i in range(-171,171):line(x+i,288-175*(1-abs(i)/171)**2,x+i+1,288-175*(1-abs(i+1)/171)**2,K,4)
   box(x-11,94,22,295,'282039');dot(x,94,4,4,F)
  box(0,308,960,19,K);box(0,367,960,173,'121427');box(0,367,960,12,'756078')
  for i in range(9):box(25+i*118,378,4,162,K)
  man(248,659,2.3,False,True)
  box(595,399,253,108,K,12);box(602,406,239,92,'313048',7);box(681,375,78,27,K,6,10);box(600,433,241,6,K)
  for x in [635,788]:box(x,424,22,22,A,3)
  label(721,478,'07',21,'ac98a3')
 a=surf.makeImageSnapshot().toarray(colorType=s.kRGBA_8888_ColorType)[:,:,:3]
 im=Image.fromarray(np.clip(a.astype(float)+np.random.default_rng(n).normal(0,2.6,(1080,1920,1)),0,255).astype('uint8'))
 im.save(f'../output/night/{n+1}.png');im.resize((960,540),Image.Resampling.LANCZOS).save(f'n{n}.jpg',quality=95)
