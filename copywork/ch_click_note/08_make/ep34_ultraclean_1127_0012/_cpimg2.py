import sys, urllib.request
p = r"C:\Users\kgari\OneDrive\바탕 화면\숏클\영상 자동화 등록 트랙\도구\쿠팡API.py"
src = open(p, encoding="utf-8").read().split("cmd = sys.argv[1]")[0]
g = {"__file__": p, "__name__": "x"}; exec(src, g)
for i, it in enumerate(g["search"](sys.argv[1], 10), 1):
    u = it.get("productImage", "")
    try:
        open(f"cand/cp2/cp_{i}_{it['productId']}.jpg", "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())
    except Exception as e: print("fail", e)
    print(i, it["productId"], it.get("productPrice"), it["productName"][:50])
