import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
J='jobs/cardinal_ring/'
def sheet(a):
    (rs,out)=a;c=cv2.VideoCapture(J+'source.mp4');T=[]
    for a,b in rs:
        for t in np.arange(a,b,.4):
            c.set(0,t*1000);ok,f=c.read();f=cv2.resize(f,(270,152));cv2.putText(f,f"{t:.1f}",(4,16),0,.55,(0,0,255),2);T.append(f)
    while len(T)%7:T.append(np.zeros((152,270,3),np.uint8))
    cv2.imwrite(J+out,np.vstack([np.hstack(T[i:i+7]) for i in range(0,len(T),7)]),[1,80])
list(P(4).map(sheet,[([(0,10),(15,21),(25,32)],'_d1.jpg'),([(33,42),(45,47),(59,71),(73,77)],'_d2.jpg'),([(98,108),(126,138),(147,152)],'_d3.jpg'),([(152,193)],'_d4.jpg'),([(204,216),(220,228),(237,250)],'_d5.jpg'),([(250,300)],'_d6.jpg')]))
