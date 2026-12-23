import sys, json
sys.path.insert(0, '.')
from pathlib import Path
from shorts import source, render, scenes
job = Path('jobs/thirty_bill')
step = sys.argv[1]
if step == 'fetch' and not (job/'source.mp4').exists():
    source.fetch('https://www.youtube.com/watch?v=JXtM7W8tWsc', job)
elif step == 'tr':
    source.transcribe(job/'source.mp4', job)
elif step == 'voc':
    render.ensure_vocals(job, json.loads(Path('config.json').read_text(encoding='utf-8')))
elif step == 'cuts':
    scenes.detect_cuts(job/'source.mp4')
print(step, 'done', flush=True)
