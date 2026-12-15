"""Story twin: python3 story_twin.py COVER.jpg STORY.jpg  (1080x1920: blurred cover, post cover, 'Neuer Beitrag' / 'Jetzt im Feed ansehen')"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); F=H+'/fonts/'
c=Image.open(sys.argv[1]).convert('RGB')
bg=c.resize((1536,1920)).crop((228,0,1308,1920)).filter(ImageFilter.GaussianBlur(60)); bg=Image.blend(bg,Image.new('RGB',bg.size,(71,82,95)),.45)
k=c.resize((880,1100),Image.LANCZOS); bg.paste(k,(100,400)); d=ImageDraw.Draw(bg)
def o(z,w):
    f=ImageFont.truetype(F+'Oswald%5Bwght%5D.ttf',z); f.set_variation_by_axes([w]); return f
def mid(y,t,f,col=(255,255,255)): d.text(((1080-d.textlength(t,font=f))/2,y),t,font=f,fill=col)
mid(262,'NEUER BEITRAG',o(64,400)); mid(1535,'Jetzt im Feed ansehen',ImageFont.truetype(F+'FiraSans-LightItalic.ttf',50))
bg.save(sys.argv[2],quality=93)
