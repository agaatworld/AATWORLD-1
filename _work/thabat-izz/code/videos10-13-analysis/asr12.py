import os, json
os.environ['HF_HUB_OFFLINE'] = '1'; os.environ['HF_HUB_DISABLE_XET'] = '1'
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
D = '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/v1013/'
m = WhisperModel('large-v3', device='cpu', compute_type='int8', cpu_threads=4)
res = {}
for name, f, kw in [('voc_vad', 'sep/htdemucs/a12/vocals.wav', dict(vad_filter=True, beam_size=8)),
                    ('mix_plain', 'a12.wav', dict(beam_size=8))]:
    x, sr = sf.read(D + f); x = x.mean(1) if x.ndim == 2 else x
    x = resample_poly(x, 160, sr // 100).astype('float32') if sr != 16000 else x.astype('float32')
    r, _ = m.transcribe(x, language='ar', word_timestamps=True, condition_on_previous_text=False, **kw)
    out = [dict(start=round(s.start, 2), end=round(s.end, 2), text=s.text.strip(), words=[[w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)] for w in s.words]) for s in r]
    res[name] = out
    for s in out: print(name, s['start'], s['end'], s['text'])
json.dump(res, open(D + 'asr/t12_alt.json', 'w'), ensure_ascii=False, indent=0)
