import os, sys, json
os.environ['HF_HUB_OFFLINE'] = '1'; os.environ['HF_HUB_DISABLE_XET'] = '1'
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
D = '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/v1013/'
m = WhisperModel('large-v3', device='cpu', compute_type='int8', cpu_threads=4)
PROMPTS = {'10': 'خطبة جمعة باللغة العربية الفصحى، الشيخ الزبير الخزرجي، تعز، اليمن.',
           '11': 'خطبة الجمعة في مسجد العيسائي في مدينة تعز، البروفيسور جمال الرامسي، عن ممارسات مليشيا الحوثي.',
           '12': 'السلام عليك أخي القائد عمار الجندبي. أما بعد: بنا يا قادة الجبهات سيروا. شعر وكلام بالعربية.'}
for i in sys.argv[1:]:
    x, sr = sf.read(D + f'sep/htdemucs/a{i}/vocals.wav'); x = x.mean(1) if x.ndim == 2 else x
    x = resample_poly(x, 160, 441).astype('float32')
    r, info = m.transcribe(x, language='ar', word_timestamps=True, condition_on_previous_text=False, beam_size=8, initial_prompt=PROMPTS[i])
    out = [dict(start=round(s.start, 2), end=round(s.end, 2), text=s.text.strip(), words=[[w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)] for w in s.words]) for s in r]
    json.dump(out, open(D + f'asr/t{i}.json', 'w'), ensure_ascii=False, indent=0)
    for s in out: print(i, s['start'], s['end'], s['text'])
