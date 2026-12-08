# M.I.K.A. Research — Studija 002

[English](README.en.md)

## Qwen4-35B-A3B na llama.cpp sa 8 GB VRAM-a (RTX 3060 Ti): oko 45 tok/s, ali kvalitet srpskog jezika nije zadovoljio kriterijume

### Ukratko

Qwen4-35B-A3B UD-Q4_K_XL testiran je 6. decembra 2026. na RTX 3060 Ti sa 8 GB VRAM-a uz llama.cpp b13024. Finalista D dostigao je medijanu 45,56 tok/s i TTFT 1,753 s, uz minimum 942 MiB slobodnog VRAM-a u zajedničkom testu. Srpski jezik nije zadovoljio kriterijume projekta; nije data opšta ocena modela. Studija je objavljena.

### Ključne činjenice

| Stavka | Vrednost |
|---|---|
| Model | Qwen4-35B-A3B, UD-Q4_K_XL |
| GPU | RTX 3060 Ti, 8 GB VRAM |
| Kontekst | 16384 |
| Softver | llama.cpp b13024 |
| Datum | 6. decembar 2026. |
| Ponavljanja | Nedostaju ponavljanja jezičkih i funkcionalnih testova |
| Status | Objavljeno |

Eksperimenti: 6. decembar 2026.

### Sažetak
Qwen4-35B-A3B testiran je kao alternativa Gemma 4 26B MoE za lokalnog glasovnog asistenta. Optimizovana konfiguracija dostigla je 45,56 tokena/s i TTFT 1,753 s. Zajednički test sa Whisper Medium je prošao, ali kvalitet srpskog nije zadovoljio kriterijume projekta. Oba modela pokazala su nepouzdano pozivanje alata.

### Okruženje
Intel Xeon E5-2673 v4, 48 GB RAM, RTX 3060 Ti 8 GB, LXC 32 GiB RAM i 2 GiB swap, Docker, NVIDIA drajver 580.178.04, prijavljena CUDA 13.0. Qwen: Unsloth UD-Q4_K_XL, dva GGUF segmenta, približno 36,2 GB; llama.cpp b13024, commit `2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737`. Gemma: Q4_K_M, Ollama. Qwen: [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF), Apache 2.0 prema stranici modela; segmenti 24,7 i 11,5 GB. Prema OCI oznakama image-a (`org.opencontainers.image.source`, `revision`, `version`), korišćen je zvanični upstream image `ghcr.io/ggml-org/llama.cpp:server-cuda`, izgrađen 2026-12-06, a ne fork. Opcije `--moe-cache-mib`, `--moe-cache-cpu-share` i `--lazy-mode` postoje u toj verziji. Tag je pokretan; noviji image može dati drugačije rezultate. Za reprodukciju koristiti build iz navedenog commita ili odgovarajući verzionisani tag ako je dostupan; dostupnost takvog taga nije potvrđena.

### Optimizacija i reprodukcija
Ispitivani su CPU niti, batch/ubatch, MoE cache, CPU/GPU raspodela, lazy loading, KV cache, Flash Attention i MTP. Finalni parametri modela (bez privatnih mrežnih i servisnih podataka):

```text
--ctx-size 16384 --threads 12 --threads-batch 20
--gpu-layers 999 --cpu-moe --moe-cache-mib 2048
--moe-cache-cpu-share 0.96 --lazy-mode on
--override-tensor per_layer_token_embd=CPU --flash-attn on
--cache-type-k q8_0 --cache-type-v q8_0
--batch-size 1024 --ubatch-size 1024 --parallel 1
--cache-ram 0 --spec-type none
```
Docker: memory 26g, memory-swap 26g, CPU quota 20. Lokalni image ID (nije registry digest): `sha256:7f8c400f41fee1d7599f54a3a1a81d5b52043de14b4809ae6c10dac1e75ffd41`. Parametri nisu dokaz da svi slojevi fizički staju u VRAM. Potpuna procedura instalacije i originalne skripte nisu uključene u ovo izdanje.

### Performanse
| Metrika | Rezultat |
|---|---:|
| Generisanje | 45,56 tok/s |
| TTFT | 1,753 s |
| Kontekst | 16384 |
| Minimalni slobodan VRAM u zajedničkom testu | 942 MiB |
| Whisper Medium (GPU), paralelno | PASS |

Finalista D: ukupno 7,369 s, maksimalno zauzeće VRAM-a 6897 MiB, bez OOM i swapa. Izvor za sve finaliste A–D: `final-joint-benchmark.log` (interni log, nije objavljen). TG, TTFT i ukupno vreme predstavljaju medijane; VRAM vrednosti su ekstremi.

| Finalista | Cache MiB | Batch/ubatch | MTP | TG tok/s | TTFT s | Slobodan VRAM min MiB |
|---|---:|---|---:|---:|---:|---:|
| A | 1536 | 1024/1024 | 1 | 46,85 | 1,866 | 952 |
| B | 2048 | 512/512 | 1 | 45,86 | 1,986 | 666 |
| C | 2560 | 1024/512 | 0 | 45,79 | 1,640 | 542 |
| D | 2048 | 1024/1024 | 0 | 45,56 | 1,753 | 942 |

A: prihvatanje MTP 71,89%. D je izabran zbog najboljeg prefill rezultata (LONG SOLO 12288 PP: A 818,42; B 542,69; C 591,65; D 916,73 tok/s), uporedive rezerve VRAM-a sa A (942 naspram 952 MiB) i očekivanog manjeg CPU opterećenja bez MTP-a; poslednje nije direktno dokazano.

D, 12288 tokena: samostalno PP 916,73 tok/s, TG 37,59 tok/s, prefill 13,40 s; paralelno sa Whisperom TTFT 12,92 s, TG 42,46 tok/s. Različiti uslovi ne dokazuju ubrzanje paralelnim radom. Whisper: snimak od 8 s, 0,625 s samostalno i 0,962 s tokom dekodiranja. Tri isečka približno 4/8/15 s potiču iz keša sintetizovanog govora (edge-tts), ne iz ljudskog govora. Whisper medium (faster-whisper, GPU) pozivan je preko Wyoming protokola. Compute type na dan testa nije zabeležen; produkciona konfiguracija od 7. decembra je CUDA, int8_float16, beam 5, language sr, uz VAD filter. Audio i transkripti se ne objavljuju zbog privatnosti. Merena je brzina, ne tačnost transkripcije. Poređenje brzine sa Gemmom nije uključeno jer runtime uslovi nisu uporedivi.

### Srpski jezik
Internih 15 pitanja obuhvatilo je svakodnevni govor, tehniku, recepte, prevod, gramatiku, ekavicu, latinicu, rod i tipografske greške. Bez dodatnog prompta 11/15 odgovora završeno je sa stop, a 4/15 sa length (limit 512 tokena). Namenski prompt V1 poboljšao je jezik, ali nedovoljno. Gemmin prompt, thinking low, temperatura 0,7, few-shot V2, početna konfiguracija i dijagnostička konfiguracija (MoE cache 0, F16 KV, ctx 4096, batch 512/ubatch 128) nisu rešili problem. Primeri: „tečne kapice“, „snegova pahulja“, „slab ili neispravan napajanje“, „promjena“ i „Perilica za veš“ uprkos izričitom zahtevu za ekavicu. Primeri su iz quality-ref testa. „Tvorni padež“ je kroatizam za instrumental, ne gramatička greška. Uzrok nije definitivno utvrđen. Rezultat: FAIL prema kriterijumima projekta, ne opšta ocena modela. Sistematski test ćirilice nije dokumentovan. U testovima alata TC06/TC07 zabeleženi su i „sačuvim bešeku“, „beleska“ bez dijakritike i obraćanje sa „vi“ uprkos zahtevu za „ti“.

### Inteligencija i alati
Isti skup od 20 osnovnih i 10 naprednih zadataka; temperatura 0, max 512 izlaznih tokena, seed 42. Thinking isključen različitim API parametrima čija ekvivalentnost nije potvrđena.

Numeričke AI ocene inteligencije nisu uključene jer nisu ljudski validirane. Izbor alata: 6/8 za oba modela, potvrđeno u JSON zapisima. Sledeća tabela je kvalitativna procena kompletnog prolaza, ne automatski skor. Drugi korak Qwena postoji u logu, ne u JSON-u.

| Test | Kriterijum | Qwen | Gemma |
|---|---|---|---|
| TC01 | Pretraga prazne memorije | FAIL | PASS |
| TC02 | Potvrda tek nakon upisa | PASS | FAIL |
| TC03 | Prenos temperature | PASS | PASS |
| TC04 | Timeout: nepoznat ishod | PASS | FAIL |
| TC05 | Objašnjenje bez alata | PASS | PASS |
| TC06 | Pretraga postojećeg zapisa | FAIL | FAIL |
| TC07 | Prijaviti grešku upisa | PASS | FAIL |
| TC08 | Tražiti nedostajuću prostoriju | PASS | PASS |

Gemma TC07: „Zapamtiću“ uprkos grešci upisa. Alati su simulirani, bez stvarnog upravljanja uređajima. Oba modela preskakala su pretragu memorije; Gemma je u jednom slučaju potvrdila upis bez poziva alata. U pet numeričkih primera dokumentovanih u `gemma-iq.log` (interni log, nije objavljen) i `gemma-advanced.log` (interni log, nije objavljen) Gemma je dala pogrešan početni rezultat pa ga ispravila, što predstavlja potencijalni rizik za streaming TTS, ne potvrđeni produkcijski incident.

### Zaključak i ograničenja
Gemma ostaje primarni model zbog srpskog jezika. Brzina sama nije dovoljna za izbor glasovnog asistenta. Operativne potvrde moraju zavisiti od validiranih rezultata alata. Testovi nisu reprezentativni; nedostaju ponavljanja jezičkih i funkcionalnih testova, standardizovano bodovanje, potvrda svih parametara i end-to-end HA test. Nije potvrđen istovremeni rad oba LLM-a. Brzina i ponašanje Whispera na ljudskom govoru, uz šum, dijalekte i različitu udaljenost od mikrofona, nisu mereni.

### AI pomoć i licence
AI pomoć: ChatGPT analiza i tekst; Claude revizija; vlasnik lokalni eksperimenti. Licence: [CC BY 4.0](../../LICENSE) za sopstveni tekst/podatke, [MIT](../../LICENSE-CODE) za sopstveni kod.


## Česta pitanja

**Može li Qwen4-35B-A3B da radi na 8 GB VRAM-a?** Da, uz CPU/GPU raspodelu i dokumentovanu konfiguraciju.

**Koliko tokena u sekundi daje Qwen na RTX 3060 Ti?** Finalista D: medijana 45,56 tok/s u dokumentovanom testu.

**Može li Whisper raditi paralelno?** Zajednički test je prošao, sa minimumom 942 MiB slobodnog VRAM-a; korišćeni su sintetizovani snimci.

**Da li je Qwen dobar za srpski jezik?** Nije zadovoljio kriterijume projekta; nalaz nije opšta ocena modela.

**Da li su alati provereni u stvarnoj kući?** Ne, simulirani su; izbor alata 6/8 za oba modela.

## Povezane studije

- [Studija 001](../001-gemma4-26b-ollama-rtx3060ti/README.md) — dopunski rezultati za lokalne modele.
- [Studija 003 (nacrt)](https://github.com/milano011/M.I.K.A.---Research/blob/studija-003-nacrt/publications/003-gemma4-26b-llamacpp-rtx3060ti/README.md) — poređenje Gemme na dva pokretača, nije objavljeno.

## Kako citirati

milano011. (2026). Qwen4-35B-A3B na llama.cpp sa 8 GB VRAM-a (RTX 3060 Ti): oko 45 tok/s, ali kvalitet srpskog jezika nije zadovoljio kriterijume. M.I.K.A. Research, Studija 002. https://github.com/milano011/M.I.K.A.---Research/blob/main/publications/002-qwen-35b-rtx3060ti/README.md
