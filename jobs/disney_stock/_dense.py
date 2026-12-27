import cv2,numpy as np
c=cv2.VideoCapture('jobs/disney_stock/source.mp4')
def sheet(rs,out):
    T=[]
    for a,b in rs:
        for t in np.arange(a,b,.4):
            c.set(0,t*1000);ok,f=c.read();f=cv2.resize(f,(270,152));cv2.putText(f,f"{t:.1f}",(4,16),0,.55,(0,0,255),2);T.append(f)
    while len(T)%7:T.append(np.zeros((152,270,3),np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(T[i:i+7]) for i in range(0,len(T),7)]),[1,80])
J='jobs/disney_stock/'
sheet([(0,5.5),(7.6,13.6),(20.3,24),(31.9,35.9),(57.7,62),(90.8,92.6),(95,99.9),(106,111.2)],J+'_d1.jpg')
sheet([(113.2,115.8),(129,133.7),(142.9,144.6),(149.3,153.7),(165.4,167),(188.7,191.6),(200,208.4),(211,213.6),(223.6,240)],J+'_d2.jpg')
