# -*- coding: utf-8 -*-
"""thumb_still.py <08_make/<편>> <src 파일 이름> <초>
제품이 잘 나온 한 장면을 캡처해 <편>/src/_thumb.mp4(2초 정지 영상, 원본과 같은 크기)로 만든다.
재료.json 'T' 맨 앞 컷에 {"src": "_thumb.mp4", "a": 0, "b": 2, "dur": 0.5, "cx": .., "cy": ..} 로 넣으면
영상 맨 앞(=썸네일)이 그 장면이 된다(회원 2026-11-11 '잘나온 이미지로 맨앞 썸네일')."""
import sys, os, subprocess

def main():
    ep, src, t = sys.argv[1], sys.argv[2], float(sys.argv[3])
    s = os.path.join(ep, "src", src); png = os.path.join(ep, "src", "_thumb.png"); out = os.path.join(ep, "src", "_thumb.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", s, "-frames:v", "1", png], check=True, stdin=subprocess.DEVNULL)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-t", "2", "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "12", out],
                   check=True, stdin=subprocess.DEVNULL)
    print(out)

if __name__ == "__main__":
    main()
