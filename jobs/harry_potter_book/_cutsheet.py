"""컷별 대표 화면 시트: cuts.json 기준 각 컷 중간 프레임을 시간 라벨과 함께 격자로."""
import json, sys
from pathlib import Path
import cv2
import numpy as np

job = Path(sys.argv[1])
cap = cv2.VideoCapture(str(job / "source.mp4"))
dur = cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS)
cuts = [0.0] + json.loads((job / "cuts.json").read_text()) + [dur]
shots = [(a, b) for a, b in zip(cuts, cuts[1:]) if b - a > 0.3]
W, H, COLS, PER = 320, 180, 6, 48
for p in range(0, len(shots), PER):
    tiles = []
    for a, b in shots[p:p + PER]:
        cap.set(cv2.CAP_PROP_POS_MSEC, (a + b) / 2 * 1000)
        ok, fr = cap.read()
        fr = cv2.resize(fr, (W, H)) if ok else np.zeros((H, W, 3), np.uint8)
        cv2.rectangle(fr, (0, 0), (W, 22), (0, 0, 0), -1)
        cv2.putText(fr, f"{a:.1f}-{b:.1f}", (4, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 1)
        tiles.append(fr)
    while len(tiles) % COLS:
        tiles.append(np.zeros((H, W, 3), np.uint8))
    rows = [np.hstack(tiles[i:i + COLS]) for i in range(0, len(tiles), COLS)]
    cv2.imwrite(str(job / f"cuts_sheet_{p // PER}.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
print(len(shots), "shots")
