import sys
from PIL import Image, ImageDraw, ImageFont
W,H=1600,960; im=Image.new("RGB",(W,H),(252,253,250)); d=ImageDraw.Draw(im)
F=lambda s,b=True: ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s)
INK=(28,30,34); GREY=(90,94,100); BLUE=(29,86,196); GREEN=(46,135,70); PUR=(122,48,160); RED=(196,44,44); ORG=(214,122,10); TEAL=(20,120,130)
def text(x,y,t,s,c,b=True): d.text((x,y),t,font=F(s,b),fill=c,anchor="mm")
def box(x,y,w,h,title,lines,c,dash=False):
    d.rounded_rectangle([x,y,x+w,y+h],24,outline=c,width=6)
    text(x+w/2,y+40,title,34,c)
    for i,l in enumerate(lines): text(x+w/2,y+86+i*34,l,24,(60,64,70),False)
def arrow(p,q,c=GREY):
    d.line([p,q],fill=c,width=6)
    x,y=q; dx,dy=q[0]-p[0],q[1]-p[1]; n=(dx*dx+dy*dy)**.5; ux,uy=dx/n,dy/n
    d.polygon([(x,y),(x-18*ux-11*uy,y-18*uy+11*ux),(x-18*ux+11*uy,y-18*uy-11*ux)],fill=c)
text(W/2,62,"AI Engineering and Agentic Features",56,INK)
box(60,160,400,190,"1. Retrieve (RAG)",["search Wikipedia","put real text in the prompt"],GREEN)
box(600,160,400,190,"2. Generate",["writer prompt","returns structured JSON"],PUR)
box(1140,160,400,190,"3. Evaluate",["second prompt judges","claims against the source"],RED)
arrow((466,255),(592,255)); arrow((1006,255),(1132,255))
# self-refine loop
d.line([1340,356,1340,420,800,420],fill=RED,width=6); arrow((800,420),(800,356),RED)
text(1070,452,"self-refinement: feedback, then rewrite (max 4)",26,RED,False)
box(600,500,400,150,"Guardrails",["no source or no approval","means no script"],INK)
box(60,500,400,150,"Model-agnostic",["any command-line LLM","plugs in"],BLUE)
box(1140,500,400,150,"Fallback",["model fails or is renamed:","try the next one"],TEAL)
# full system
d.rounded_rectangle([40,700,1560,930],28,outline=(200,203,208),width=4)
text(W/2,730,"Full system only (not in this repo)",26,GREY,False)
box(80,765,400,140,"AI agent",["decides which tool to call"],ORG)
box(600,765,400,140,"MCP server",["tools for image and video"],ORG)
box(1120,765,400,140,"Generative media",["Flow images, Veo, voice"],ORG)
arrow((486,835),(592,835),ORG); arrow((1006,835),(1112,835),ORG)
im.save(sys.argv[1] if len(sys.argv) > 1 else "docs/ai_features.png")
