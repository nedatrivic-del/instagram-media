"""Original calm piano bed for text reels (own composition, no licence needed).
python3 piano_bett.py IN.mp4 OUT.mp4   (needs: apt fluidsynth fluid-soundfont-gm, pip mido)
Metricool audioConfiguration is NOT available for this account (needs a Facebook-page connection, error 400 on 20.12.2026)."""
import sys, subprocess, random, tempfile, os, mido
src,out=sys.argv[1:3]; r=random.Random(7)
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))
beat=(dur-2.4)/16; ev=[]                                   # 4 bars of 4 beats + ringing last chord
def n(ch,p,v,t,d): ev.append((t,1,ch,p,v)); ev.append((t+d,0,ch,p,0))
bars=[(43,[50,55,59,62]),(40,[47,52,55,59]),(36,[48,52,55,59]),(38,[45,50,54,57])]     # G  Em7  Cmaj7  D
mel=[[(0,74,2),(2,71,1.5),(3.5,69,.5)],[(0,67,2.5),(3,71,1)],[(0,76,2),(2,74,1),(3,71,1)],[(0,69,2.5),(3,66,1)]]
for b,(bass,ch) in enumerate(bars):
    t0=b*4*beat; n(0,bass,50,t0,4*beat)
    for i,k in enumerate([0,1,2,3,2,1,2,1]): n(0,ch[k],36+r.randint(-4,4)+(4 if i==0 else 0),t0+i*beat/2+r.uniform(0,.012),beat*.9)
    for s,p,d in mel[b]: n(0,p,58+r.randint(-4,4),t0+s*beat+r.uniform(0,.015),d*beat)
    for p in ch[:3]: n(1,p+12,34,t0,4*beat)
t0=16*beat
for i,p in enumerate([43,50,55,59,62,67]): n(0,p,44,t0+i*.05,2.3)
for p in (55,59,62): n(1,p+12,28,t0,1.8)
m=mido.MidiFile(ticks_per_beat=480); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=500000))
for c,p in ((0,0),(1,48)): tr.append(mido.Message('program_change',channel=c,program=p))
for c,v,rv in ((0,110,70),(1,42,90)):
    tr.append(mido.Message('control_change',channel=c,control=7,value=v)); tr.append(mido.Message('control_change',channel=c,control=91,value=rv))
for b in range(5): ev.append((max(0,b*4*beat-.03),0,0,-1,0)); ev.append((b*4*beat+.05,0,0,-2,0))
last=0
for t,on,c,p,v in sorted(ev):
    d=round((t-last)*960); last+=d/960
    if p<0: tr.append(mido.Message('control_change',channel=0,control=64,value=0 if p==-1 else 100,time=d))
    else: tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=p,velocity=v,time=d))
T=tempfile.mkdtemp(); m.save(T+'/a.mid')
subprocess.run(['fluidsynth','-ni','-q','-g','0.8','-r','44100','-F',T+'/a.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',T+'/a.mid'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-i',T+'/a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-af',
 f'lowpass=f=7500,loudnorm=I=-18:TP=-2:LRA=9,aresample=44100,apad,afade=t=out:st={dur-1.3}:d=1.3','-t',str(dur),'-movflags','+faststart',out],check=True)
