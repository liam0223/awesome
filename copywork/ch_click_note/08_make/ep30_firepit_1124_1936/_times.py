import sys, json, os
sys.path.insert(0, r'C:/awesome/copywork/_tools'); sys.argv=['x']
import render_cn as R
ep = os.path.abspath('.'); P = json.load(open('_pan_ep30.json', encoding='utf-8'))
P2 = dict(P); P2["tempo_fixed"] = None; P2["tempo_cap"] = True
log = {"not_done": [], "notes": []}
class L(dict):
    def __missing__(self, k): self[k] = []; return self[k]
nar, line_t, tempo, ndur = R.narration(ep, P2, L(log))
D = json.load(open('대본.json', encoding='utf-8'))
st = [s for s, _ in line_t]; st[0] = 0; tot = ndur + P["timing"]["tail"]
print('total', round(tot, 2), 'tempo', tempo)
for i, l in enumerate(D['lines']):
    t1 = st[i+1] if i+1 < len(st) else tot
    print(l['id'], round(t1 - st[i], 2))
