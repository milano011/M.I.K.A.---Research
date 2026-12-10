# Studija 005 — Gemma 4 26B na Ollami 0.40.21 sa 8 GB VRAM-a

Eksperimenti: 9. decembar 2026.  
Status: objavljeno; deo o testovima sa Home Assistantom biće dodat u dopuni.

[English](README.en.md)

## Sažetak
Podešavanjem Ollame model može brže da generiše tekst na kartici sa 8 GB VRAM-a. Trajni CUDA keš skraćuje pokretanje servera posle ponovnog pravljenja kontejnera sa oko 122 na oko 21 s. Mapiranje modela u memoriju smanjuje vršnu potrošnju RAM-a u dokumentovanom testu.

## Metod
9. decembar 2026; RTX 3060 Ti 8 GB, Gemma 4 26B MoE Q4_K_M, ctx 16384. A: Ollama 0.34.4; B: llama.cpp b13024 (2ed8d0971); C/D/V: Ollama 0.40.21 (runner 1.1.0-dev, 59b716523). Izvor: [paket v2](../../data/004-005/paket-v2/) i [revizija](../../reviews/004-005-paket-v2-provera-Claude.md). Validne namenske TG/PP grupe, bez označenih prvih zahteva; PP bez keširanog prompta. TG sa keširanim ulazom nije merilo PP. Nepoznato zagrevanje nije dokaz toplog stanja. Medijana i min–max, n=3 po metrici u tabelama brzine.

## Optimizovane varijante
| Varijanta | TG tok/s | PP tok/s |
|---|---:|---:|
| C1 | 33,81 (33,75–33,84) | 525,06 (524,83–526,45) |
| C2 | 46,02 (45,67–46,05) | 515,08 (513,10–516,25) |
| C3 (draft) | 35,36 (34,82–35,47) | 515,47 (513,96–516,56) |

C3 uključuje MTP; nije deo poređenja bez drafta. C0–C1 menja više parametara odjednom.

## Redosled učitavanja
| Faza | Varijanta | TG tok/s | PP tok/s |
|---|---|---:|---:|
| 2, LLM prvi | B | 47,30 (46,97–47,30) | 505,09 (501,32–506,22) |
| 2 | D3 | 44,84 (44,77–45,16) | 505,52 (505,22–505,60) |
| 2b | A | 31,56 (31,55–31,62) | 396,26 (388,76–397,68) |
| 2b, Whisper prvi | B | 47,39 (47,07–47,39) | 504,17 (502,49–507,91) |
| 2b | D3 | 45,26 (45,18–45,54) | 499,72 (494,07–502,34) |

A je postojeća referenca. D3 keš eksperata 1280 MiB, share 0,96; B 1536 MiB. D3 uz govor 32,9 s: 1578 MiB (2) i 1546 MiB (2b), stt-2. Nije dokaz optimalnosti share vrednosti.

## Trajni CUDA JIT keš
| Metrika | J1 prazan | J2 popunjen |
|---|---:|---:|
| Od praznog zagrevanja do image cap (s) | 101,9 | 1,13 |
| Pokretanje servera (s) | 122,03 | 20,75 |
| Prvi zahtev ukupno (s) | 137,45 | 12,48 |
| TTFT (s) | 103,56 | 3,12 |
| TG (tok/s) | 11,80 | 42,74 |

startup.csv J1/J2 i runs.csv faza 2d. Prva metrika je razlika vremenskih oznaka, ne direktno logovano trajanje. Za server uzet prvi zapis. n=1 po stanju. W2/W4 sadrže prethodne događaje, nisu nezavisna ponavljanja.

## Ponovno učitavanje
Faza 3b: neusklađeno use_mmap pri učitavanju i HA zahtev sa num_ctx doveli su do ponovnog učitavanja D3 (Claudeova revizija). Efektivni argv posle reload-a nije sačuvan.

## mmap prema none
| Metrika | V2 none | V3 mmap |
|---|---:|---:|
| Vrh cgroup (GiB) | 22,49 | 14,07 |
| Vrh shmem (GiB) | 14,27 | 0,05 |
| PSI memory full avg10 max (%) | 4,96 | 0 |
| PP prvog zahteva (tok/s) | 415,55 | 323,91 |

memory.csv, 3c-repeat, maksimum po varijanti (cgroup peak kumulativan); runs.csv V2/V3-TG1-warm, uprkos nazivu prvi zahtev. Vrh RAM-a manji za 37,4%. Final V3: 17,00 GiB i PSI 3,40%; ne tvrditi odsustvo pritiska pri učitavanju. Sačuvani env (11 ključeva) razlikuje se samo u LLAMA_ARG_LOAD_MODE; nije kompletan env procesa.

Toplo generisanje (TG2 i TG3, keširan prompt, TTFT oko 0,3 s; TG1 je prvi zahtev posle učitavanja i nije uključen): V2 44,14 i 43,69 tok/s, V3 43,96 i 43,52 tok/s (n=2 po varijanti). Razlika je u granicama šuma. Oznaka `first_request_after_load=yes` za TG2/TG3 u paketu je greška klasifikacije (Claude, 9.12.2026).

## Konfiguracija
D3: q8_0 KV, flash attention, CPU MoE, 1280 MiB keša eksperata, share 0,96, lazy off, cache RAM 2048, projektor na CPU, trajni CUDA keš. V3 izostavlja LLAMA_ARG_LOAD_MODE. LLAMA_ARG važi za sve modele u instanci. Interni argv Ollame nije ručna konfiguracija.

## Funkcionalni rezultati
U toku: ocena testova sa Home Assistantom biće dodata u dopuni studije.

## Ograničenja
Jedna mašina, malo ponavljanja, nema testa pravog restarta servera. Nisu izolovani efekti KV keša ni optimalni share. Nezavisni GGUF SHA256 i digest A nedostaju. Funkcionalni i reprodukcioni odeljci čekaju dopunu.
