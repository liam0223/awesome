# 이 편 전용 — E 원본 3.2~5.0초 정수 빨대 몸통의 상표 글자를 흐림으로 가린 E_c.mp4 (0~50초만)
import subprocess, glob
src = glob.glob('src/E_*.mp4')[0]
x, y, w, h = 500, 1100, 400, 340
vf = (f"[0:v]split[a][b];[b]crop={w}:{h}:{x}:{y},boxblur=24:3[k];"
      f"[a][k]overlay={x}:{y}:enable='between(t,3.2,5.0)'[v]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-t', '50', '-i', src, '-filter_complex', vf, '-map', '[v]', '-map', '0:a?',
                '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-c:a', 'aac', 'src/E_c.mp4'], check=True)
print('ok')
