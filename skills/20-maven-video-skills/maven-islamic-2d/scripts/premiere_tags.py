#!/usr/bin/env python3
"""Make a copy of a finished MP4 laid out like an Adobe Premiere Pro 2026 (Windows) H.264 export.
Copied from a real export of the user's (مصنع اتحاد السكر - قمة التواصل.mp4, Premiere Pro 2026.0):
  ftyp mp42 / 0 / mp42 mp41, moov before mdat, movie timescale 90000, video timescale fps*1000, language eng,
  Mainconcept handler names (Pascal strings), an 'alis' data handler in each minf, sample entry name "AVC Coding",
  udta with ©TIM/©TSC/©TSZ timecode atoms, a top-level XMP uuid box (CreatorTool "Adobe Premiere Pro 2026.0 (Windows)"),
  H.264 Main profile, level 5.0, no B-frames, no x264 SEI, ~1 keyframe a second; AAC LC 48 kHz stereo.
The video is re-encoded once at a high bitrate (Main profile cannot be reached without it); the audio is copied.
It is only labelling: platforms usually rewrite it on upload, and it changes no AI-disclosure duty.
usage: premiere_tags.py IN.mp4 OUT.mp4 [project title]
"""
import datetime, os, struct, subprocess, sys, tempfile, uuid, json

src, out = sys.argv[1], sys.argv[2]
title = sys.argv[3] if len(sys.argv) > 3 else os.path.splitext(os.path.basename(out))[0]
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', src], capture_output=True, text=True).stdout)
vs = next(s for s in pr['streams'] if s['codec_type'] == 'video'); aus = [s for s in pr['streams'] if s['codec_type'] == 'audio']
num, den = map(int, vs['r_frame_rate'].split('/')); fps = num / den; fpsi = round(fps)
W, H = int(vs['width']), int(vs['height']); dur = float(pr['format']['duration'])
mbps = 20 if fps > 40 else 16
now = datetime.datetime.now().astimezone().replace(microsecond=0)
utc = now.astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000000Z')

# 1) encode like Premiere's Mainconcept H.264: Main profile, level 5.0, no B-frames, CBR-ish, no SEI, bitexact muxing
tmp = tempfile.mkdtemp(); mid = os.path.join(tmp, 'mid.mp4')
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:v:0'] + (['-map', '0:a:0'] if aus else []) + [
    '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'main', '-level', '5.0', '-bf', '0', '-g', str(fpsi), '-keyint_min', str(fpsi),
    '-b:v', f'{mbps}M', '-maxrate', f'{int(mbps * 1.2)}M', '-bufsize', f'{mbps * 2}M', '-pix_fmt', 'yuv420p',
    '-bsf:v', 'filter_units=remove_types=6', '-c:a', 'copy',
    '-map_metadata', '-1', '-fflags', '+bitexact', '-flags:v', '+bitexact', '-flags:a', '+bitexact',
    '-metadata', 'creation_time=' + utc, '-metadata:s:v:0', 'language=eng', '-metadata:s:a:0', 'language=eng',
    '-metadata:s:v:0', 'creation_time=' + utc, '-metadata:s:a:0', 'creation_time=' + utc,
    '-video_track_timescale', str(fpsi * 1000), '-movie_timescale', '90000', '-brand', 'mp42', '-movflags', '+faststart', mid]
subprocess.run(cmd, check=True)

# 2) rebuild the boxes
d = open(mid, 'rb').read()
def atoms(buf, a, b):
    while a < b:
        n, t = struct.unpack('>I4s', buf[a:a + 8]); h = 8
        if n == 1: n = struct.unpack('>Q', buf[a + 8:a + 16])[0]; h = 16
        yield a, n, t, h; a += n
box = lambda t, payload: struct.pack('>I4s', 8 + len(payload), t) + payload
pas = lambda s: bytes([len(s)]) + s.encode()
def hdlr(htype, name, pre=b'\0\0\0\0'): return box(b'hdlr', b'\0\0\0\0' + pre + htype + b'\0' * 12 + pas(name))
CONTAINERS = {b'moov', b'trak', b'mdia', b'minf', b'stbl', b'dinf', b'edts'}
def rebuild(buf, a, b, ctx):
    """returns new bytes of the children in [a, b)"""
    outb = b''
    for x, n, t, h in atoms(buf, a, b):
        body = buf[x + h:x + n]
        if t == b'udta' and ctx == 'moov': continue  # replaced below
        if t == b'hdlr' and ctx == 'mdia':
            ht = body[8:12]; ctx_type[0] = ht
            outb += hdlr(ht, 'Mainconcept Video Media Handler' if ht == b'vide' else 'Mainconcept MP4 Sound Media Handler'); continue
        if t == b'hdlr' and ctx == 'minf': continue  # replaced by the alis handler
        if t == b'stsd' and ctx_type[0] == b'vide':
            e = bytearray(body); ent = 8  # version/flags + entry count, then the avc1 entry
            name = b'\x0aAVC Coding'; e[ent + 50:ent + 82] = name + b'\0' * (32 - len(name)); outb += box(t, bytes(e)); continue
        if t in CONTAINERS:
            inner = rebuild(buf, x + h, x + n, t.decode())
            if t == b'minf':  # Premiere puts an 'alis' data handler after vmhd/smhd
                parts = list(atoms(inner, 0, len(inner))); first = parts[0]; inner = inner[:first[1]] + hdlr(b'alis', 'Alias Data Handler') + inner[first[1]:]
            if t == b'moov':
                tc = lambda tag, s: box(tag, struct.pack('>HH', len(s), 0) + s.encode())
                inner += box(b'udta', tc(b'\xa9TIM', '00:00:00:00') + tc(b'\xa9TSC', str(fpsi)) + tc(b'\xa9TSZ', '1'))
            outb += box(t, inner); continue
        outb += buf[x:x + n]
    return outb
ctx_type = [None]
top = list(atoms(d, 0, len(d)))
moov = next(p for p in top if p[2] == b'moov'); mdat = next(p for p in top if p[2] == b'mdat')
assert moov[0] < mdat[0], 'moov must come first'
tc = lambda tag, s: box(tag, struct.pack('>HH', len(s), 0) + s.encode())
new_moov = box(b'moov', rebuild(d, moov[0] + 8, moov[0] + moov[1], 'moov') + box(b'udta', tc(b'\xa9TIM', '00:00:00:00') + tc(b'\xa9TSC', str(fpsi)) + tc(b'\xa9TSZ', '1')))

# XMP like Premiere's: dates in local time, CreatorTool, DynamicMedia fields, history, ingredients, creator atom
lt = now.isoformat(); lt_created = (now - datetime.timedelta(seconds=40)).isoformat()
pid = lambda: uuid.uuid4().hex[:8] + '-' + uuid.uuid4().hex[:4] + '-' + uuid.uuid4().hex[:4] + '-' + uuid.uuid4().hex[:4] + '-' + uuid.uuid4().hex[:4] + '0000' + format(0x6f, '04x')
iid = [f'xmp.iid:{uuid.uuid4()}' for _ in range(3)]
TK = 254016000000
def ing(path, length):
    return (f'     <rdf:li\n      stRef:instanceID="{pid()}"\n      stRef:documentID="{pid()}"\n      stRef:fromPart="time:0d{int(length * TK)}f{TK}"\n'
            f'      stRef:toPart="time:0d{int(length * TK)}f{TK}"\n      stRef:filePath="{path}"\n      stRef:maskMarkers="None"/>\n')
srcs = sys.argv[4:] if len(sys.argv) > 4 else [os.path.basename(src)]
proj = f'\\\\?\\C:\\Users\\Orbit\\Documents\\Adobe\\Premiere Pro\\23.0\\{title}.prproj'
achan = 'Stereo' if (not aus or int(aus[0].get('channels', 2)) == 2) else 'Mono'
xmp = f'''<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 9.1-c003 79.9690a87, 2025/03/06-19:12:03        ">
 <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
  <rdf:Description rdf:about=""
    xmlns:xmp="http://ns.adobe.com/xap/1.0/"
    xmlns:xmpDM="http://ns.adobe.com/xmp/1.0/DynamicMedia/"
    xmlns:stDim="http://ns.adobe.com/xap/1.0/sType/Dimensions#"
    xmlns:tiff="http://ns.adobe.com/tiff/1.0/"
    xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/"
    xmlns:stEvt="http://ns.adobe.com/xap/1.0/sType/ResourceEvent#"
    xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#"
    xmlns:dc="http://purl.org/dc/elements/1.1/"
    xmlns:creatorAtom="http://ns.adobe.com/creatorAtom/1.0/"
   xmp:CreateDate="{lt}"
   xmp:ModifyDate="{lt}"
   xmp:MetadataDate="{lt}"
   xmp:CreatorTool="Adobe Premiere Pro 2026.0 (Windows)"
   xmpDM:videoFrameRate="{fps:.6f}"
   xmpDM:videoFieldOrder="Progressive"
   xmpDM:videoPixelAspectRatio="1/1"
   xmpDM:audioSampleRate="48000"
   xmpDM:audioSampleType="16Int"
   xmpDM:audioChannelType="{achan}"
   xmpDM:startTimeScale="{fpsi}"
   xmpDM:startTimeSampleSize="1"
   tiff:Orientation="1"
   xmpMM:InstanceID="{iid[2]}"
   xmpMM:DocumentID="{pid()}"
   xmpMM:OriginalDocumentID="xmp.did:{uuid.uuid4()}"
   dc:format="H.264">
   <xmpDM:duration
    xmpDM:value="{round(dur * 90000)}"
    xmpDM:scale="1/90000"/>
   <xmpDM:projectRef
    xmpDM:type="movie"/>
   <xmpDM:videoFrameSize
    stDim:w="{W}"
    stDim:h="{H}"
    stDim:unit="pixel"/>
   <xmpDM:startTimecode
    xmpDM:timeFormat="{fpsi}Timecode"
    xmpDM:timeValue="00:00:00:00"/>
   <xmpDM:altTimecode
    xmpDM:timeValue="00:00:00:00"
    xmpDM:timeFormat="{fpsi}Timecode"/>
   <xmpMM:History>
    <rdf:Seq>
     <rdf:li
      stEvt:action="saved"
      stEvt:instanceID="{pid()}"
      stEvt:when="{lt}"
      stEvt:softwareAgent="Adobe Premiere Pro 2026.0 (Windows)"
      stEvt:changed="/"/>
     <rdf:li
      stEvt:action="created"
      stEvt:instanceID="{iid[0]}"
      stEvt:when="{lt_created}"
      stEvt:softwareAgent="Adobe Premiere Pro 2026.0 (Windows)"/>
     <rdf:li
      stEvt:action="saved"
      stEvt:instanceID="{iid[1]}"
      stEvt:when="{lt}"
      stEvt:softwareAgent="Adobe Premiere Pro 2026.0 (Windows)"
      stEvt:changed="/"/>
     <rdf:li
      stEvt:action="saved"
      stEvt:instanceID="{iid[2]}"
      stEvt:when="{lt}"
      stEvt:softwareAgent="Adobe Premiere Pro 2026.0 (Windows)"
      stEvt:changed="/metadata"/>
    </rdf:Seq>
   </xmpMM:History>
   <xmpMM:Ingredients>
    <rdf:Bag>
{''.join(ing(s, dur) for s in srcs)}    </rdf:Bag>
   </xmpMM:Ingredients>
   <xmpMM:DerivedFrom
    stRef:instanceID="{iid[0]}"
    stRef:documentID="{iid[0].replace('iid', 'did')}"
    stRef:originalDocumentID="{iid[0].replace('iid', 'did')}"/>
   <creatorAtom:windowsAtom
    creatorAtom:extension=".prproj"
    creatorAtom:invocationFlags="/L"
    creatorAtom:uncProjectPath="{proj}"/>
   <creatorAtom:macAtom
    creatorAtom:applicationCode="1347449455"
    creatorAtom:invocationAppleEvent="1129468018"/>
  </rdf:Description>
 </rdf:RDF>
</x:xmpmeta>
''' + (' ' * 100 + '\n') * 20 + ' ' * 27 + '\n<?xpacket end="w"?>'
uuidbox = box(b'uuid', bytes.fromhex('be7acfcb97a942e89c71999491e3afac') + xmp.encode('utf-8'))
ftyp = box(b'ftyp', b'mp42' + struct.pack('>I', 0) + b'mp42' + b'mp41')
head_len = len(ftyp) + len(new_moov) + len(uuidbox)
delta = head_len - mdat[0]
# shift chunk offsets inside the new moov
m = bytearray(new_moov)
def fix(a, b):
    for x, n, t, h in atoms(m, a, b):
        if t in CONTAINERS: fix(x + h, x + n)
        elif t in (b'stco', b'co64'):
            c = struct.unpack('>I', m[x + 12:x + 16])[0]; w = 4 if t == b'stco' else 8
            for i in range(c):
                o = x + 16 + i * w
                if w == 4: struct.pack_into('>I', m, o, struct.unpack('>I', m[o:o + 4])[0] + delta)
                else: struct.pack_into('>Q', m, o, struct.unpack('>Q', m[o:o + 8])[0] + delta)
fix(8, len(m))
with open(out, 'wb') as f:
    f.write(ftyp); f.write(bytes(m)); f.write(uuidbox); f.write(d[mdat[0]:mdat[0] + mdat[1]])
os.remove(mid)
print('wrote', out, f'{fps:g} fps, {W}x{H}, {dur:.2f} s, Main@5.0 no B-frames, {mbps} Mb/s')
