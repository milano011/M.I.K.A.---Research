# Studija 004 — Izbor pokretača za Gemma 4 26B na RTX 3060 Ti 8 GB

Eksperimenti: 9. decembar 2026.  
Status: objavljeno; deo o testovima sa Home Assistantom biće dodat u dopuni.

[English](README.en.md)

## Sažetak
Isti dan, isti model i ista kartica: stara Ollama 31,6 tok/s, nova Ollama bez podešavanja 32,3, nova Ollama podešena 45,3, llama.cpp 47,4. Sama nadogradnja Ollame nije znatno ubrzala model. Dodatna podešavanja približila su brzinu novog izdanja pokretaču llama.cpp. Rezultati važe za dokumentovanu konfiguraciju na kartici sa 8 GB VRAM-a.

![Generisanje, medijane, isti dan: Ollama 0.34.4 31,56; Ollama 0.40.21 bez podešavanja 32,25; Ollama 0.40.21 podešena 45,26; llama.cpp 47,39 tok/s.](../../assets/study-004-pregled.sr.svg)

## Metod
9. decembar 2026; Gemma 4 26B MoE Q4_K_M, ctx 16384. A: Ollama 0.34.4; B: llama.cpp b13024 (2ed8d0971); C/D/V: Ollama 0.40.21 (runner 1.1.0-dev, 59b716523). Izvor: [paket v2](../../data/004-005/paket-v2/) i [revizija](../../reviews/004-005-paket-v2-provera-Claude.md). TG: generisanje; PP: obrada prompta. Validne namenske grupe, bez označenih prvih zahteva; PP bez keširanog prompta. TG sa keširanim ulazom nije merilo PP. Nepoznato zagrevanje nije dokaz toplog stanja. Medijana i min–max, n=3 po metrici.

## Polazno poređenje — faza 1, r1
| Varijanta | TG tok/s | PP tok/s |
|---|---:|---:|
| A | 31,56 (31,45–31,63) | 387,85 (387,69–390,11) |
| B | 47,35 (47,28–47,47) | 504,74 (504,10–507,96) |
| C0 | 32,25 (32,18–32,26) | 396,71 (395,23–399,10) |

## Dopunsko poređenje — faza 2b, Studija 005
| Varijanta | TG tok/s | PP tok/s |
|---|---:|---:|
| A | 31,56 (31,55–31,62) | 396,26 (388,76–397,68) |
| B | 47,39 (47,07–47,39) | 504,17 (502,49–507,91) |
| D3 | 45,26 (45,18–45,54) | 499,72 (494,07–502,34) |

D3 dostiže 95,5% TG reference B. Različiti keševi eksperata i položaj projektora sprečavaju čisto poređenje pokretača. Studija 003 poredi konkretne konfiguracije, ne univerzalnu prednost pokretača. Novi rezultati pokazuju da podešavanja mogu objasniti veliki deo razlike; pojedinačni doprinosi nisu izolovani.

## VRAM uz Whisper
Faza 2b, stt-2, govor 32,9 s: A 796 MiB, B 1314 MiB, D3 1546 MiB minimalno slobodno. Sve tri prelaze prag 500 MiB u tom merenju.

## Funkcionalni rezultati
U toku: ocena testova sa Home Assistantom biće dodata u dopuni studije.

## Ograničenja i reprodukcija
Jedna mašina, jedan model, malo ponavljanja; nema dokaza dugoročne produkcijske stabilnosti. Ne mešati različite dane i hladne zahteve. Nezavisni GGUF SHA256 i digest A čekaju proveru.
