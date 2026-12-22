import json, sys, cv2, numpy as np
from pathlib import Path
job=Path(sys.argv[1]); ids=range(int(sys.argv[2]),int(sys.argv[3])+1)
tr={x['id']:x for x in json.load(open(job/'transcript.json',encoding='utf-8'))}
cap=cv2.VideoCapture(str(job/'source.mp4')); tiles=[]
for i in ids:
    x=tr[i]
    for f in (0.2,0.8):
        t=x['start']+(x['end']-x['start'])*f; cap.set(0,t*1000); ok,fr=cap.read()
        fr=cv2.resize(fr,(320,180)); cv2.rectangle(fr,(0,0),(320,22),(0,0,0),-1)
        cv2.putText(fr,f"{i} {t:.1f}",(4,17),0,0.55,(0,255,255),1); tiles.append(fr)
while len(tiles)%8: tiles.append(np.zeros((180,320,3),np.uint8))
cv2.imwrite(str(job/'_lines.jpg'),np.vstack([np.hstack(tiles[i:i+8]) for i in range(0,len(tiles),8)]),[1,80])
