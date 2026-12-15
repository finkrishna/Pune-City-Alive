"""Attach a finished 60 s WAV and verify video packet identity."""
from pathlib import Path
import subprocess as sp,sys,wave,os
base=Path(__file__).resolve().parents[1]
video=base/'assets'/'video'/'v2.0_Pune_picture_master.mp4'
score=base/'output'/'v2.7_score.wav'
out=base/'output'/'v2.7_Pune.mp4'
tmp=base/'output'/'v2.7_partial.mp4'
def digest(p):
 return sp.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:v:0','-c:v','copy','-f','hash','-hash','sha256','-'])
if __name__=='__main__':
 out.parent.mkdir(parents=True,exist_ok=True)
 if out.exists():sys.exit('Preserve prior output first')
 with wave.open(str(score)) as w:
  if (w.getnframes(),w.getframerate(),w.getnchannels())!=(2880000,48000,2):sys.exit('Expected exactly 60 seconds, 48 kHz stereo')
 sp.run(['ffmpeg','-n','-v','error','-i',str(video),'-i',str(score),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',str(tmp)],check=True)
 if digest(tmp)!=digest(video):sys.exit('Picture stream changed')
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(tmp),'-f','null','-'],check=True)
 tmp.rename(out)
