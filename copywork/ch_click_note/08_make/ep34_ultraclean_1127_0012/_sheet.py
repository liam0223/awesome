# 이 편 전용 — 영상 1초(또는 step)마다 프레임 시트
import sys, subprocess, json, os
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]; step = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
t0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0; t1 = float(sys.argv[5]) if len(sys.argv) > 5 else 1e9
d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
ts=[]; t=t0
while t < min(d,t1): ts.append(t); t+=step
W,H=180,320; cols=10
sheet=Image.new('RGB',(W*cols,(H+18)*((len(ts)+cols-1)//cols)),'black')
for i,t in enumerate(ts):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',src,'-frames:v','1','-vf',f'scale={W}:{H}','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    try:
        import io; im=Image.open(io.BytesIO(p))
    except Exception: continue
    x=(i%cols)*W; y=(i//cols)*(H+18); sheet.paste(im,(x,y+18)); ImageDraw.Draw(sheet).text((x+3,y+2),f'{t:.1f}',fill='yellow')
sheet.save(out, quality=80); print(out, len(ts), round(d,1))
