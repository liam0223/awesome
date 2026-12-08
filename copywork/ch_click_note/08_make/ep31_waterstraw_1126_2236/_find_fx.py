# 이 편 전용 — 자막 효과 오류가 어느 줄인지 찾기(공용 도구는 안 고침)
import sys
sys.path.insert(0, r'C:/awesome/copywork/_tools')
import enter_fx
_d = enter_fx.draw
def draw(*a, **k):
    try: return _d(*a, **k)
    except ValueError:
        print('오류:', [str(x)[:120] for x in a[2:]], k); raise
enter_fx.draw = draw
import render_cn
sys.argv = ['render_cn.py', '_pan_ep31.json', '.']
render_cn.main()
