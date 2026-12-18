import study as a
from study import *
from pathlib import Path
lime='99ff48'
a.detective=lambda *args,**kwargs: None
def tag(x,y,k,r=0):
 with group(x,y,k,r):
  halo(0,0,168,120,'75e738',.53)
  rect(-51,-24,102,57,'0a1013',11)
  rect(-50,-28,100,55,V(-28,23,'35453d','111c23'),10)
  rect(-46,-24,92,46,'729166',8,1)
  rect(-40,-17,29,34,lime,6)
  text(-25,6,'07',16,K,width=22)
  for i in range(3):line(-1+6*i,-10,-1+6*i,10,'617968',2)
  light(29,0,lime,5,37)
  for x in [-42,42]:
   for y in [-20,19]:circ(x,y,1.35,'a4bc9e')
def lens(sigma):
 im=a.surf.makeImageSnapshot();c=a.c;c.save();c.resetMatrix()
 c.drawImage(im,0,0,sk.SamplingOptions(),sk.Paint(ImageFilter=sk.ImageFilters.Blur(sigma*S,sigma*S)));c.restore()
def pursuit():
 a.coupe=lambda *args: None
 with group(-181,-110,1.34):highway()
 a.coupe=coupe
 lens(1.75)
 with group(344,440,2.31):coupe(0,0,1)
 halo(347,409,209,110,'73ed47',.32)
 tag(341,412,.95)
 detective(799,653,2.06,'ffd791','ff9756','road',tilt=-8)
 rain(.5)
def wood(y):
 rect(0,y,960,540-y,V(y,540,'63302a','af6533','602d26'))
 for j in range(235):
  x=R(0,960);u=R(y,540);line(x,u,x+R(10,226),u,'2c361310',R(.4,2))
 for j in range(y+43,540,59):line(0,j,960,j,'70291a17',2)
def roomshot():
 wood(0)
 with group(55,48,.55):motel()
 for j in range(4):rect(39+136*j,35,10,327,'3b2022')
 rect(40,32,551,325,'321d20',4,14)
 rect(52,44,528,302,'4421385a')
 lens(2)
 halo(731,200,375,285,'ffb342',.5)
 rect(604,181,274,388,'7b182b',49)
 detective(704,566,1.82,'ffc36e','ff9c47','file',look=-1,tilt=-7)
 wood(372)
 oval(188,397,97,16,'66341b1b')
 rect(171,160,14,235,H(171,185,'633218','fcb445','764420'))
 oval(177,392,63,13,'522717');oval(177,387,53,10,'c97724')
 poly(V(165,402,'99ffce6f','19ffac38'),65,165,281,165,432,407,-85,407)
 halo(163,180,257,241,'ffa62d',.71)
 poly(V(57,184,'b6462b','ffad49','ffe998'),109,59,234,59,285,182,57,182)
 oval(171,182,114,10,'fff2ae')
 halo(412,433,259,99,'b4ec39',.3)
 with group(432,448,1.65,-9):
  oval(0,9,64,29,'660c191b')
  circ(56,0,18,'e9b454',4);rect(72,-6,58,12,G,2);rect(108,0,9,14,G);rect(121,0,8,11,G);tag(0,0,1)
def cargo():
 with group(-331,-7,1.44):
  with palette(**{'ec8f1d':'63ce3f','ffc349':lime,'ff9725':'7ff725'}):port()
  halo(650,134,153,119,'82ff38',.26)
  for x in [596,705]:light(x,111,lime,2.6,37)
 detective(161,613,1.86,'ffcf7a','6ed7e2','dock',tilt=5)
def evidence():
 wood(0)
 rect(50,26,860,491,'183936',28);rect(60,36,840,471,'bb9359',22,2)
 halo(467,231,598,431,'ffd47a',.51)
 with group(459,261,1,-7):
  rect(-185,-203,392,442,'6a00000a',0,0,8)
  rect(-193,-210,390,444,'ffedc5',2)
  text(-18,-152,'NORTH STAR',35,'423527',width=252)
  compass(146,-164,29,'523523')
  line(-154,-131,155,-131,'6e5e42',3)
  text(-36,-97,'CARGO MANIFEST',20,'6b5749',width=236)
  for j in range(6):
   y=-58+j*42
   if j==2:rect(-164,y-24,330,33,'b1ef55')
   text(-104,y,f'BOX  {j+5:02d}',17,'453329')
   text(73,y,'EMPTY' if j==2 else 'RECEIVED',17,'453329')
   line(-154,y+9,155,y+9,'937957',.8)
  oval(75,17,63,23,'b72e20',3.5)
 with group(153,267,.86,9):
  rect(-118,-90,248,204,'80301912',0,0,6)
  rect(-124,-98,248,204,'fff6d9')
  with clip((-114,-88,114,-88,114,70,-114,70)):
   with group(-561,-122,.82):
    with palette(**{'ec8f1d':'63ce3f','ffc349':lime}):port()
  text(0,95,'PIER  07',16,K)
 tag(725,352,1.45,12)
 with group(783,123,1,34):
  line(0,85,0,254,K,24);line(0,84,0,95,G,17)
  circ(0,0,84,'7052acaa');circ(0,0,85,K,15);circ(0,0,86,G,8)
  shape('aaffffff','M-63 6 Q-63 -48 -20 -61',6)
 rect(0,0,960,540,V(395,540,'000a0311','750a0311'))
def final():
 sky(330,688,119,44,['27131d','80242f','e14b57','ffd791'],'ffebad','fc9b62')
 skyline(332,['ae5160','763448','37263a'],['ffc486','ffa65d'],4)
 bridge();copter(397,58,.7)
 rect(0,330,960,210,'382035');reflect(330)
 lens(1.6)
 rect(0,407,960,133,V(407,540,'91534a','331b27'))
 detective(212,650,2.23,'ffb174','afff79','file',look=1,tilt=7)
 rect(452,235,439,174,K,16);rect(465,246,413,154,'612433',11)
 for i in range(9):rect(473+i*44,254,37,137,'852e39',9)
 poly(K,451,378,888,378,943,488,403,488)
 rect(403,474,540,49,K,8)
 for x in [457,845]:rect(x,479,39,30,G,4)
 halo(673,396,391,184,'75e738',.62)
 for i in range(3):
  for j in range(2):
   x=472+135*i-11*j;y=362+52*j
   rect(x,y,126,55,'476535',4)
   for k in range(6):rect(x,y+k*2,126,46,'bada80',3);line(x,y+45+k*2,x+125,y+45+k*2,'536342')
   rect(x+6,y+16,114,35,'64873c',1,2);text(x+63,y+44,'$',29,'44612a');rect(x+9,y+9,19,47,'f7ce6e')
 tag(657,412,1.25,-7)
for i,fn in enumerate([pursuit,roomshot,cargo,evidence,final],1):
 a.out=Path("pilot");a.out.mkdir(exist_ok=True);a.bright=False;a.rng=np.random.default_rng(i);a.rr.seed(41+i)
 a.surf=sk.Surface(960*S,540*S);a.c=a.surf.getCanvas();a.c.scale(S,S);fn();finish(i)
