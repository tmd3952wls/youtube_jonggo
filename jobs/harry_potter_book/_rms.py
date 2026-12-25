import sys,numpy as np,soundfile as sf
x,sr=sf.read('jobs/harry_potter_book/source_vocals.wav',always_2d=True);x=x.mean(1)
for a in sys.argv[1:]:
    s,e=map(float,a.split('-'));v=[]
    for t in np.arange(s,e,.1):
        y=x[int(t*sr):int((t+.1)*sr)];v.append(int(20*np.log10(np.sqrt((y**2).mean())+1e-6)))
    print(a,' '.join(f"{s+i*.1:.1f}:{d}" for i,d in enumerate(v)))
