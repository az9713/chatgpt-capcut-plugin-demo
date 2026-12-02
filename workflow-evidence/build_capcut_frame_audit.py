"""Derive frame-indexed instruction ledgers from the saved seed and final draft.

Preview source times are nominal timeline requests, not codec image matches.
Final source indices describe the explicit native-24-fps local render recipe.
"""
import csv
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'workflow-evidence'
PLAYER = ROOT
seed = json.loads((WORK / 'capcut_seed.json').read_text(encoding='utf-8'))
final = json.loads((WORK / 'capcut_saved_cloud.json').read_text(encoding='utf-8'))
probe = json.loads((WORK / 'capcut_preview_probe.json').read_text(encoding='utf-8'))
video = probe['streams'][0]
assert video['avg_frame_rate'] == '30/1' and int(video['nb_frames']) == 2250
assert Fraction(video['duration']) == 75
(WORK / 'capcut_preview_probe.json').write_text(json.dumps(probe, indent=2), encoding='utf-8')
notes = [
 ('Near-ending teaser', 'Move a three-second near-ending excerpt before the exterior.',
  'Preview the destination and create an opening hook; editorial interpretation, not recovered AI reasoning.',
  'Codex shifted source 195–198 to 197.5–200.5 s; final frames 0–71.'),
 ('Exterior establishment', 'Select eight seconds from the source opening after the teaser.',
  'Establish the building and restore an exterior-to-interior route.',
  'Codex extended source 0–8 to 0–12 s; final frames 72–359.'),
 ('Entry passage', 'Skip source 8–16 s; retain source 16–23 s.',
  'Compress connecting travel while preserving entry orientation.',
  'Same source range retained at final 15–22 s; frames 360–527.'),
 ('Dining room', 'Skip source 23–62 s; retain eight seconds of room coverage.',
  'Prioritize the furnished destination over navigation; the first selection is brief.',
  'Codex widened source 62–70 to 58–70 s; final frames 528–815.'),
 ('Library approach', 'Skip source 70–90 s; retain an eight-second approach/reveal.',
  'Reach the next useful interior sooner, at the cost of route continuity.',
  'Codex widened source 90–98 to 88–98 s; final frames 816–1055.'),
 ('Library continuation', 'Continue from source 98 s for fourteen seconds, contiguous with the prior source.',
  'Allow sustained room coverage without a source-time jump at this segment boundary.',
  'Codex extended source 98–112 to 98–113 s; final frames 1056–1415.'),
 ('Connecting/stair passage', 'Skip source 112–140 s; retain five seconds of connecting travel.',
  'A possible bridge, but it uses showcase time on navigation. The model’s actual motive is unrecorded.',
  'Codex replaced this source with 113–119 s of library continuation; final frames 1416–1559.'),
 ('Tea-room approach', 'Skip source 145–168 s; retain seventeen seconds of approach.',
  'Preserves travel, but delays the room payoff with a long approach and wall-facing views.',
  'Codex replaced this source with 190.75–195.75 s; final frames 1560–1679.'),
 ('Closing view', 'Request source 196–201 s for the five-second ending.',
  'Reserve a closing payoff; the requested range overruns the actual 200.750 s source by 0.250 s.',
  'Codex corrected the range to 195.75–200.75 s; final frames 1680–1799.'),
]
seed_index = {s['id']: s for s in seed['segments']}
children = next(s for s in seed['segments'] if s['type'] == 'DRAFT')['children']
placements = {c['id']: c['timeline_param'] for c in children}

def shots_for(segments, fps, is_seed):
    shots = []
    for s in segments:
        if s['type'] != 'VIDEO':
            continue
        timeline = placements[s['id']] if is_seed else s['timeline']
        start = Fraction(timeline['start.ms'], 1000)
        duration = Fraction(timeline['duration.ms'], 1000)
        first, end = start * fps, (start + duration) * fps
        assert first.denominator == end.denominator == 1
        index = int(s['id'].split('_')[1])
        label, operation, why, fate = notes[index]
        shots.append({'id': s['id'], 'label': label, 'first': int(first), 'last': int(end) - 1,
                      'start': float(start), 'duration': float(duration),
                      'sourceStart': s['attributes']['start.ms'] / 1000,
                      'operation': operation, 'why': why, 'fate': fate})
    shots.sort(key=lambda s: s['first'])
    assert len(shots) == 9 and shots[0]['first'] == 0 and shots[-1]['last'] == fps * 75 - 1
    assert all(a['last'] + 1 == b['first'] for a, b in zip(shots, shots[1:]))
    return shots

data = {'sourceDuration': 200.75, 'seed': {'fps': 30, 'count': 2250,
    'shots': shots_for(seed['segments'], 30, True)},
    'final': {'fps': 24, 'count': 1800, 'shots': shots_for(final['segments'], 24, False)}}

def layers(frame, version):
    t = Fraction(frame, data[version]['fps'])
    if version == 'seed':
        music = 'Piano specified at volume 0.14; source-clip audio muted'
        if t < 2:
            music += '; specified opening fade'
        elif t >= Fraction(143, 2):
            music += '; specified closing fade'
        return 'No text or color-filter segments in seed', music
    title = next((name for start, end, name in [(84, 180, 'Pagoda at Dusk'),
        (1152, 1236, 'Library'), (1608, 1680, 'Tea Room')] if start <= frame < end), '')
    picture = 'Local global color correction; FFmpeg encode' + (f'; title scheduled: {title} (with fades)' if title else '; no title scheduled')
    sound = 'CapCut piano, locally mixed by FFmpeg'
    if t < 15 or t >= 70:
        sound += '; CapCut nature recording scheduled (with fades)'
    if t < 2:
        sound += '; piano opening fade'
    elif t >= Fraction(143, 2):
        sound += '; piano closing fade'
    return picture, sound

for folder in dict.fromkeys((ROOT, PLAYER)):
    folder.mkdir(exist_ok=True)
    (folder / 'capcut-frame-audit.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    evidence = folder / 'workflow-evidence'
    evidence.mkdir(exist_ok=True)
    for name in ('capcut_preview_probe.json', 'build_capcut_frame_audit.py'):
        if (WORK / name).resolve() != (evidence / name).resolve():
            shutil.copy2(WORK / name, evidence / name)
    for version, name in [('seed', 'capcut_preview_frames.csv'), ('final', 'polished_final_frames.csv')]:
        info = data[version]
        with (evidence / name).open('w', encoding='utf-8-sig', newline='') as out:
            writer = csv.writer(out)
            writer.writerow(['frame_zero_based', 'output_fps', 'output_seconds', 'shot_id', 'shot_label',
                'requested_source_seconds', 'recipe_source_frame_24fps', 'source_mapping_basis',
                'source_request_status', 'capcut_seed_operation', 'editorial_interpretation',
                'fate_in_delivered_edit', 'picture_layers', 'audio_layers'])
            for frame in range(info['count']):
                shot = next(s for s in info['shots'] if s['first'] <= frame <= s['last'])
                source = Fraction(str(shot['sourceStart'])) + Fraction(frame - shot['first'], info['fps'])
                source_frame = source * 24 if version == 'final' else None
                if version == 'final':
                    assert source_frame.denominator == 1 and source < Fraction('200.75')
                picture, sound = layers(frame, version)
                writer.writerow([frame, info['fps'], f'{frame / info["fps"]:.9f}', shot['id'], shot['label'],
                    f'{float(source):.9f}', int(source_frame) if source_frame is not None else '',
                    'Explicit local edit recipe; not a pixel-match audit' if version == 'final' else
                    'Nominal seed request; cloud frame resampling is unverified',
                    'Requested timestamp is beyond source end' if source >= Fraction('200.75') else
                    'Within source at frame start; the seed’s last shot still overruns' if version == 'seed' and shot['id'] == 'video_8' else
                    'Within source range', shot['operation'], shot['why'], shot['fate'], picture, sound])
print('Generated 2,250 nominal preview-frame rows and 1,800 final recipe-frame rows.')
