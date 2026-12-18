from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path('../output')
w=800;h=450;gap=14;head=72
img=Image.new('RGB',(2*w+gap*3,head+5*(h+gap)),(9,15,31))
f=ImageFont.truetype('DejaVuSans-Bold.ttf',26)
d=ImageDraw.Draw(img)
for j,(folder,label) in enumerate([('night','ORIGINAL'),('night-v2','RECREATION')]):
 x=gap+j*(w+gap)
 d.rounded_rectangle((x,24,x+6,47),2,fill='#ffbb5b')
 d.text((x+20,19),label,font=f,fill='#fff3d4')
 for i in range(5):
  im=Image.open(root/folder/f'{i+1}.png')
  assert im.size==(1920,1080)
  img.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,head+i*(h+gap)))
img.save(root/'night-v2'/'Comparison.jpg',quality=95,subsampling=0)
img.resize((821,1196),Image.Resampling.LANCZOS).save('compare.jpg',quality=92)
