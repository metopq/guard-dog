import os
from PIL import Image, ImageDraw
W,H=1024,768
im=Image.new("RGB",(W,H),(255,238,205)); d=ImageDraw.Draw(im)
# kitchen: wall, counter, cabinets
d.rectangle([0,470,W,H],fill=(190,130,80)); d.rectangle([0,440,W,480],fill=(120,75,45))
for x in range(40,1000,180): d.rectangle([x,40,x+150,220],fill=(170,205,220),outline=(90,120,135),width=6)
# snack jars on counter
for x,c in [(120,(240,90,90)),(230,(250,190,60)),(760,(120,200,120)),(870,(200,140,240))]:
    d.rounded_rectangle([x,320,x+90,445],18,fill=c,outline=(90,60,40),width=5)
    d.rectangle([x+8,300,x+82,325],fill=(90,60,40))
# big friendly dog center-left, sitting, paw raised helping
d.ellipse([250,430,560,730],fill=(235,190,120),outline=(120,80,40),width=6)  # body
d.ellipse([300,210,540,450],fill=(245,205,145),outline=(120,80,40),width=6)  # head
d.ellipse([285,215,360,400],fill=(160,100,55))  # ear L
d.ellipse([485,215,560,400],fill=(160,100,55))  # ear R
d.ellipse([370,330,475,420],fill=(255,240,215))  # muzzle
d.ellipse([405,345,445,380],fill=(40,30,30))  # nose
d.arc([395,365,460,420],10,170,fill=(40,30,30),width=6)  # grin
for cx in (365,480):
    d.ellipse([cx-22,275,cx+22,320],fill=(40,30,30)); d.ellipse([cx-7,282,cx+8,298],fill=(255,255,255))
d.line([520,520,690,400],fill=(235,190,120),width=55)  # raised helping paw arm
d.ellipse([660,365,725,430],fill=(245,205,145),outline=(120,80,40),width=5)
for tx in (675,695,712): d.line([tx,380,tx,405],fill=(120,80,40),width=4)
d.polygon([(255,640),(150,590),(165,680)],fill=(235,190,120),outline=(120,80,40))  # wagging tail
# tiny raccoon on counter right, holding cookie, thumbs up
d.ellipse([700,300,850,455],fill=(150,150,160),outline=(70,70,80),width=5)
d.ellipse([715,185,845,320],fill=(175,175,185),outline=(70,70,80),width=5)
d.polygon([(730,205),(745,150),(775,195)],fill=(120,120,130)); d.polygon([(800,195),(830,150),(840,210)],fill=(120,120,130))
d.ellipse([725,235,835,285],fill=(60,60,70))  # mask
for cx in (760,805):
    d.ellipse([cx-13,248,cx+13,275],fill=(255,255,255)); d.ellipse([cx-6,255,cx+6,270],fill=(20,20,20))
d.ellipse([768,288,795,310],fill=(30,30,30)); d.arc([755,290,810,330],10,170,fill=(30,30,30),width=5)
d.ellipse([640,330,725,415],fill=(215,160,90),outline=(140,95,45),width=5)  # big cookie
for cx,cy in [(665,355),(695,375),(660,390),(700,345)]: d.ellipse([cx,cy,cx+14,cy+14],fill=(110,70,35))
d.line([835,380,905,300],fill=(150,150,160),width=34)  # arm up
d.ellipse([885,265,935,320],fill=(175,175,185),outline=(70,70,80),width=4)
# crumbs + hearts (wordless joy)
for cx,cy in [(600,470),(650,490),(560,500)]: d.ellipse([cx,cy,cx+16,cy+12],fill=(215,160,90))
for cx,cy in [(600,180),(660,130),(180,300)]:
    d.polygon([(cx,cy+28),(cx-26,cy),(cx+26,cy)],fill=(240,90,110)); d.ellipse([cx-26,cy-18,cx,cy+10],fill=(240,90,110)); d.ellipse([cx,cy-18,cx+26,cy+10],fill=(240,90,110))
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
im.save(os.path.join(out,"entry.png")); print("entry.png written")
