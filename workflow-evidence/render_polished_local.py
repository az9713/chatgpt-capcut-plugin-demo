"""Render the saved CapCut timeline locally, with the user's explicit approval."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = Path(__file__).resolve().parent
SOURCE = ROOT / 'assets' / 'original.mp4'
OUTPUT = ROOT / 'assets' / 'polished.mp4'
DRAFT = json.loads((WORK / 'capcut_saved_cloud.json').read_text(encoding='utf-8'))
shots = sorted((s for s in DRAFT['segments'] if s['type'] == 'VIDEO'),
               key=lambda s: s['timeline']['start.ms'])
assert len(shots) == 9
assert sum(s['timeline']['duration.ms'] for s in shots) == 75000

# ASS gives consistent, antialiased titles with brief fades and safe margins.
ass = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Segoe UI Semibold,40,&H00FFFFFF,&H00FFFFFF,&H50101216,&H80101216,0,0,0,0,100,100,1.5,0,1,1.3,0.8,8,64,64,64,1
Style: Label,Segoe UI,29,&H00FFFFFF,&H00FFFFFF,&H40101216,&H80101216,0,0,0,0,100,100,0.8,0,1,1.3,0.6,2,64,64,76,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:03.50,0:00:07.50,Title,,0,0,0,,{\\fad(350,450)}Pagoda at Dusk
Dialogue: 0,0:00:48.00,0:00:51.50,Label,,0,0,0,,{\\fad(250,350)}Library
Dialogue: 0,0:01:07.00,0:01:10.00,Label,,0,0,0,,{\\fad(250,350)}Tea Room
'''
(WORK / 'polished_titles.ass').write_text(ass, encoding='utf-8-sig')

args = ['ffmpeg', '-hide_banner', '-nostdin', '-y', '-filter_complex_threads', '2']
filters = []
for i, shot in enumerate(shots):
    attrs, timeline = shot['attributes'], shot['timeline']
    start, duration = attrs['start.ms'] / 1000, timeline['duration.ms'] / 1000
    assert start + duration <= 200.75
    args += ['-threads', '1', '-ss', str(start), '-t', str(duration), '-i', str(SOURCE)]
    filters.append(f'[{i}:v]trim=duration={duration},setpts=PTS-STARTPTS,fps=24,setsar=1[v{i}]')

args += ['-i', str(WORK / 'capcut_piano.m4a'), '-i', str(WORK / 'capcut_wind_birds.mp3')]
filters.append(''.join(f'[v{i}]' for i in range(len(shots))) +
               f'concat=n={len(shots)}:v=1:a=0[cut]')
# Comparable restrained color correction, not a reproduction of a proprietary LUT.
filters.append('[cut]colorbalance=rs=-0.008:bs=0.008:rm=-0.018:gm=0.002:bm=0.016:rh=-0.006:bh=0.008:pl=1,'
               'eq=saturation=0.975:contrast=1.005:brightness=0.002,'
               "ass=polished_titles.ass,format=yuv420p[vout]")

# Linear gain preserves the music's dynamics. Measured original piano: -17.55 LUFS;
# -5.5 dB targets a quiet bed around -23 LUFS. Nature recording is much quieter.
filters.append('[9:a]atrim=start=0:duration=75,asetpts=PTS-STARTPTS,'
               'aresample=48000,volume=-5.5dB,afade=t=in:st=0:d=2,'
               'afade=t=out:st=71.5:d=3.5[music]')
filters.append('[10:a]asplit=2[nature0][nature1]')
filters.append('[nature0]atrim=start=0:duration=15,asetpts=PTS-STARTPTS,'
               'aresample=48000,highpass=f=80,lowpass=f=8000,volume=11dB,'
               'afade=t=in:st=0:d=0.7,afade=t=out:st=13.5:d=1.5,'
               'apad=whole_dur=75[exterior]')
filters.append('[nature1]atrim=start=30:duration=5,asetpts=PTS-STARTPTS,'
               'aresample=48000,highpass=f=80,lowpass=f=8000,volume=11dB,'
               'afade=t=in:st=0:d=0.7,afade=t=out:st=3.5:d=1.5,'
               'adelay=70000:all=1,apad=whole_dur=75[ending]')
filters.append('[music][exterior][ending]amix=inputs=3:duration=longest:normalize=0,'
               'alimiter=limit=0.8913:level=false,atrim=duration=75[aout]')
graph = ';\n'.join(filters)
(WORK / 'polished_render.ffgraph').write_text(graph, encoding='utf-8')
args += ['-filter_complex_script', str(WORK / 'polished_render.ffgraph'),
         '-map', '[vout]', '-map', '[aout]', '-t', '75', '-r', '24', '-fps_mode', 'cfr',
         '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-profile:v', 'high',
         '-pix_fmt', 'yuv420p', '-video_track_timescale', '24000',
         '-color_primaries', 'bt709', '-colorspace', 'bt709', '-color_trc', 'iec61966-2-1',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart',
         '-metadata', 'title=Pagoda at Dusk',
         '-metadata', 'comment=CapCut timeline rendered locally at 24 fps with user approval; comparable subtle color correction.',
         '-progress', str(WORK / 'polished_render.progress'), '-nostats', str(OUTPUT)]
recipe = {'source': str(SOURCE), 'output': str(OUTPUT), 'fps': 24,
          'duration_seconds': 75, 'shots': shots,
          'titles': ['Pagoda at Dusk', 'Library', 'Tea Room'],
          'music': 'CapCut Sentimental Piano, v1281bgd000cdc7fgu7og65k0s8tti60',
          'ambience': 'CapCut Kenji Kageyama wild birds and wind, 6817167925540030466',
          'color': 'subtle local cool-neutral correction, approved substitute for CapCut filter',
          'render_command': args}
(WORK / 'polished_render_recipe.json').write_text(json.dumps(recipe, indent=2), encoding='utf-8')
with (WORK / 'polished_render.log').open('w', encoding='utf-8') as log:
    run = subprocess.run(args, cwd=WORK, stdout=log, stderr=subprocess.STDOUT)
if run.returncode:
    print((WORK / 'polished_render.log').read_text(encoding='utf-8')[-7000:])
    raise SystemExit(run.returncode)
print(json.dumps({'rendered': str(OUTPUT), 'bytes': OUTPUT.stat().st_size}))
