import cv2,numpy as np
c=cv2.VideoCapture('jobs/booth_poster/source.mp4')
def sheet(rs,out):
    T=[]
    for a,b in rs:
        for t in np.arange(a,b,.5):
            c.set(0,t*1000);ok,f=c.read();f=cv2.resize(f,(270,152));cv2.putText(f,f"{t:.1f}",(4,16),0,.55,(0,255,255),2);T.append(f)
    while len(T)%7:T.append(np.zeros((152,270,3),np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(T[i:i+7]) for i in range(0,len(T),7)]),[1,80])
J='jobs/booth_poster/'
sheet([(1.5,3.6),(7,10),(16,20),(26.5,29.5),(51.3,54.5),(56.7,62),(163.4,167),(178.2,185),(189.2,198.4),(215.3,218),(220.3,222.3),(224.2,230),(230,232)],J+'_d1.jpg')
sheet([(240.4,243.5),(323.5,327),(340.9,344.4),(346.2,351),(364,366),(368.9,374),(376,380),(381.5,384),(397.8,412),(418,425.4),(426.5,438),(448.5,458),(471.8,480),(484,487)],J+'_d2.jpg')
