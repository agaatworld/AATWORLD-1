# Assemble Video 7: master (rendered parts) → full video with its 0.2 s cover; six excerpts A–F, each with its own cover,
# the voice cut at the same points, and a soft close into the brand intro (silent).
import subprocess, sys, os, re
Q = os.path.dirname(os.path.abspath(__file__)) + '/'
OUT = '/home/user/final/video7-hamalat-alquran/'
OPEN = '/home/user/final/Kalima_Muqawama_Brand_Kit/Deliverables/Logo_Animation/KM_Intro_Logo_Opener_5s.mp4'
VO = Q + 'voice7.wav'
src = open(Q + 'q7.py', encoding='utf-8').read()
EXC = {'A': (0.0, 36.72), 'B': (36.70, 81.60), 'C': (85.30, 116.30), 'D': (116.40, 144.15), 'E': (144.15, 182.30), 'F': (182.30, None)}
NAMES = {'A': 'bil-asharat', 'B': 'fama-zannukum', 'C': 'qabla-al-riyal', 'D': 'tumahhis-saffana', 'E': 'ishu-maa-kalam-allah', 'F': 'wa-irtaqibu'}
ENC = ['-c:v', 'libx264', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1',
       '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart']
MIN = ['-f', 'concat', '-safe', '0', '-i', Q + 'parts/list.txt']
def mdur():
    return sum(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', Q + f'parts/p{p}.mp4'])) for p in range(3))
def run(cmd): print(' '.join(cmd[:6]), '…'); subprocess.run(cmd, check=True)

def master():
    with open(Q + 'parts/list.txt', 'w') as f:
        for p in range(3): f.write(f"file '{Q}parts/p{p}.mp4'\n")
    # no joined copy on disk (space is tight): the parts are read through the concat list

def full(crf='21', maxrate='2600k'):
    out = OUT + 'KM_Video7_Hamalat_AlQuran_1080x1920.mp4'
    master(); dur = mdur()
    total = 0.2 + dur
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', '0.2', '-i', OUT + 'cover-A-two-shot-selected.jpg'] + MIN + ['-i', VO,
         '-filter_complex', f'[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[1:v]format=yuv420p,setsar=1[m];[c][m]concat=n=2:v=1:a=0[v];'
                            f'[2:a]adelay=200|200,apad,atrim=0:{total:.3f}[a]',
         '-map', '[v]', '-map', '[a]', '-crf', crf, '-maxrate', maxrate, '-bufsize', '5200k'] + ENC + [out])
    return out

def full2(vb='880k'):
    """two-pass, sized to send in chat (~27 MB); a light denoise removes the render grain so bits go to the picture"""
    out = OUT + 'KM_Video7_Hamalat_AlQuran_1080x1920.mp4'
    master(); dur = mdur(); total = 0.2 + dur
    base = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', '0.2', '-i', OUT + 'cover-A-two-shot-selected.jpg'] + MIN + ['-i', VO,
            '-filter_complex', f'[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[1:v]hqdn3d=1.5:1.5:4:4,format=yuv420p,setsar=1[m];[c][m]concat=n=2:v=1:a=0[v];'
                               f'[2:a]adelay=200|200,apad,atrim=0:{total:.3f}[a]', '-map', '[v]', '-map', '[a]',
            '-c:v', 'libx264', '-preset', 'slow', '-b:v', vb, '-maxrate', '2400k', '-bufsize', '4800k', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1',
            '-passlogfile', Q + 'x264pass']
    run(base + ['-pass', '1', '-an', '-f', 'null', '/dev/null'])
    run(base + ['-pass', '2', '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-movflags', '+faststart', out])
    return out

def excerpt(n, crf="23"):
    a, b = EXC[n]
    out = OUT + f'excerpts/KM_Video7_{n}_{NAMES[n]}.mp4'; cov = OUT + f'excerpts/excerpt-{n}-cover.jpg'
    if b is None:                                   # F runs to the end of the master, whose own close and outro are kept
        dur = mdur() - a
        total = 0.2 + dur
        fc = (f'[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[1:v]trim=start={a}:end={a + dur},setpts=PTS-STARTPTS,hqdn3d=1.5:1.5:4:4,format=yuv420p,setsar=1[m];'
              f'[c][m]concat=n=2:v=1:a=0[v];[3:a]atrim=start={a},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,adelay=200|200,apad,atrim=0:{total:.3f}[a]')
    else:
        L = b - a; X = 0.8; total = 0.2 + L + 5.0 - X
        fc = (f'[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[1:v]trim=start={a}:end={b},setpts=PTS-STARTPTS,hqdn3d=1.5:1.5:4:4,format=yuv420p,setsar=1[m];'
              f'[2:v]trim=0:5,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[o];[m][o]xfade=transition=fade:duration={X}:offset={L - X:.3f}[mo];'
              f'[c][mo]concat=n=2:v=1:a=0[v];'
              f'[3:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={L - 0.35:.3f}:d=0.35,adelay=200|200,apad,atrim=0:{total:.3f}[a]')
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', '0.2', '-i', cov] + MIN + ['-i', OPEN, '-i', VO,
         '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-crf', crf, '-maxrate', '3000k', '-bufsize', '6000k'] + ENC + [out])
    return out

if __name__ == '__main__':
    what = sys.argv[1]
    master()
    if what == 'master': pass
    elif what == 'full': print(full(*sys.argv[2:]))
    elif what == 'full2': print(full2(*sys.argv[2:]))
    elif what == 'excerpts':
        for n in (sys.argv[2:] or EXC): print(excerpt(n))
