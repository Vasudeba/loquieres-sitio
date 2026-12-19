import subprocess, os
from playwright.sync_api import sync_playwright
S=[[0,3.2],[3.2,6.6],[6.6,10.8],[10.8,14.6],[14.6,18]]
FPS=30
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file:///home/claude/atinada/reel/reel2.html')
    for i,(a,e) in enumerate(S):
        tmp=f'r2esc{i}.tmp.mp4'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
        f0=round(a*FPS); f1=round(e*FPS)
        for f in range(f0,f1):
            pg.evaluate(f'render({f/FPS})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); assert ff.wait()==0; os.rename(tmp,f'r2esc{i}.mp4')
    b.close()
open('lista2.txt','w').write(''.join(f"file 'r2esc{i}.mp4'\n" for i in range(5)))
