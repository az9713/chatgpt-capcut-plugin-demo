"""Rebuild portable report pages from checked-in Markdown and local assets."""
from pathlib import Path
import re
import markdown

ROOT = Path(__file__).resolve().parents[1]
target = ROOT / 'CAPCUT_EDIT_CHANGELOG.html'
old = target.read_text(encoding='utf-8')
style = re.search(r'<style>(.*?)</style>', old, re.S).group(1)
panels = []
tabs = []
for name, source, label in [('changes', 'CAPCUT_EDIT_CHANGELOG.md', 'Editing changes'),
                           ('workflow', 'CAPCUT_WORKFLOW.md', 'How it was made'),
                           ('capcut', 'CAPCUT_FRAME_AUDIT.md', 'CapCut: frame by frame')]:
    md = markdown.Markdown(extensions=['tables', 'fenced_code', 'toc'])
    article = md.convert((ROOT / source).read_text(encoding='utf-8'))
    article = article.replace('<div id="workflow-animation-slot"></div>',
                              (ROOT / 'workflow-animation.inc').read_text(encoding='utf-8'))
    selected = name == 'changes'
    tabs.append(f'<button id="tab-{name}" role="tab" aria-controls="{name}" aria-selected="{str(selected).lower()}" tabindex="{0 if selected else -1}">{label}</button>')
    hidden = '' if selected else ' hidden'
    panels.append(f'<section id="{name}" role="tabpanel" aria-labelledby="tab-{name}" tabindex="0"{hidden}><details><summary>Contents — {label}</summary>{md.toc}</details><article>{article}</article></section>')
target.write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Codex + CapCut — editing changes and workflow</title><style>{style}</style>
<link rel="stylesheet" href="report-tabs.css"><link rel="stylesheet" href="workflow-animation.css"></head><body><main>
<nav aria-label="Report links"><a href="index.html">Play comparison</a><a href="https://github.com/az9713/chatgpt-capcut-plugin-demo">GitHub repository</a><a href="CAPCUT_EDIT_CHANGELOG.md" download>Download change log</a><a href="CAPCUT_WORKFLOW.md" download>Download workflow</a><a href="CAPCUT_FRAME_AUDIT.md" download>Download CapCut audit</a></nav>
<div class="report-tabs" role="tablist" aria-label="Report sections">{''.join(tabs)}</div>{''.join(panels)}
<noscript><style>section[role="tabpanel"][hidden]{{display:block!important}}.report-tabs{{display:none}}</style><p>JavaScript is disabled; all report sections are shown.</p></noscript>
</main><script src="report-tabs.js"></script><script src="capcut-frame-inspector.js"></script><script src="workflow-animation.js"></script></body></html>''', encoding='utf-8')
fragment = (ROOT / 'workflow-animation.inc').read_text(encoding='utf-8')
(ROOT / 'workflow-animation.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Codex + CapCut — animated workflow</title>
<style>{style}</style><link rel="stylesheet" href="workflow-animation.css"></head><body><main id="workflow"><nav><a href="index.html">Play comparison</a><a href="CAPCUT_EDIT_CHANGELOG.html#workflow">Full workflow report</a><a href="https://github.com/az9713/chatgpt-capcut-plugin-demo">GitHub repository</a></nav><h1>How Codex, CapCut, and FFmpeg worked together</h1><p>A 12-step reconstruction of this project’s recorded handoffs. Press Play walkthrough or select a step. Message cards are summaries, not raw network logs.</p>{fragment}</main><script src="workflow-animation.js"></script></body></html>''', encoding='utf-8')
player = (ROOT / 'pagoda-player.html').read_text(encoding='utf-8')
for name in ('index.html', 'pagoda-comparison.html'):
    (ROOT / name).write_text(player, encoding='utf-8')
print('Built six portable HTML pages with report tabs, workflow animation, and comparison player.')
