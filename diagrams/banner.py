import sys
from PIL import Image, ImageDraw, ImageFont
W,H=1600,640; im=Image.new("RGB",(W,H),(252,253,250)); d=ImageDraw.Draw(im)
F=lambda s,b=True: ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s)
d.text((W/2,90),"AI Content Automation",font=F(76),fill=(28,30,34),anchor="mm")
d.text((W/2,170),"One topic in, a narrated video out",font=F(36,False),fill=(90,94,100),anchor="mm")
steps=[("Topic","pick a story",(29,86,196)),("Source","Wikipedia text",(46,135,70)),("Write","AI script",(122,48,160)),("Check","fact review",(196,44,44)),("Create","images + voice",(214,122,10)),("Publish","YouTube",(20,120,130))]
bw,gap=215,48; x=(W-(6*bw+5*gap))/2
for i,(t,s,c) in enumerate(steps):
    d.rounded_rectangle([x,300,x+bw,460],24,outline=c,width=7)
    d.text((x+bw/2,355),t,font=F(42),fill=c,anchor="mm"); d.text((x+bw/2,415),s,font=F(25,False),fill=(60,64,70),anchor="mm")
    if i<5: d.line([x+bw+6,380,x+bw+gap-10,380],fill=(90,94,100),width=6); d.polygon([(x+bw+gap-6,380),(x+bw+gap-22,370),(x+bw+gap-22,390)],fill=(90,94,100))
    x+=bw+gap
# rewrite loop: Check back to Write
a=(W-(6*bw+5*gap))/2+2*(bw+gap)+bw/2; b=a+bw+gap
d.line([b,466,b,525,a,525,a,478],fill=(196,44,44),width=6); d.polygon([(a,466),(a-11,486),(a+11,486)],fill=(196,44,44))
d.text(((a+b)/2,565),"unsupported claim? rewrite",font=F(28,False),fill=(196,44,44),anchor="mm")
im.save(sys.argv[1] if len(sys.argv) > 1 else "docs/banner.png")
