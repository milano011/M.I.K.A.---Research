#!/usr/bin/env python3
"""Rebuild the six Study 003 charts in Serbian and English.

Source: publications/003-gemma4-26b-llamacpp-rtx3060ti/README.md,
sections A.1–A.4, as reviewed on studija-003-nacrt.
SVG design follows Study 001. Use --png for 1200x675 PNG exports.
The default PNG renderer is rsvg-convert (librsvg + Cairo). A native
librsvg/Cairo fallback is provided when the CLI is unavailable.
"""
from argparse import ArgumentParser
from pathlib import Path
from html import escape
import shutil
import struct
import subprocess
import xml.etree.ElementTree as ET

NAMES = ('generisanje', 'obrada-prompta', 'ttft', 'vram-govor', 'raniji-testovi', 'pregled')
COLORS = ('#ed5265', '#39a9ff')
BG, FG, MUTED, GRID, ACCENT = '#081321', '#f3f7fc', '#b8c9dc', '#34465c', '#7ed0ff'
# A.1: mean and individual measurements, in tok/s; published rounding.
GEN = ((32.456, 44.591), ((32.157, 32.215, 31.717, 32.734, 32.961, 32.953), (43.654, 45.469, 44.649)), 50, 10, '37.4')
P2 = ((394.650, 504.450), ((390.224, 389.135, 387.327, 400.151, 400.572, 400.490), (501.806, 502.936, 508.608)), 600, 6, '27.8')
# A.2: median (s), min/max (s), repeated medians converted to ms.
TTFT = (7.265, 5.519)
TTFT_RANGES = ((7.248, 7.334), (5.507, 5.540))
TTFT_REPEAT_MS = ((120, 75), (262, 178))
TTFT_CHANGE = '24.0'
# A.3: recording duration (s), minimum free VRAM (MiB), stable baseline and stop threshold.
RECORDINGS = (15.744, 24.085, 32.853)
VRAM_MIN = ((936, 1442), (904, 1410), (808, 1314))
VRAM_BASE = (1096, 1602)
VRAM_DELTA = 506
VRAM_STOP = 500
# A.4: errors per 100 whitespace-separated units, counts, evaluated answers,
# simulated tool selection and valid calls. These are descriptive AI ratings.
ERR_RATE = (1.173, 0.941)
ERR_COUNT = (50, 42)
ANSWERS = 70
SELECT = (36, 39)
SELECT_N = 48
VALID = (24, 27)
VALID_N = 36
TITLES = {
    'sr': ('Brzina generisanja', 'Obrada prompta bez keša', 'Vreme do prvog vidljivog fragmenta (TTFT)', 'Najmanje slobodnog VRAM-a tokom STT-a', 'Raniji testovi jezika i simuliranih alata', 'Gemma 4 26B: llama.cpp naspram Ollame'),
    'en': ('Generation speed', 'Uncached prompt processing', 'Time to first visible fragment (TTFT)', 'Minimum free VRAM during STT', 'Earlier language and simulated tool tests', 'Gemma 4 26B: llama.cpp vs Ollama'),
}


def num(x):
    """SVG numbers, matching the original integer/short float serialization."""
    if isinstance(x, float) and x.is_integer():
        return str(int(x))
    return str(x)


def chart(i, lang):
    sr = lang == 'sr'
    def t(a, b): return a if sr else b
    def fmt(n, d=3): return f'{n:.{d}f}'.replace('.', t(',', '.'))
    def dec(s): return str(s).replace('.', t(',', '.'))
    def esc(s): return escape(str(s), quote=False)
    a = []
    def add(s): a.append(s)
    def txt(x, y, s, size=21, color=FG, anchor='start', bold=False):
        weight = ' font-weight="bold"' if bold else ''
        add(f'<text x="{num(x)}" y="{num(y)}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{weight}>{esc(s)}</text>')
    def rect(x, y, w, h, c, opacity=1):
        add(f'<rect x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{num(h)}" fill="{c}" opacity="{num(opacity)}"/>')
    def line(x, y, x2, y2, c=GRID, w=1, dash=''):
        d = f'stroke-dasharray="{dash}"' if dash else ''
        add(f'<line x1="{num(x)}" y1="{num(y)}" x2="{num(x2)}" y2="{num(y2)}" stroke="{c}" stroke-width="{w}" {d}/>')
    def bar(x, y, w, h, j): rect(x, y, w, h, COLORS[j], .78)
    def legend():
        rect(800,148,18,18,COLORS[0]); txt(826,164,'Ollama',18)
        rect(935,148,18,18,COLORS[1]); txt(961,164,'llama.cpp',18)
    def grid(x,w,bottom,top,maximum,steps):
        for j in range(steps+1):
            n=maximum*j/steps; y=bottom-(bottom-top)*j/steps
            line(x,y,x+w,y,GRID,2 if j==0 else 1)
            txt(x-12,y+6,fmt(n,0 if n.is_integer() else 1),17,MUTED,'end')
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675" role="img"><title>{esc(TITLES[lang][i])}</title>')
    rect(0,0,1200,675,BG); rect(0,0,600,5,COLORS[0]); rect(600,0,600,5,COLORS[1])
    add('<g font-family="DejaVu Sans, sans-serif">')
    txt(48,53,'Gemma 4 26B MoE · RTX 3060 Ti 8 GB',32,FG,'start',True)
    txt(48,91,TITLES[lang][i],29,FG,'start',True)
    txt(48,125,t('Q4_K_M · kontekst 16.384 · Ollama 0.34.4 (69% CPU / 31% GPU) · llama.cpp b13024','Q4_K_M · context 16,384 · Ollama 0.34.4 (69% CPU / 31% GPU) · llama.cpp b13024'),21,MUTED)
    if i < 2:
        means, points, maximum, steps, change = GEN if i==0 else P2
        txt(48,165,t('tok/s · 400 izlaznih tokena','tok/s · 400 output tokens') if i==0 else t('tok/s · 2813 tokena bez keša','tok/s · 2813 uncached tokens'),20,MUTED)
        grid(105,1030,510,205,maximum,steps)
        for j in range(2):
            cx=865 if j else 365; ww=330 if j else 420
            y=510-means[j]/maximum*305
            bar(cx-ww/2,y,ww,510-y,j); txt(cx,y-20,fmt(means[j]),32,FG,'middle',True)
            for k,n in enumerate(points[j]):
                xx=cx-ww/2+(k+.5)*ww/len(points[j]); yy=510-n/maximum*305
                add(f'<circle cx="{num(xx)}" cy="{num(yy)}" r="7" fill="#fff" stroke="#081321" stroke-width="2"/>')
                # Reviewed correction: alternating rows for the six Ollama labels.
                label_y=yy+29
                if j==0 and k%2: label_y+=29
                txt(xx,label_y,fmt(n),17,FG,'middle',True)
            txt(cx,550,'llama.cpp' if j else 'Ollama',26,FG,'middle',True)
        txt(865,178,'+'+dec(change)+'%',29,ACCENT,'middle',True)
        txt(48,590,t('● Pojedinačna merenja · Stubovi: prosek','● Individual measurements · Bars: mean'),19,MUTED)
        txt(48,618,t('Nalaz važi samo za dokumentovano opterećenje i ovaj hardver.','Result applies only to the documented workload and this hardware.'),19,MUTED)
    elif i==2:
        legend()
        txt(95,195,t('A · Dugi prompt bez keša (s)','A · Uncached long prompt (s)'),22,FG,'start',True)
        txt(650,195,t('B · Ponovljeni upiti (ms)','B · Repeated prompts (ms)'),22,FG,'start',True)
        grid(100,455,505,240,8,4); grid(655,480,505,240,300,3)
        for j,v in enumerate(TTFT):
            x=155+j*200; y=505-v/8*265
            bar(x,y,125,505-y,j); txt(x+62,y-12,fmt(v),23,FG,'middle',True)
            txt(x+62,535,'llama.cpp' if j else 'Ollama',18,FG,'middle')
            txt(x+62,559,'–'.join(fmt(n) for n in TTFT_RANGES[j]),17,MUTED,'middle')
        txt(330,224,t('oko '+dec(TTFT_CHANGE)+'% kraće','about '+TTFT_CHANGE+'% lower'),23,ACCENT,'middle',True)
        for k,pair in enumerate(TTFT_REPEAT_MS):
            for j,v in enumerate(pair):
                x=710+k*220+j*75; y=505-v/300*265
                bar(x,y,62,505-y,j); txt(x+31,y-10,v,21,FG,'middle',True)
        txt(778,535,t('Dugi','Long'),20,FG,'middle'); txt(998,535,t('Kratki','Short'),20,FG,'middle')
        txt(48,592,t('Stubovi: medijane · Kratki prvi zahtev i P1 izostavljeni zbog različitog keša.','Bars: medians · First short request and P1 omitted due to unequal cache hits.'),19,MUTED)
        txt(48,618,t('Dokumentovano opterećenje; TTFT nije ukupna glasovna latencija.','Documented workload; TTFT is not total voice latency.'),19,MUTED)
    elif i==3:
        txt(48,157,t(f'Konstantna razlika od {VRAM_DELTA} MiB je veća rezerva memorije, ne bolja obrada govora',f'A constant {VRAM_DELTA} MiB difference is memory headroom, not better speech recognition'),20,MUTED)
        txt(48,185,t(f'Stabilno stanje: {VRAM_BASE[0]} naspram {VRAM_BASE[1]} MiB · sekvencijalni STT',f'Stable state: {VRAM_BASE[0]} vs {VRAM_BASE[1]} MiB · sequential STT'),20,MUTED)
        grid(105,1030,510,220,1800,6)
        for k,p in enumerate(VRAM_MIN):
            for j,v in enumerate(p):
                x=225+k*310+j*90; y=510-v/1800*290
                bar(x,y,82,510-y,j); txt(x+41,y-10,v,22,FG,'middle',True)
        for k,v in enumerate(RECORDINGS): txt(311+k*310,550,fmt(v)+' s',22,FG,'middle',True)
        y=510-VRAM_STOP/1800*290
        line(105,y,1135,y,FG,2,'8 6'); txt(1133,y-7,t(f'{VRAM_STOP} MiB · sigurnosni prag',f'{VRAM_STOP} MiB · safety threshold'),17,FG,'end')
        rect(48,574,18,18,COLORS[0]); txt(76,590,'Ollama',19)
        rect(205,574,18,18,COLORS[1]); txt(233,590,'llama.cpp',19)
        txt(48,619,t('Isti snimci, model učitan; STT i LLM nisu izvršavani istovremeno.','Same recordings, model loaded; STT and LLM inference were not simultaneous.'),19,MUTED)
    elif i==4:
        legend()
        groups=(ERR_RATE,SELECT,VALID); maxima=(1.5,SELECT_N,VALID_N)
        for k in range(3):
            x=70+k*380
            txt(x+160,215,(t('Greške / 100 jedinica','Errors / 100 units'),t('Izbor alata','Tool selection'),t('Validni pozivi','Valid calls'))[k],21,FG,'middle',True)
            if k==0: txt(x+160,241,t('niže je bolje','lower is better'),18,MUTED,'middle')
            for j in range(2):
                v=groups[k][j]; y=460-v/maxima[k]*200
                bar(x+60+j*105,y,90,460-y,j)
                txt(x+105+j*105,y-12,fmt(v) if k==0 else f'{v}/{maxima[k]}',24,FG,'middle',True)
            line(x+30,460,x+300,460,GRID,2)
            if k==0: txt(x+160,495,t(f'{ERR_COUNT[0]} / {ERR_COUNT[1]} greške · po {ANSWERS} odgovora',f'{ERR_COUNT[0]} / {ERR_COUNT[1]} errors · {ANSWERS} answers each'),17,MUTED,'middle')
        txt(48,554,t('AI ocena (Claude), nije nezavisna ni potpuno slepa.','AI rating (Claude), not independent or fully blind.'),23,FG,'start',True)
        txt(48,588,t('Razlike su opisne; statistička značajnost nije ustanovljena. Alati su simulirani.','Differences are descriptive; statistical significance not established. Simulated tools.'),21,MUTED)
        txt(48,618,t('Ranije faze; ne nužno identična kompletna konfiguracija E2.','Earlier phases; not necessarily the identical complete E2 configuration.'),19,MUTED)
    else:
        rows=((t('Generisanje (tok/s)','Generation (tok/s)'),*GEN[0],'+'+GEN[4]+'%'),(t('Obrada 2813 tokena (tok/s)','2813-token processing (tok/s)'),*P2[0],'+'+P2[4]+'%'),(t('TTFT dugog prompta (s)','Long-prompt TTFT (s)'),*TTFT,t('oko '+dec(TTFT_CHANGE)+'% kraće','about '+TTFT_CHANGE+'% lower')))
        txt(510,178,'Ollama',23,COLORS[0],'middle',True); txt(755,178,'llama.cpp',23,COLORS[1],'middle',True)
        for k,r in enumerate(rows):
            y=250+k*105; line(48,y+30,1152,y+30); txt(48,y,r[0],23)
            txt(510,y,fmt(r[1]),32,COLORS[0],'middle',True); txt(755,y,fmt(r[2]),32,COLORS[1],'middle',True)
            txt(1040,y,dec(r[3]),25,ACCENT,'middle',True)
        txt(48,562,t('Ograničenja: jedan hardver, dokumentovano opterećenje;','Limitations: one hardware setup, documented workload;'),22,MUTED)
        txt(48,595,t('dalja integraciona provera potrebna. Nacrt.','further integration testing required. Draft.'),22,MUTED)
    txt(48,649,t('Izvor: M.I.K.A. Research, Studija 003 — github.com/milano011/M.I.K.A.---Research','Source: M.I.K.A. Research, Study 003 — github.com/milano011/M.I.K.A.---Research'),17,MUTED)
    add('</g></svg>')
    return '\n'.join(a)


def render_native(svg, png):
    """Use the same librsvg/Cairo renderer when rsvg-convert CLI is unavailable."""
    import ctypes as C
    import ctypes.util
    p, i, d, s = C.c_void_p, C.c_int, C.c_double, C.c_char_p
    rsvg=C.CDLL(ctypes.util.find_library('rsvg-2'))
    cairo=C.CDLL(ctypes.util.find_library('cairo'))
    gobject=C.CDLL(ctypes.util.find_library('gobject-2.0'))
    class Rectangle(C.Structure):
        _fields_=[('x',d),('y',d),('width',d),('height',d)]
    def bind(lib,name,ret,args):
        f=getattr(lib,name); f.restype=ret; f.argtypes=args; return f
    new=bind(rsvg,'rsvg_handle_new_from_file',p,[s,C.POINTER(p)])
    render=bind(rsvg,'rsvg_handle_render_document',i,[p,p,C.POINTER(Rectangle),C.POINTER(p)])
    surface=bind(cairo,'cairo_image_surface_create',p,[i,i,i])
    create=bind(cairo,'cairo_create',p,[p])
    write=bind(cairo,'cairo_surface_write_to_png',i,[p,s])
    destroy=bind(cairo,'cairo_destroy',None,[p]); destroy_surface=bind(cairo,'cairo_surface_destroy',None,[p])
    unref=bind(gobject,'g_object_unref',None,[p])
    err=p(); handle=new(str(svg).encode(),C.byref(err))
    if not handle: raise RuntimeError(f'librsvg could not open {svg.name}')
    surf=surface(0,1200,675); ctx=create(surf)
    try:
        if not render(handle,ctx,C.byref(Rectangle(0,0,1200,675)),C.byref(err)):
            raise RuntimeError(f'librsvg could not render {svg.name}')
        if write(surf,str(png).encode()) != 0: raise RuntimeError(f'Cairo could not write {png.name}')
    finally:
        destroy(ctx); destroy_surface(surf); unref(handle)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1],help='Output directory (default: assets/)')
    parser.add_argument('--png',action='store_true',help='Also export PNGs using rsvg-convert, or native librsvg/Cairo if unavailable')
    parser.add_argument('--check',action='store_true',help='Compare existing SVGs byte-for-byte without writing them')
    args=parser.parse_args()
    if args.check and args.png: parser.error('--check and --png are mutually exclusive')
    if not args.check: args.output.mkdir(parents=True,exist_ok=True)
    renderer=shutil.which('rsvg-convert') if args.png else None
    if args.png: print('PNG renderer:',renderer or 'native librsvg/Cairo (rsvg-convert CLI not installed)')
    for lang in ('sr','en'):
        for i,name in enumerate(NAMES):
            path=args.output/f'study-003-{name}.{lang}.svg'
            raw=chart(i,lang).encode('utf-8'); root=ET.fromstring(raw)
            assert root.attrib['width']=='1200' and root.attrib['height']=='675'
            if args.check:
                if path.read_bytes()!=raw: raise SystemExit(f'SVG mismatch: {path.name}')
            else: path.write_bytes(raw)
            if args.png:
                png=path.with_suffix('.png')
                if renderer: subprocess.run([renderer,'-w','1200','-h','675','-o',str(png),str(path)],check=True)
                else: render_native(path,png)
                head=png.read_bytes()[:24]
                assert head[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',head[16:24])==(1200,675)
            print(('MATCH ' if args.check else 'OK ')+path.name)


if __name__=='__main__':
    main()
