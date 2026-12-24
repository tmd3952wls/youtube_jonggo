import cv2,sys,numpy as np
c=cv2.VideoCapture('jobs/spacelander_bike/source.mp4')
def sheet(ts,out):
    T=[]
    for t in ts:
        c.set(0,t*1000);ok,f=c.read();f=cv2.resize(f,(270,152));cv2.putText(f,f"{t:.1f}",(4,16),0,.55,(0,255,255),2);T.append(f)
    while len(T)%7:T.append(np.zeros((152,270,3),np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(T[i:i+7]) for i in range(0,len(T),7)]),[1,80])
r=lambda a,b,s=.5:list(np.arange(a,b,s))
sheet(r(20.8,26,1)+r(43,50.6,.7)+r(56,58.6,.4)+r(81.2,87.4,1)+r(101,132,.6),'jobs/spacelander_bike/_d1.jpg')
sheet(r(150.4,166.6,.7)+r(181.5,190,.9)+r(226,245,1)+r(259,280,.9)+r(297,314.4,1),'jobs/spacelander_bike/_d2.jpg')
