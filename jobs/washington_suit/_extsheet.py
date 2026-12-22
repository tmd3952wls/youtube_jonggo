import cv2,numpy as np,glob,os
d=os.path.dirname(os.path.abspath(__file__));rows=[]
for f in sorted(glob.glob(d+'/ext/*.mp4')):
    c=cv2.VideoCapture(f);D=c.get(7)/c.get(5);r=[]
    for k in range(6):
        t=D*(k+.3)/6;c.set(0,t*1000);ok,x=c.read();x=cv2.resize(x,(300,170)) if ok else np.zeros((170,300,3),np.uint8)
        cv2.putText(x,f"{os.path.basename(f)} {t:.1f}",(4,16),0,.5,(0,255,255),1);r.append(x)
    rows.append(np.hstack(r))
cv2.imwrite(d+'/_ext_sheet.jpg',np.vstack(rows))
