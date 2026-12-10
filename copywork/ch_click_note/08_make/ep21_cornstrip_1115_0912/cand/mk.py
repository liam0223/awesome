import cv2,sys,numpy as np,os
f=sys.argv[1]; step=float(sys.argv[2]); out=sys.argv[3]
cap=cv2.VideoCapture(f); fps=cap.get(5); n=int(cap.get(7)); d=n/fps
ims=[];t=0
while t<d-0.05:
    cap.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,im=cap.read()
    if not ok: break
    im=cv2.resize(im,(162,288)); cv2.putText(im,f"{t:.1f}",(4,22),0,0.7,(0,255,255),2); ims.append(im); t+=step
while len(ims)%10: ims.append(np.zeros((288,162,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+10]) for i in range(0,len(ims),10)]))
