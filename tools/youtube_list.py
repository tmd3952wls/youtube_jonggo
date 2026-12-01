"""1분냠냠 채널 스튜디오 '콘텐츠 > Shorts/동영상' 목록을 읽어 영상ID·제목·공개상태·날짜를 출력한다 (읽기만 함).

사용법:  python tools/youtube_list.py [--tab short|upload] [--json out.json]
"""
import argparse
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.stdout.reconfigure(encoding="utf-8")
from tools import youtube_upload as YU  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tab", default="short", choices=["short", "upload"])
    ap.add_argument("--channel", default="1분냠냠")
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    with sync_playwright() as p:
        br, ctx, _ = YU.launch_or_attach(p)
        page = ctx.new_page()
        page.goto(YU.STUDIO_HOME, wait_until="domcontentloaded")
        page.wait_for_timeout(5000)
        if "accounts.google.com" in page.url:
            print("LOGIN_NEEDED"); sys.exit(6)
        if a.channel not in page.inner_text("body"):
            print(f"CHANNEL_MISMATCH: '{a.channel}' 아님 → 중단"); sys.exit(8)
        m = re.search(r"studio\.youtube\.com/channel/([A-Za-z0-9_-]+)", page.url)
        ch = m.group(1) if m else ""
        page.goto(f"https://studio.youtube.com/channel/{ch}/videos/{a.tab}", wait_until="domcontentloaded")
        page.wait_for_timeout(7000)
        rows = page.evaluate("""() => [...document.querySelectorAll('ytcp-video-row')].map(r => {
            const a = r.querySelector('a#thumbnail-anchor, a[href*="/video/"]');
            const href = a ? a.getAttribute('href') : '';
            const t = r.querySelector('#video-title');
            const vis = r.querySelector('.tablecell-visibility, #visibility-text, ytcp-video-row-visibility');
            const date = r.querySelector('.tablecell-date');
            return {href, title: t ? t.innerText.trim() : '', visibility: vis ? vis.innerText.trim().replace(/\\s+/g,' ') : '',
                    date: date ? date.innerText.trim().replace(/\\s+/g,' ') : ''};
        })""")
        out = []
        for r in rows:
            mm = re.search(r"/video/([A-Za-z0-9_-]{11})", r["href"] or "")
            r["id"] = mm.group(1) if mm else ""
            out.append(r)
            print(f"{r['id']}\t{r['visibility']}\t{r['date']}\t{r['title']}")
        if a.json:
            Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        page.close()


if __name__ == "__main__":
    main()
