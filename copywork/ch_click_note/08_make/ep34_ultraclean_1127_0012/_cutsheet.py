import json,subprocess,io,sys
from PIL import Image,ImageDraw
M=json.load(open('재료.json',encoding='utf-8'))['lines'];ims=[]
for k,segs in M.items():
    for s in segs:
        t=(s['a']+s['b'])/2
        b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','src/'+s['src'],'-frames:v','1','-vf','scale=216:384','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
        im=Image.open(io.BytesIO(b)).convert('RGB');w,h=im.size;z=s['zoom'];cw,ch=w/z,w*1334/1080/z
        x=(w-cw)*s['cx'];y=(h-ch)*s['cy'];ImageDraw.Draw(im).rectangle([x,y,x+cw-1,y+ch-1],outline=(255,0,0),width=2)
        ImageDraw.Draw(im).text((4,4),f"{k} {s['src'][0]}{s['a']}",fill=(255,255,0));ims.append(im)
n=10;g=Image.new('RGB',(216*n,384*((len(ims)+n-1)//n)))
for i,im in enumerate(ims):g.paste(im,(216*(i%n),384*(i//n)))
g.save('_cuts.jpg',quality=80);print(len(ims))
