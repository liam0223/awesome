# 이 편 전용 — A: 왼쪽 위 'WOW' 스티커 흐림(A_c, 0~25초) · B: 'Review Monkey' 흐린 워터마크 지움(B_c)
import subprocess, glob
def run(src, vf, out, t=None):
    cmd = ['ffmpeg', '-v', 'error', '-y'] + (['-t', str(t)] if t else []) + ['-i', src, '-filter_complex', vf, '-map', '[v]', '-an',
           '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-c:a', 'aac', out]
    subprocess.run(cmd, check=True)
a = glob.glob('src/A_nt*.mp4')[0]
# WOW 스티커(내내) + 21.85~23.8초 측정기 앞면 상표 글자(ZHENBING·Z-100) 흐림
B = [(10, 110, 190, 150, None), (630, 1005, 210, 135, (21.85, 23.8)), (700, 785, 140, 125, (21.85, 23.8))]
parts = ["[0:v]split=4[m][k0][k1][k2]"]; last = "m"
for i, (x, y, w, h, en) in enumerate(B):
    parts.append(f"[k{i}]crop={w}:{h}:{x}:{y},boxblur=12:2[b{i}]")
    e = f":enable='between(t,{en[0]},{en[1]})'" if en else ""
    parts.append(f"[{last}][b{i}]overlay={x}:{y}{e}[o{i}]"); last = f"o{i}"
run(a, ";".join(parts).replace(f"[{last}]", "[v]", 1) if False else ";".join(parts) + f";[{last}]null[v]", 'src/A_c.mp4')
b = glob.glob('src/B_0U*.mp4')[0]
if 0: run(b, "[0:v]delogo=x=70:y=1000:w=400:h=95[v]", 'src/B_c.mp4')
print('ok')
