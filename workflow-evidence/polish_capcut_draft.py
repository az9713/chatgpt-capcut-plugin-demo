import json
import sys
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, os.environ['CAPCUT_BUILDER_SCRIPTS'])
from apply_materials import apply_audio, apply_filter, apply_text
from manage_materials import update_material, update_placement

draft = json.loads((ROOT / 'capcut_seed.json').read_text(encoding='utf-8'))
operations = []

def take(label, result):
    global draft
    if not result['check_result']['valid']:
        raise ValueError(result['check_result'])
    operations.append({'label': label, 'warnings': result['warnings'],
                       'added': result['added_segment_ids'],
                       'updated': result['updated_segment_ids']})
    draft = result['draft']

# Retiming uses the plugin's atomic operations. Move later clips first so
# every intermediate draft retains legal, nonoverlapping video layers.
shots = [
    ('video_0', 0, 3000, 197500),
    ('video_1', 3000, 12000, 0),
    ('video_2', 15000, 7000, 16000),
    ('video_3', 22000, 12000, 58000),
    ('video_4', 34000, 10000, 88000),
    ('video_5', 44000, 15000, 98000),
    ('video_6', 59000, 6000, 113000),
    ('video_7', 65000, 5000, 190750),
    ('video_8', 70000, 5000, 195750),
]
for sid, start, duration, source_start in reversed(shots):
    take('Place ' + sid, update_placement(draft, sid, start_ms=start, duration_ms=duration))
    take('Trim ' + sid, update_material(draft, sid, **{
        'start.ms': source_start, 'end.ms': source_start + duration, 'volume': 0.0}))

style = {'font': 'vimo://7317175475195875841', 'font_size': 6,
         'alignment': 1, 'text_color': '#FFFFFFFF',
         'border_color': '#101216FF', 'border_width': 0.04, 'border_alpha': 0.7}
take('Opening title', apply_text(draft, content='Pagoda at Dusk',
     start_ms=3500, duration_ms=4000,
     text_style={**style, 'font_size': 7},
     layout={'position_x': 0, 'position_y': 0.72, 'scale_x': 1, 'scale_y': 1}))
take('Library label', apply_text(draft, content='Library',
     start_ms=48000, duration_ms=3500, text_style=style,
     layout={'position_x': 0, 'position_y': -0.72, 'scale_x': 0.85, 'scale_y': 0.85}))
take('Tea room label', apply_text(draft, content='Tea Room',
     start_ms=67000, duration_ms=3000, text_style=style,
     layout={'position_x': 0, 'position_y': -0.72, 'scale_x': 0.85, 'scale_y': 0.85}))

# Verified 95-second CapCut catalog ambience. Neither excerpt overruns it.
ambience = 'sid://6817167925540030466'
for label, start, duration, offset, volume in [
    ('Exterior ambience', 0, 15000, 0, 0.065),
    ('Closing ambience', 70000, 5000, 30000, 0.08),
]:
    result = apply_audio(draft, meta_type='SOUND', source=ambience,
                         start_ms=start, duration_ms=duration,
                         source_start_ms=offset, volume=volume)
    sid = result['added_segment_ids'][0]
    take(label, result)
    take(label + ' fades', update_material(draft, sid, **{
         'fade_in.ms': 700, 'fade_out.ms': 1500}))

# Cool, slightly muted catalog filter at a deliberately restrained strength.
take('Subtle cool-neutral finish', apply_filter(draft,
     source='vimo://7308710164272517634', intensity=0.12,
     start_ms=0, duration_ms=75000))

# Final semantic review supplements the builder's structural checks.
index = {s['id']: s for s in draft['segments']}
for sid, start, duration, source_start in shots:
    s = index[sid]
    assert s['timeline']['start.ms'] == start
    assert s['timeline']['duration.ms'] == duration
    assert s['attributes']['start.ms'] == source_start
    assert source_start + duration <= 200750
    assert s['attributes'].get('end.ms', source_start + duration) == source_start + duration
    assert s['layout']['layer'] == 0
assert sum(x[2] for x in shots) == 75000
assert sorted(s['attributes']['content'] for s in draft['segments'] if s['type'] == 'TEXT') == sorted([
    'Pagoda at Dusk', 'Library', 'Tea Room'])
assert len([s for s in draft['segments'] if s['type'] == 'AUDIO']) == 3
assert len([s for s in draft['segments'] if s['type'] == 'COLOR_FILTER']) == 1
(ROOT / 'capcut_polished.json').write_text(json.dumps(draft, ensure_ascii=False), encoding='utf-8')
(ROOT / 'capcut_polish_audit.json').write_text(json.dumps(operations, indent=2), encoding='utf-8')
print(json.dumps({'valid': True, 'duration_ms': 75000, 'shots': shots,
                  'operations': operations, 'draft': str(ROOT / 'capcut_polished.json')}))
