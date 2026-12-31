import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
J='jobs/trap_gun/'
def sheet(a):
    (rs,out)=a;c=cv2.VideoCapture(J+'source.mp4');T=[]
    for a,b in rs:
        for t in np.arange(a,b,.4):
            c.set(0,t*1000);ok,f=c.read();f=cv2.resize(f,(270,152));cv2.putText(f,f"{t:.1f}",(4,16),0,.55,(0,0,255),2);T.append(f)
    while len(T)%7:T.append(np.zeros((152,270,3),np.uint8))
    cv2.imwrite(J+out,np.vstack([np.hstack(T[i:i+7]) for i in range(0,len(T),7)]),[1,80])
list(P(4).map(sheet,[([(5.4,20)],'_d1.jpg'),([(53,62),(79,84),(108,119)],'_d2.jpg'),([(121.3,127),(156,163.6),(174,181),(188.5,196.4)],'_d3.jpg'),([(199.6,204),(211.8,219),(246,256)],'_d4.jpg'),([(261,264),(271,275),(284,304)],'_d5.jpg')]))
