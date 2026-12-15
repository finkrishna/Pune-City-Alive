"""Compose the v2.7 score from the supplied tutari and looping Pune dhol-tasha.
Apple loops provide restrained supporting layers. User-provided recordings lead.
"""
from pathlib import Path
import numpy as np, subprocess as sp, wave, json
R=48000; N=R*60
project=Path(__file__).resolve().parents[1]
audio_dir=project/'assets'/'audio'
root=Path('/Library/Audio/Apple Loops/Apple/Apple Loops for GarageBand')
names={'pakhawaj':'Indian Pakawaj Drum 04.caf','dholak':'Indian Dholak Drum 03.caf','khol':'Indian Khol Drum 02.caf','sarod':'Indian Rajah Sarod 02.caf','strings':'Orchestra Strings 27.caf','bell':'Indian Chant Subahar 01.caf'}
def load(name):
 p=root/names[name]
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-ar',str(R),'-ac','1','-f','f32le','-']),dtype='<f4').astype(np.float64)
samples={k:load(k) for k in names}
dhola=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(audio_dir/'puna_dhol.mp3'),'-ar',str(R),'-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2).astype(np.float64)
dhola/=max(1e-9,np.max(np.abs(dhola)))
music=np.zeros((N,2)); fx=np.zeros((N,2))
tutari=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(audio_dir/'tutari.mp3'),'-ar',str(R),'-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2).astype(np.float64)
tutari/=max(1e-9,np.max(np.abs(tutari)))

def place(bus,t,y,gain,pan=.5,rate=1.,duration=None,reverse=False):
 start=round(t*R)
 if start<0 or start>=N:return
 if reverse:y=y[::-1]
 n=min(N-start,len(y) if duration is None else round(duration*R),int(len(y)/rate))
 if n<=1:return
 ix=np.arange(n)
 a=np.interp(ix*rate,np.arange(len(y)),y)
 ramp=min(round(.018*R),n//3)
 a[:ramp]*=np.linspace(0,1,ramp);a[-ramp:]*=np.linspace(1,0,ramp)
 bus[start:start+n]+=a[:,None]*gain*np.array([np.sqrt(1-pan),np.sqrt(pan)])
# Sparse close approach, with a held opening space.
music[:len(tutari)] += tutari*.43*np.linspace(.92,.72,len(tutari))[:,None]
place(music,5.65,samples['sarod'],.08,.44,1.0,1.8)
place(music,3.7,samples['bell'],.3,.53,1,4.2)
# Keep the supplied 15.3-second stereo performance running continuously
# from the tutari's end to the film close. Use a short equal-power crossfade
# at every join so the repeated recording has no clicks or dead air.
fade=round(.18*R); loop=dhola.copy()
while len(loop)<round(51*R):
    tail=loop[-fade:].copy(); head=dhola[:fade].copy()
    theta=np.linspace(0,np.pi/2,fade,endpoint=False)
    loop=np.concatenate((loop[:-fade],tail*np.cos(theta)[:,None]+head*np.sin(theta)[:,None],dhola[fade:]),axis=0)
start=round(10*R); n=min(N-start,len(loop)); dhol=loop[:n].copy()
progress=np.arange(n)/R+10
level=np.interp(progress,[10,16,23,30,38,47,53,60],[.20,.32,.43,.31,.40,.48,.37,.20])
attack=min(round(.55*R),n); level[:attack]*=np.linspace(0,1,attack)
tail=min(round(1.4*R),n); level[-tail:]*=np.linspace(1,0,tail)
music[start:start+n] += dhol*level[:,None]
# Gradual percussion enters for Wada, then full dholak/pakhawaj ensemble for Ganeshotsav.
for t,gain in [(7.1,.34),(10,.48),(13.2,.55),(17,.66),(20.5,.74),(24,.78),(27,.68)]:
 place(music,t,samples['pakhawaj'],gain,.46,.84,1.55)
bar=60/92
# Wada mechanical pulse
for i,t in enumerate(np.arange(9,19,bar)):
 place(music,t,samples['dholak'],.25,.38+(i%3)*.12,.72,.30)
# Procession grows through Mandai, recedes at Parvati, leaves seal quiet.
for lo,hi,step,level in [(19,30,bar/2,.43),(30,38,bar,.22),(38,47,bar/2,.5),(47,53,bar/2,.39)]:
 for i,t in enumerate(np.arange(lo,hi,step)):
  for j,key in enumerate(('pakhawaj','dholak','khol')):
   if key=='khol' and (t<23 or t>50):continue
   src=samples[key]; offset=(i*round(.17*R)+j*997)%max(1,len(src)-round(.55*R))
   clip=src[offset:offset+round(.55*R)]
   place(music,t+j*.043,clip,level*(.58 if j==0 else .35 if j==1 else .2),[.34,.66,.49][j],.91+j*.07,.35)
# Warm orchestral bed, kept well below the hand drums.
for t,g in [(12,.08),(19,.10),(27,.10),(38,.12),(45,.14),(51,.09),(54,.11)]:
 place(music,t,samples['strings'],g,.52,.92,min(8,59-t))
# Bell and subdued beat accents at symbolic reveals.
for t in [6.5,7.4,13.4,19.1,29.6,38.1,53.1,56.8,58.4]:
 place(fx,t,samples['bell'],.21 if t<8 else .13,.5,1.08,1.5)
# Keep the seal legible, let the final bell tail decay.
music[-round(2.2*R):]*=np.linspace(1,0,round(2.2*R))[:,None]
fx[-round(2.7*R):]*=np.linspace(1,0,round(2.7*R))[:,None]
x=music+fx
# headroom before AAC, no hard clipping.
x=np.tanh(x*1.52)*.88*1.28
out=project/'output'/'v2.7_score.wav';out.parent.mkdir(parents=True,exist_ok=True)
with wave.open(str(out),'wb') as f:
 f.setparams((2,2,R,0,'NONE','NONE'));f.writeframes((x*32767).astype('<i2').tobytes())
print(json.dumps({'file':str(out),'seconds':60,'tutari':'full user-provided tutari.mp3 used','dhol_tasha':'puna_dhol.mp3, full 15.31-second source looped with 0.18-second crossfades from 10 seconds through the film close','sample_rate':R,'loops':names},indent=2))
