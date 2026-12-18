from pathlib import Path
import os,sys,subprocess as sp,math,json,wave
from PIL import Image
import numpy as np
root=Path('/workspace/money-documentary-studio')
os.chdir(root/'experiments/corporate')
sys.path.insert(0,str(Path.cwd()))
import scenes as m
s=m.s
w=Path('/workspace/work/tn2'); out=Path('/workspace/output')
lines=["A split second later, a bullet shattered the window and struck Aaron in the head. He died at the scene.","In another car, a nineteen-year-old woman was hit by eight bullet fragments.","Two days later, police took William and Joshua into custody. Investigators asked the brothers why they had opened fire.","The brothers said they'd been bored at home. They wanted to try something from a video game in real life.","The game they named was Grand Theft Auto. G T A, for short."]
ds=[]
for i,l in enumerate(lines):
 p=w/f'{i}.txt';p.write_text(l.replace('“','').replace('”','')); wav=w/f'{i}.wav'
 sp.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'flite=textfile={p}:voice=slt',str(wav)],check=True)
 with wave.open(str(wav)) as f:ds.append(f.getnframes()/f.getframerate())
frames=[round(d/sum(ds)*900) for d in ds];frames[-1]+=900-sum(frames)
aud=[]
for i,n in enumerate(frames):
 p=w/f'a{i}.wav'
 sp.run(['ffmpeg','-v','error','-y','-i',str(w/f'{i}.wav'),'-af',f'atempo={ds[i]/(n/30-.26)},apad','-t',str(n/30),'-ar','48000',str(p)],check=True);aud.append("file '"+str(p)+"'")
(w/'list').write_text('\n'.join(aud))
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(w/'list'),'-c:a','pcm_s16le',str(w/'voice.wav')],check=True)
c=s.Surface(1280,720); m.c=c.getCanvas();m.c.scale(4/3,4/3)
B,L,O,P,D,txt=m.B,m.L,m.O,m.P,m.D,m.txt
cream='ffedcc';ink='223145'
def tag(x,y,t):
 B(x,y,240,27,'dc192d40',3);txt(x+120,y+13,t,15,cream)
def town(t):
 B(0,0,960,540,m.grad(0,500,'77b6ca','f4d5a4'))
 D(767,96,49,'fff2bc')
 for j in range(38):
  x=j*29; yy=245+32*math.sin(x*.011+t*.04)
  O(x,yy,58,35,'70958b')
 B(0,262,960,282,'8fa477')
 for j in range(13):
  x=j*91-t*2;L(x,312,x,348,'594f49',8);O(x,298,34,39,'456f66')
 for x,y in [(44,244),(374,251),(756,236)]:
  B(x,y,191,104,'e2bd98');P('88594b',x-17,y+2,x+77,y-52,x+207,y+2)
  for k in [18,78,142]:B(x+k,y+22,29,43,'588090');L(x+k+15,y+22,x+k+15,y+65,cream,2)
 B(0,365,960,175,'726c65');B(0,361,960,6,'f8dfac')
 for j in range(15):B(j*99-t*8,431,56,4,'ebc86d')
def car(x,y,k):
 with m.g(x,y,k):
  m.rect(-82,-30,170,30,'226877',9);P('306c79',-61,-29,-33,-57,33,-57,61,-29)
  P('badad9',-48,-33,-28,-52,-5,-52,-5,-33);P('90bfc4',1,-52,29,-52,49,-33,1,-33)
  for z in [-49,50]:m.disk(z,0,15,ink,2);D(z,0,8,'a4bac4')
  B(72,-23,13,6,'fff0a0')
def flower(x,y,k,t):
 with m.g(x,y,k,4*math.sin(t+x)):
  L(0,0,0,-36,'356345',3);P('598d49',0,-13,-17,-26,-12,-14)
  for j in range(8):O(8*math.cos(j*.785),-37+8*math.sin(j*.785),6,5,'fff4d5')
  D(0,-37,5,'e5a43a')
proc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1280x720','-r','30','-i','-','-i',str(w/'voice.wav'),'-c:v','libx264','-threads','4','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-t','30','-movflags','+faststart',str(out/'Tennessee-part-two.mp4')],stdin=sp.PIPE)
for i,n in enumerate(frames):
 for j in range(n):
  t=j/30;u=j/n
  if i==0:
   town(5.32+t)
   for k in range(30):flower(k*48-298-t*29,406+30*math.sin(k),1.2+(k%3)*.26,5.32+t)
   P('233241',0,0,127,0,48,460,0,474);P('1a2938',0,455,960,410,960,540,0,540);B(0,0,960,29,'233241')
   dark=min(210,int(max(0,t-1.1)*58))
   if dark:B(0,0,960,540,f'{dark:02x}172938')
   if t>3.2:
    txt(480,229,'AARON',62,cream);L(406,269,554,269,'ddb678',2);txt(480,301,'45 YEARS OLD',24,cream)
  elif i==1:
   town(t);car(570-u*19,426,2.1)
   B(0,0,960,540,'413a4255');tag(44,40,'THE SECOND VEHICLE')
   with m.g(200,303-u*8,1,-5):
    B(-150,-77,300,154,'fcf0d7',5);txt(0,-38,'CASE SUMMARY',23,'7a6051');L(-123,-12,123,-12,'b99b76')
    txt(0,25,'PASSENGER  /  AGE 19',31,ink)
  elif i==2:
   B(0,0,960,540,m.grad(0,540,'4a6a71','182535'));B(0,402,960,138,'634736')
   for k in range(6):L(0,409+k*24,960,409+k*26,'745344',2)
   m.hero(756,483,360,'lens',-8,-5,3)
   with m.g(320,249,1.0+.04*u,-3+u):
    B(-220,-151,446,302,'2d2424',7);B(-223,-156,442,302,'f3dfb8',6)
    B(-223,-156,442,45,'944b3c',5);txt(0,-133,'TENNESSEE   /   CASE TIMELINE',21,cream)
    txt(0,-44,'TWO DAYS LATER',51,ink);L(-175,3,175,3,'a98b65')
    txt(0,36,'WILLIAM   +   JOSHUA',31,ink);txt(0,91,'Taken into custody',27,'785344')
  else:
   B(0,0,960,540,m.grad(0,540,'364956','142333'))
   for k in range(8):B(0,43+k*20,960,6,'39342136')
   m.hero(744,485,359,'lens',-7,-5,3)
   B(0,396,960,144,m.grad(396,540,'967359','473528'))
   with m.g(326,258,1+.025*u,-4 if i==3 else -2):
    B(-219,-133,446,286,'543926',7);B(-227,-141,445,286,'f3e1bf',5)
    txt(0,-102,'INTERVIEW NOTES    /    REPORTED ACCOUNT',20,'675956')
    L(-202,-75,202,-75,'b19677',2)
    txt(0,-12,'BORED AT HOME' if i==3 else 'GRAND THEFT AUTO',47,ink)
    txt(0,52,'They described copying a game.' if i==3 else 'GTA',30,'964836')
   with m.g(162+8*u,471,1,-6):
    m.rect(-102,-32,204,64,'394451',9);B(-81,-18,76,33,'132735',4)
    D(-66,-2,9,'a7b5ae');D(-32,-2,9,'a7b5ae');D(9,-9,4,'ec685b');txt(53,-7,'REC',17,cream)
    for k in range(7):B(17+9*k,9,5,3+8*abs(math.sin(t*6+k)),'8fc8ad')
  if i and j<6:B(0,0,960,540,f'{int(115*(1-j/6)):02x}142436')
  im=c.makeImageSnapshot()
  if j==n//2:im.save(str(w/f'proof{i}.png'))
  proc.stdin.write(im.toarray(colorType=s.ColorType.kRGBA_8888_ColorType).tobytes())
proc.stdin.close();assert proc.wait()==0
def stamp(f):
 ms=round(1000*f/30);return f'00:00:{ms//1000:02},{ms%1000:03}'
(out/'Tennessee-part-two.srt').write_text('\n\n'.join(f'{i+1}\n{stamp(sum(frames[:i]))} --> {stamp(sum(frames[:i+1]))}\n{l}' for i,l in enumerate(lines)))
print(frames)
