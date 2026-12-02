"""Check published local references, HTML IDs, media, and frame ledgers."""
import csv
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.links=[]
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if 'id' in attrs:self.ids.append(attrs['id'])
        for key in ('href','src'):
            if key in attrs:self.links.append(attrs[key])

pages = {}
for path in ROOT.glob('*.html'):
    p=Page();p.feed(path.read_text(encoding='utf-8'));pages[path.name]=p
    assert len(p.ids)==len(set(p.ids)), f'Duplicate ID in {path.name}'
    assert '<html' in path.read_text(encoding='utf-8'), f'HTML fragment instead of page: {path.name}'
for name,p in pages.items():
    for link in p.links:
        url=urlsplit(link)
        if url.scheme or url.netloc:continue
        file=unquote(url.path) or name
        assert (ROOT/file).is_file(), f'{name}: missing {link}'
        if url.fragment and file in pages:
            assert unquote(url.fragment) in pages[file].ids, f'{name}: missing anchor {link}'
for path in ROOT.glob('*.js'):
    text=path.read_text(encoding='utf-8')
    links=re.findall(r"(?:fetch\(|evidence:)['\"]([^'\"]+)['\"]", text)
    for link in links:
        if not urlsplit(link).scheme:assert (ROOT/link).is_file(), f'{path.name}: missing {link}'
for name,count in [('capcut_preview_frames.csv',2250),('polished_final_frames.csv',1800)]:
    with (ROOT/'workflow-evidence'/name).open(encoding='utf-8-sig') as stream:rows=list(csv.DictReader(stream))
    assert len(rows)==count and [int(r['frame_zero_based']) for r in rows]==list(range(count))
    if count==1800:assert rows[600]['recipe_source_frame_24fps']=='1464'
for path in (ROOT/'assets').glob('*.mp4'):
    assert path.stat().st_size<100*1024*1024, f'GitHub file limit: {path.name}'
for path in ROOT.glob('*.html'):
    for link in pages[path.name].links:assert '127.0.0.1' not in link and 'localhost' not in link
print(f'Passed: {len(pages)} standalone HTML pages, unique IDs, local links/anchors, JS data/evidence references, 4,050 ledger rows, and video file sizes.')
