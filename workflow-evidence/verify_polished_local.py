import io
import os
import json
import re
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WORK = Path(__file__).resolve().parent
VIDEO = WORK.parent / 'assets' / 'polished.mp4'
probe = json.loads(subprocess.check_output([
    'ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(VIDEO)]))
v = next(s for s in probe['streams'] if s['codec_type'] == 'video')
a = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
assert v['avg_frame_rate'] == '24/1' and v['r_frame_rate'] == '24/1'
assert int(v['nb_frames']) == 1800
assert (v['width'], v['height']) == (1280, 720)
assert abs(float(probe['format']['duration']) - 75) < 0.05
assert a['channels'] == 2 and a['sample_rate'] == '48000'

decode = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(VIDEO),
                         '-f', 'null', os.devnull], capture_output=True, text=True)
assert decode.returncode == 0 and not decode.stderr.strip(), decode.stderr
black = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(VIDEO), '-an',
    '-vf', 'blackdetect=d=0.15:pix_th=0.05', '-f', 'null', os.devnull],
    capture_output=True, text=True, check=True)
black_intervals = [line for line in black.stderr.splitlines() if 'black_start:' in line]
assert not black_intervals, black_intervals
audio = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(VIDEO), '-vn', '-af',
    'loudnorm=I=-23:TP=-1:LRA=11:print_format=json', '-f', 'null', os.devnull],
    capture_output=True, text=True, check=True)
blocks = re.findall(r'\{\s*"input_i".*?\}', audio.stderr, flags=re.S)
assert blocks, audio.stderr
levels = json.loads(blocks[-1])
assert float(levels['input_tp']) < -1, levels
assert -30 < float(levels['input_i']) < -18, levels

times = [0.5, 4.5, 9, 16, 25, 36, 49.5, 57, 63, 68.5, 70.5, 74.5]
sheet = Image.new('RGB', (1280, 3 * 204), (16, 18, 22))
draw = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype('arial.ttf', 16)
except OSError:
    font = ImageFont.load_default()
for i, t in enumerate(times):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(t),
        '-i', str(VIDEO), '-frames:v', '1', '-vf', 'scale=320:180',
        '-f', 'image2pipe', '-vcodec', 'png', '-'])
    frame = Image.open(io.BytesIO(raw)).convert('RGB')
    x, y = i % 4 * 320, i // 4 * 204
    sheet.paste(frame, (x, y))
    draw.text((x + 8, y + 182), f'{t:04.1f} s', fill='white', font=font)
sheet.save(WORK / 'polished_final_review.jpg', quality=94)
report = {'file': str(VIDEO), 'duration_seconds': float(probe['format']['duration']),
    'width': v['width'], 'height': v['height'], 'fps': v['avg_frame_rate'],
    'frames': int(v['nb_frames']), 'video_codec': v['codec_name'],
    'audio_codec': a['codec_name'], 'audio_channels': a['channels'],
    'audio_sample_rate': a['sample_rate'], 'audio_measurements': levels,
    'decode_errors': [], 'black_intervals': black_intervals,
    'bytes': int(probe['format']['size']),
    'review_sheet': str(WORK / 'polished_final_review.jpg')}
(WORK / 'polished_final_verification.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
