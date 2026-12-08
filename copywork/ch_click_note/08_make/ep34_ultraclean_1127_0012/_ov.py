# 이 편 전용 — 후보 영상마다 한 줄(8칸) 훑어보기 시트
import sys, subprocess, io, glob, os
from PIL import Image, ImageDraw
fs=sys.argv[2:]; out=sys.argv[1]; W,H=135,240; n=8
sheet=Image.new('RGB',(W*n+110,(H+4)*len(fs)),'black'); d=ImageDraw.Draw(sheet)
for r,f in enumerate(fs):
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    d.text((2,r*(H+4)+5),os.path.basename(f)[:11],fill='yellow'); d.text((2,r*(H+4)+20),f'{dur:.0f}s',fill='yellow')
    for i in range(n):
        t=dur*(i+0.5)/n
        p=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v','1','-vf',f'scale={W}:{H}','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
        try: sheet.paste(Image.open(io.BytesIO(p)),(110+i*W,r*(H+4)))
        except Exception: pass
        d.text((112+i*W,r*(H+4)+2),f'{t:.0f}',fill='cyan')
sheet.save(out,quality=75)
