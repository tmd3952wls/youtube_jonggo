import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
J='jobs/shipwreck_gold/'
def sheet(a):
    (rs,out)=a;c=cv2.VideoCapture(J+'source.mp4');T=[]
    for a,b in rs:
        for t in np.arange(a,b,.4):
            c.set(0,t*1000);ok,f=c.read();f=cv2.resize(f,(270,152));cv2.putText(f,f"{t:.1f}",(4,16),0,.55,(0,0,255),2);T.append(f)
    while len(T)%7:T.append(np.zeros((152,270,3),np.uint8))
    cv2.imwrite(J+out,np.vstack([np.hstack(T[i:i+7]) for i in range(0,len(T),7)]),[1,80])
list(P(4).map(sheet,[([(0,3),(8,10),(19.8,28),(44,48)],'_d1.jpg'),([(100,108),(124,128.8),(139,142.4),(149,155)],'_d2.jpg'),([(174,177),(184,192),(202,216),(233,244.4)],'_d3.jpg'),([(261,287)],'_d4.jpg'),([(302,340)],'_d5.jpg')]))
