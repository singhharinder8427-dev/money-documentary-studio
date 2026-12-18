from pathlib import Path
import os,sys,subprocess as sp,math,json,wave
from PIL import Image
import numpy as np
root=Path('/workspace/money-documentary-studio')
os.chdir(root/'experiments/corporate')
sys.path.insert(0,str(Path.cwd()))
import scenes as m
s=m.s
w=Path('/workspace/work/tn'); out=Path('/workspace/output')
lines=["June twenty-fifth, two thousand three. Tennessee. Two brothers walked out of their house carrying rifles.","They were just teenagers. William was fifteen. His brother Joshua was thirteen.","There was a highway near their home. That day, the brothers opened fire on passing cars.","At that very moment, forty-five-year-old Aaron was on his way home with his cousin.","Aaron told his cousin, “Look out the window. Look at those beautiful flowers.”"]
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
proc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1280x720','-r','30','-i','-','-i',str(w/'voice.wav'),'-c:v','libx264','-threads','4','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-t','30','-movflags','+faststart',str(out/'Tennessee-opening.mp4')],stdin=sp.PIPE)
for i,n in enumerate(frames):
 for j in range(n):
  t=j/30;u=j/n
  if i in (0,1):
   B(0,0,960,540,m.grad(0,540,'344759','172a37'))
   for h in range(0,600,24):L(0,h,960,h+90,'293444',2)
   m.c.save();m.c.translate(-u*9,-u*6);m.c.scale(1+.022*u,1+.022*u)
   m.hero(774,501,365,'lens',-6,-4,4)
   with m.g(325,250,1,-3+u):
    B(-235,-154,483,328,'412c26',9);B(-240,-162,475,327,'c39054',8);B(-231,-147,453,298,'f6e8c9',3)
    txt(-77,-107,'TENNESSEE  /  CASE NOTES',24,ink);L(-209,-79,205,-79,'9e8d76')
    if i==0:
     txt(0,-10,'JUNE 25, 2003',63,ink);txt(0,57,'Two brothers leave home',29,'765a46')
    else:
     for k,(a,b) in enumerate([('WILLIAM','15'),('JOSHUA','13')]):
      y=-39+k*87;txt(-90,y+15,a,35,ink);txt(118,y+15,b+' YEARS OLD',29,'934d39');L(-195,y+49,190,y+49,'ae9a80')
   m.c.restore()
  else:
   town(t)
   if i==2:
    car(60+u*820,391,.72);car(960-u*630,456,1.13)
    tag(35,30,'TENNESSEE   /   JUNE 2003')
   elif i==3:
    car(270+u*365,428,1.65)
    for k in range(19):flower(k*64-u*126,510,.8,t)
   else:
    for k in range(30):flower(k*48-u*300,406+30*math.sin(k),1.2+(k%3)*.26,t)
    P('233241',0,0,127,0,48,460,0,474);P('1a2938',0,455,960,410,960,540,0,540)
    B(0,0,960,29,'233241')
  if i and j<6:B(0,0,960,540,f'{int(115*(1-j/6)):02x}142436')
  im=c.makeImageSnapshot()
  if j==n//2:im.save(str(w/f'proof{i}.png'))
  proc.stdin.write(im.toarray(colorType=s.ColorType.kRGBA_8888_ColorType).tobytes())
proc.stdin.close();assert proc.wait()==0
def stamp(f):
 ms=round(1000*f/30);return f'00:00:{ms//1000:02},{ms%1000:03}'
(out/'Tennessee-opening.srt').write_text('\n\n'.join(f'{i+1}\n{stamp(sum(frames[:i]))} --> {stamp(sum(frames[:i+1]))}\n{l}' for i,l in enumerate(lines)))
print(frames)
