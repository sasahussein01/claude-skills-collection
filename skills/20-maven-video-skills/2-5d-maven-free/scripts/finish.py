"""Assemble a completed frames folder. Only standard Python, FFmpeg and FFprobe required."""
from pathlib import Path
import argparse, subprocess as sp, json, re, sys
p=argparse.ArgumentParser()
p.add_argument('output',type=Path)
p.add_argument('--audio',type=Path)
p.add_argument('--font',default='Arial')
p.add_argument('--ink',action='store_true',help='Extra antialiased contour pass with OpenCV')
a=p.parse_args()
root=a.output.resolve()
frames=root/'frames'
story=json.loads((frames/'story.json').read_text(encoding='utf8'))
fps=story.get('fps',60)
n=sum(s['n'] for s in story['shots'])
duration=n/fps
for i in range(1,n+1):
    if not (frames/f'{i:06}.jpg').is_file():sys.exit(f'Missing frame {i}')
def stamp(s):
    cs=round(100*s)
    return f'{cs//360000}:{cs//6000%60:02}:{cs//100%60:02}.{cs%100:02}'
if any(c in a.font for c in ',\n\r'):sys.exit('Invalid font family')
header=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Voice,{a.font},83,&H00FFFFFF,&H00FFFFFF,&H002B1E23,&H00000000,-1,0,0,0,100,100,0,0,1,6,0,5,58,58,0,1
Style: Label,{a.font},87,&H003529D5,&H00FFFFFF,&H00FFFFFF,&H00000000,-1,0,0,0,100,100,0,0,1,7,0,5,58,58,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
events=[]
for c in story.get('captions',[]):
    t,end,text=c[:3]
    label=len(c)>3 and c[3]=='label'
    if not 0<=t<end<=duration+.001:sys.exit(f'Caption outside runtime: {c}')
    if any(ch in text for ch in '{}\\\r\n'):sys.exit('Use plain, single-line captions')
    pos=r'{\pos(540,270)\fscx70\fscy70\t(0,90,\fscx105\fscy105)\t(90,145,\fscx100\fscy100)}' if label else r'{\pos(540,1385)}'
    style='Label' if label else 'Voice'
    events.append(f'Dialogue: 0,{stamp(t)},{stamp(end)},{style},,0,0,0,,{pos}{text}\n')
if events:(root/'captions.ass').write_text(header+''.join(events),encoding='utf-8-sig')
cmd=['ffmpeg','-v','error','-n','-framerate',str(fps),'-start_number','1','-i','frames/%06d.jpg']
if a.ink:
    import cv2
    cmd=['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(fps),'-i','-']
if a.audio:
    audio=a.audio.resolve(strict=True)
    length=float(sp.check_output(['ffprobe','-v','error','-of','csv=p=0','-show_entries','format=duration',str(audio)]))
    if length>duration+.05:sys.exit('Extend the shot list to fit the recording.')
    cmd+=['-i',str(audio),'-af','loudnorm=I=-15:TP=-2:LRA=9,apad','-ar','48000','-c:a','aac','-b:a','224k','-flags:a','+bitexact']
vf='scale=1080:1920:flags=lanczos'
if events:vf+=',ass=captions.ass:shaping=complex'
cmd+=['-vf',vf,'-t',str(duration),'-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','film.mp4']
if (root/'film.mp4').exists():sys.exit('Move the previous film.mp4 before exporting again.')
if not a.ink:sp.run(cmd,cwd=root,check=True)
else:
    with sp.Popen(cmd,cwd=root,stdin=sp.PIPE) as ff:
        for i in range(1,n+1):
            im=cv2.imread(str(frames/f'{i:06}.jpg'))
            if im.shape[:2]!=(1920,1080):im=cv2.resize(im,(1080,1920))
            gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
            edge=cv2.Canny(cv2.GaussianBlur(gray,(3,3),.83),49,102,L2gradient=True)
            mask=cv2.GaussianBlur(cv2.addWeighted(cv2.dilate(edge,None),.6,edge,.4,0),(3,3),.66)
            dark=cv2.multiply(cv2.subtract(im,(48,34,39,0)),cv2.cvtColor(mask,cv2.COLOR_GRAY2BGR),scale=.00365)
            ff.stdin.write(cv2.subtract(im,dark).tobytes())
        ff.stdin.close()
        if ff.wait():sys.exit('FFmpeg failed')
print(root/'film.mp4',n,'frames',round(duration,3),'seconds')

