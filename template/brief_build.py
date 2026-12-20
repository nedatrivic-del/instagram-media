"""Handwritten-letter posts (4x4 test) from JSON. Uses the approved look in brief_style.py unchanged.
  python3 brief_build.py spec.json carousel OUTDIR   # slide_1.jpg ... (1080x1350)
  python3 brief_build.py spec.json preview  OUTDIR   # reel stills (1080x1920)
  python3 brief_build.py spec.json reel     OUT.mp4  # text-only reel, 1080x1920, 12-17 s
spec: {"pages":[{"title":..|null,"body":"*marker* ~strike~ \\n","sign":bool,"duration":s}, ...]}"""
import json, sys, subprocess, os
import numpy as np
from PIL import Image, ImageDraw
spec=json.load(open(sys.argv[1],encoding='utf-8')); mode=sys.argv[2]; out=sys.argv[3]
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import brief_style as b
P=spec['pages']; N=len(P); seed0=spec.get('seed',1)
def carousel(d):
    for i,p in enumerate(P):
        b.page(i+1,N,p.get('title'),p['body'],seed0+i,f'{d}/slide_{i+1}.jpg',sign=p.get('sign',False),arrow=i<N-1)
def still(i,blank=False):
    """9:16 page: same paper, pen, marker and logo footer; footer sits above Instagram's own buttons."""
    p=P[i]; b.H=1920; S=b.S
    img=b.paper(seed0); d=ImageDraw.Draw(img)      # same sheet for all scenes -> only the writing changes
    if not blank:
        z=p.get('size',84); sd=seed0+i; T=b.T(p['body']); title=p.get('title')
        dry=ImageDraw.Draw(Image.new('RGBA',(b.W*S,b.H*S)))
        hh=(190 if title else 0)+b.write(dry,95,0,T,z,sd+1,maxw=890)[0]+(170 if p.get('sign') else 0)
        y=max(230,(1400-hh)/2+60)
        if title:
            f=b.cav(p.get('title_size',100),700); tw=d.textlength(title,font=f)/S
            img=b.highlight(img,90,y+18,90+tw,y+106,sd); d=ImageDraw.Draw(img); d.text((95*S,y*S),title,font=f,fill=b.INK); y+=190
        _,sp=b.write(dry,95,y,T,z,sd+1,maxw=890)
        k=z/70
        for j,(x0,x1,yy) in enumerate(b.merge_spans(sp)): img=b.highlight(img,x0-2,yy-52*k,x1+2,yy-6*k,sd+30+j,b.MARK,175)
        d=ImageDraw.Draw(img); y,_=b.write(d,95,y,T,z,sd+1,maxw=890)
        for j,(x0,x1,yy) in enumerate(b.merge_strikes(b.strikes)): b.wobble(d,[(x0-2,yy+9),(x1+4,yy-7)],b.RED,3.6,sd+70+j)
        if p.get('sign'):
            f=b.cav(80,600); t='Ihre Zahnärztin Altstadt'; d.text((95*S,(y+45)*S),t,font=f,fill=b.INK)
            b.underline(d,95,95+d.textlength(t,font=f)/S,y+138,sd+50,b.SAGE_D,3)
    d.text((219*S,1517*S),'@dentistry.oldtown',font=b.cav(46,500),fill=b.SAGE_D)
    img=b.stamp_logo(img,yc=1480)
    return img.resize((b.W,b.H),Image.LANCZOS).convert('RGB')
def reel(path):
    FPS=30; bl=np.asarray(still(0,True),np.float32); pg=[np.asarray(still(i),np.float32) for i in range(N)]
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',
      '-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-c:v','libx264','-pix_fmt','yuv420p','-preset','medium','-crf','19','-c:a','aac','-shortest','-movflags','+faststart',path],stdin=subprocess.PIPE)
    yy=np.arange(1920,dtype=np.float32)[:,None,None]; tot=0
    for i,p in enumerate(P):
        dur=p['duration']; n=round(dur*FPS); tot+=dur; diff=pg[i]-bl
        rows=np.where(np.abs(diff[:1380]).max((1,2))>25)[0]; a,z=rows.min(),rows.max(); W=min(1.6,dur*.4)
        for f in range(n):
            t=f/FPS
            if i==0: m=1.0                               # hook complete in the very first frame
            else: m=np.clip(((a-120)+(z-a+240)*min(t/W,1)-yy)/120+0.5,0,1)   # writing appears line by line
            if i<N-1 and t>dur-.25: m=m*max(0,(dur-t)/.25)
            ff.stdin.write((bl+diff*m).clip(0,255).astype('uint8').tobytes())
    ff.stdin.close(); ff.wait(); print('reel',path,round(tot,1),'s')
if mode=='carousel': carousel(out)
elif mode=='preview':
    for i in range(N): still(i).save(f'{out}/preview_{i+1}.jpg',quality=90)
else: reel(out)
