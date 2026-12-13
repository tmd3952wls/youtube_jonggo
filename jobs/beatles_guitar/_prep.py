import sys, json
sys.path.insert(0, '.')
from pathlib import Path
from shorts import source, render, scenes
job = Path('jobs/beatles_guitar')
url = 'https://www.youtube.com/watch?v=bWBVKEsXrdE'
if not (job/'source.mp4').exists():
    source.fetch(url, job)
    print('fetched', flush=True)
if not (job/'transcript.json').exists():
    source.transcribe(job/'source.mp4', job)
    print('transcribed', flush=True)
cfg = json.loads(Path('config.json').read_text(encoding='utf-8'))
render.ensure_vocals(job, cfg)
print('vocals', flush=True)
scenes.detect_cuts(job/'source.mp4')
print('cuts done', flush=True)
