#!/usr/bin/env python3
"""Study 004 overview chart (SR/EN), same visual design as Study 003.

Data: data/004-005/paket-v2 (medians of 3 runs, TG tok/s, 400 output tokens,
cached prompt). A, D3 and B from Study 005 phase 2b; C0 from phase 1; same day.
PNG export uses rsvg-convert, as for Study 003.
"""
from pathlib import Path
from html import escape
import subprocess

OUT = Path(__file__).resolve().parent.parent
BG, RED, BLUE, TXT, SUB, GRID, ACC = "#081321", "#ed5265", "#39a9ff", "#f3f7fc", "#b8c9dc", "#34465c", "#7ed0ff"

BARS = [  # (value, color, opacity, sr_label, en_label)
    (31.56, RED, 0.55, ("Ollama 0.34.4", "stara"), ("Ollama 0.34.4", "old")),
    (32.25, RED, 0.55, ("Ollama 0.40.21", "bez podešavanja"), ("Ollama 0.40.21", "default")),
    (45.26, RED, 0.85, ("Ollama 0.40.21", "podešena"), ("Ollama 0.40.21", "tuned")),
    (47.39, BLUE, 0.85, ("llama.cpp", "b13024"), ("llama.cpp", "b13024")),
]
T = {
    "sr": dict(title="Isti dan, isti model", sub="Q4_K_M · kontekst 16.384 · generisanje, tok/s · 400 izlaznih tokena",
               note1="Stubovi: medijana 3 merenja, merenja istog dana.",
               note2="Rezultat važi za dokumentovanu konfiguraciju i ovaj hardver.",
               src="Izvor: M.I.K.A. Research, Studija 004 — github.com/milano011/M.I.K.A.---Research", dec=","),
    "en": dict(title="Same day, same model", sub="Q4_K_M · context 16,384 · generation, tok/s · 400 output tokens",
               note1="Bars: median of 3 runs, all measured on the same day.",
               note2="Result applies only to the documented configuration and this hardware.",
               src="Source: M.I.K.A. Research, Study 004 — github.com/milano011/M.I.K.A.---Research", dec="."),
}

def t(x, y, s, size, fill=TXT, anchor="start", bold=False):
    b = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{b}>{escape(s)}</text>'

def svg(lang):
    L = T[lang]; base, ppu = 510, 6.1
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675" role="img">'
         f'<title>{escape(L["title"])}</title>',
         f'<rect x="0" y="0" width="1200" height="675" fill="{BG}" opacity="1"/>',
         f'<rect x="0" y="0" width="600" height="5" fill="{RED}" opacity="1"/>',
         f'<rect x="600" y="0" width="600" height="5" fill="{BLUE}" opacity="1"/>',
         '<g font-family="DejaVu Sans, sans-serif">',
         t(48, 53, "Gemma 4 26B MoE · RTX 3060 Ti 8 GB", 32, bold=True),
         t(48, 91, L["title"], 29, bold=True), t(48, 125, L["sub"], 21, SUB)]
    for v in range(0, 55, 5):
        y = base - v * ppu
        o.append(f'<line x1="105" y1="{y}" x2="1135" y2="{y}" stroke="{GRID}" stroke-width="{2 if v == 0 else 1}" />')
        o.append(t(93, y + 6, str(v), 17, SUB, "end"))
    w, gap, x0 = 200, 52, 155
    for i, (v, c, op, sr, en) in enumerate(BARS):
        x = x0 + i * (w + gap); h = v * ppu; cx = x + w / 2
        lab = sr if lang == "sr" else en
        o.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{c}" opacity="{op}"/>')
        o.append(t(cx, base - h - 18, f"{v:.2f}".replace(".", L["dec"]), 32, anchor="middle", bold=True))
        o.append(t(cx, 545, lab[0], 22, anchor="middle", bold=True))
        o.append(t(cx, 572, lab[1], 19, SUB, "middle"))
    o += [t(48, 610, L["note1"], 19, SUB), t(48, 634, L["note2"], 19, SUB), t(48, 660, L["src"], 17, SUB), "</g></svg>"]
    return "\n".join(o)

if __name__ == "__main__":
    for lang in ("sr", "en"):
        p = OUT / f"study-004-pregled.{lang}.svg"
        p.write_text(svg(lang), encoding="utf-8")
        subprocess.run(["rsvg-convert", "-w", "1200", "-h", "675", str(p), "-o", str(p.with_suffix(".png"))], check=True)
