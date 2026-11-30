# Video 10: rendered parts + 0.2 s cover + voice → final (sized for chat, ~≤28 MB), then delete the parts
import subprocess, os
Q = os.path.dirname(os.path.abspath(__file__)) + '/'
OUT = '/home/user/final/video10-minbar-alkhitab/'
with open(Q + 'parts/list.txt', 'w') as f:
    for p in range(3): f.write(f"file '{Q}parts/p{p}.mp4'\n")
dur = sum(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', Q + f'parts/p{p}.mp4'])) for p in range(3))
total = 0.2 + dur
cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', '0.2', '-i', OUT + 'cover-A-oath-selected.jpg',
       '-f', 'concat', '-safe', '0', '-i', Q + 'parts/list.txt', '-i', Q + 'voice10.wav',
       '-filter_complex', f'[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[1:v]hqdn3d=1.2:1.2:3:3,format=yuv420p,setsar=1[m];[c][m]concat=n=2:v=1:a=0[v];'
                          f'[2:a]adelay=200|200,apad,atrim=0:{total:.3f}[a]', '-map', '[v]', '-map', '[a]',
       '-c:v', 'libx264', '-preset', 'slow', '-b:v', '2050k', '-maxrate', '3500k', '-bufsize', '7000k', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1',
       '-passlogfile', Q + 'x264pass']
subprocess.run(cmd + ['-pass', '1', '-an', '-f', 'null', '/dev/null'], check=True)
subprocess.run(cmd + ['-pass', '2', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', OUT + 'KM_Video10_Minbar_AlKhitab_1080x1920.mp4'], check=True)
print('done', round(total, 2), 's')
