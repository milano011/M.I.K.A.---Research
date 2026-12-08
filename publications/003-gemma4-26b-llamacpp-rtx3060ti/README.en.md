# M.I.K.A. Research — Study 003

[Srpski](README.md)

## Gemma 4 26B on an 8 GB GPU: llama.cpp vs Ollama — generation speed, prompt processing and voice workload

Experiments: 7–8 December 2026.  
Status: draft for review, not formally published.

### At a glance

Gemma 4 26B Q4_K_M was tested on 7–8 December 2026 on an RTX 3060 Ti with 8 GB of VRAM (graphics memory), using Ollama 0.34.4 and llama.cpp b13024. Under the documented workload on this hardware, mean generation was 32.456 vs 44.591 tok/s and uncached 2813-token processing was 394.650 vs 504.450 tok/s. Home Assistant integration with llama.cpp remains open. This study is a draft.

![Mean generation 32.456 vs 44.591 tok/s (+37.4%), processing 394.650 vs 504.450 tok/s (+27.8%), TTFT 7.265 vs 5.519 s; documented workload and hardware.](../../assets/study-003-pregled.en.svg)

Configuration comparison, not a universal runtime advantage.

## Abstract

Two configurations of the same base model, Gemma 4 26B MoE, Q4_K_M, with a context of 16,384 tokens, were compared on an RTX 3060 Ti with 8 GB of VRAM. Under the documented workload, llama.cpp b13024 achieved an average generation speed of 44.59 tok/s, compared with 32.46 tok/s on Ollama 0.34.4 (+37.4%). For a 2,813-token prompt without cache hits, average processing speeds were 504.45 and 394.65 tok/s (+27.8%). Median time to the first visible response fragment for the same long prompt decreased from 7.265 to 5.519 s.

Both configurations completed the sequential speech recognition test on the same GPU, including a 32.853-second recording. llama.cpp left 506 MiB more free memory at the minimum of each step. This is a difference in the configurations' available memory, not evidence that Whisper handles long speech better with llama.cpp.

Earlier Serbian language and simulated tool tests did not establish a statistically demonstrated quality difference. The results justify further integration testing of llama.cpp but do not demonstrate its readiness to replace the production voice assistant.

Labels: **CONFIRMED** — result from the verified archive; **HYPOTHESIS** — possible interpretation, not demonstrated in isolation; **OPEN** — not measured or confirmed. Subsequent confirmation of production operation is separately identified as an owner's observation, not a benchmark.

## Key facts

| Item | Value |
|---|---|
| Model | Gemma 4 26B MoE, Q4_K_M |
| GPU | RTX 3060 Ti, 8 GB VRAM |
| Context | 16384 |
| Versions | Ollama 0.34.4; llama.cpp b13024 |
| Date | 7–8 December 2026 |
| TG/P2 repetitions | 6 Ollama, 3 llama.cpp |
| Status | Draft |

## Environment

| Component | Configuration |
|---|---|
| CPU | Intel Xeon E5-2673 v4 |
| RAM | 48 GB; LXC 32 GiB + 2 GiB swap |
| GPU | NVIDIA GeForce RTX 3060 Ti, 8 GB VRAM |
| Execution | Docker in Proxmox/LXC |
| Model | Gemma 4 26B MoE, Q4_K_M |
| Base GGUF | 17,074,419,072 bytes; the same blob of the official Ollama package `gemma4:26b` (SHA256 in the file name: `a8bdd07a…eede2`) is used by both runtimes |
| Driver | NVIDIA 580.178.04 |
| Context | 16384 tokens |
| Ollama | 0.34.4, 69% CPU / 31% GPU, draft 0 |
| llama.cpp | 1.1.1-dev, build 13024, commit `2ed8d0971` |
| STT | faster-whisper medium, CUDA, int8_float16, sr, beam 5, VAD |

Whisper was on the GPU; ComfyUI was not running. Two language models were not held in memory simultaneously. The comparison uses the base text GGUF; the llama.cpp configuration has no vision projector or speculative draft. Base model identity was checked against the blob filename and size, without rehashing the full GGUF. The same Mika system prompt (SHA256 `90f26f0183fa41f03c43238eef6a8dfcef755c28014165b2bfa079aee04dbb02`) was used for generation and P1; Ollama takes it from the Modelfile, llama.cpp receives it in the request. Both runtimes processed exactly 850 input tokens in the same request, which supports the match [P: the Modelfile-to-request comparison is stated in the preparation report and was not independently repeated]. P2 uses a neutral test text and the tool test a short test prompt. Exact texts are in Appendix A. Known sampling parameters: temperature 0.7, top_k 64, top_p 0.95. Full equivalence of other default parameters was not confirmed.

## A. Measurements

### 1. Generation and prompt processing — CONFIRMED

![Generation 32.456 vs 44.591 tok/s, +37.4% under the documented workload.](../../assets/study-003-generisanje.en.svg)

Generation, not total voice latency.


![2813 uncached tokens: 394.650 vs 504.450 tok/s, +27.8% under the documented workload.](../../assets/study-003-obrada-prompta.en.svg)

Uncached P2; result applies to this workload.


The Ollama reference comes from two T2 control cycles on 8 December 2026, with three repetitions each. The llama.cpp E2 candidate was measured in the final session on the same day, with three repetitions. Generation used the same text, with 850 input tokens and 400 output tokens; the first request had no cache hits, and the next two had 845 cached tokens. P2 uses the same texts with different identifiers at the beginning to avoid cache hits: 2,813 input tokens, no cache hits, four output tokens.

| Metric | Ollama — mean / median / range | llama.cpp — mean / median / range | Change in mean |
|---|---|---|---|
| Generation (tok/s) | 32.456 / 32.475 / 31.717–32.961 | 44.591 / 44.649 / 43.654–45.469 | +37.4% |
| P2 prompt processing (tok/s) | 394.650 / 395.187 / 387.327–400.572 | 504.450 / 502.936 / 501.806–508.608 | +27.8% |

Individual measurements, rounded to three decimal places:

| Test | Ollama (tok/s) | llama.cpp (tok/s) |
|---|---|---|
| Generation | 32.157 / 32.215 / 31.717 / 32.734 / 32.961 / 32.953 | 43.654 / 45.469 / 44.649 |
| P2 | 390.224 / 389.135 / 387.327 / 400.151 / 400.572 / 400.490 | 501.806 / 502.936 / 508.608 |

Percentages are calculated from unrounded means. Generation and input processing are considered separately. This is not a measurement of total voice response time. Runtime order was neither randomized nor alternated; repetition counts were unequal. The finding applies to the documented configurations and workload, not to all versions of Ollama and llama.cpp.

### 2. Time to first token (TTFT) — CONFIRMED

![TTFT medians 7.265 vs 5.519 s; repeated long 120 vs 75 ms, short 262 vs 178 ms; first short and P1 omitted due to cache.](../../assets/study-003-ttft.en.svg)

Median first visible fragment, not total response time.


In the final session, both runtimes were measured using streaming requests with the same texts. TTFT denotes the time from sending a request to the first visible text fragment. Each condition has three repetitions per runtime.

| Condition | Ollama — median (range), s | llama.cpp — median (range), s |
|---|---|---|
| Long prompt, 2,813 tokens, no cache hits | 7.265 (7.248–7.334) | 5.519 (5.507–5.540) |
| Repeated long prompt, 2,812 cached tokens | 0.120 (0.120–0.121) | 0.075 (0.073–0.078) |
| Short prompt, first request | 0.669 (0.657–0.690) | 2.399 (2.397–2.400) |
| Repeated short prompt | 0.262 (0.255–0.269) | 0.178 (0.170–0.186) |

For the long prompt without cache hits, median TTFT was approximately 24.0% lower. The repeated long prompt also shows a lower median with cache hits. Separately from the preceding non-streaming measurements, streaming processing of the long prompt without cache hits averaged 398.162 tok/s on Ollama and 510.089 tok/s on llama.cpp.

The 850-token short prompt is not a basis for concluding relative TTFT performance: on the first request, Ollama had 845 cached tokens, whereas llama.cpp had none. The 859-token P1 is also not comparable: Ollama processed 522 uncached tokens and llama.cpp processed 60. No speedup percentages are derived from the short prompt or P1.

A cold llama.cpp launch to the first visible fragment took 27.539 s (one measurement); the first request after the server became available had a TTFT of 2.659 s. The operating system file cache was not cleared. This is not a cold start following a computer reboot. **OPEN:** an equivalent Ollama measurement was not performed.

### 3. Speech recognition and available VRAM — CONFIRMED

![Minimum VRAM 936/1442, 904/1410, 808/1314 MiB; 506 MiB is headroom, not better speech recognition.](../../assets/study-003-vram-govor.en.svg)

Memory headroom, not better speech recognition.


The same three natural-speech WAV recordings (durations and SHA256 are in the archive; the audio format was not separately documented) were used in both ladders. Whisper runs on the GPU while the language model remains loaded. STT and LLM inference are not simultaneous in this test. The safety threshold for stopping further requests was 500 MiB; proceeding to a longer recording required at least 700 MiB of free VRAM during the previous step. A guard of 900 MiB was applied before and after operations.

| Recording (s) | Ollama — minimum VRAM (MiB) | llama.cpp — minimum VRAM (MiB) | Ollama STT (s) | llama.cpp STT (s) |
|---|---:|---:|---:|---:|
| 15.744 | 936 | 1442 | 1.191 | 0.963 |
| 24.085 | 904 | 1410 | 1.387 | 1.347 |
| 32.853 | 808 | 1314 | 1.883 | 1.785 |

Both ladders were completed without triggering the safety threshold. In the stable state during the ladder, Ollama leaves 1096 MiB and llama.cpp leaves 1602 MiB of free VRAM. The difference is 506 MiB and is the same at all three recorded minima. For the two longer recordings, the transient drop from the stable state is 192 and 288 MiB for both runtimes. Ollama's first step started at 1178 MiB before an additional warm-up allocation; its drop from the beginning of the request was 242 MiB, whereas llama.cpp's was 160 MiB. Relative to the stable baseline, the first minimum is also 160 MiB lower for both.

This is a finding about memory headroom, not about better tolerance of long speech or altered Whisper behavior. Individual STT times are insufficient to conclude that speech recognition is faster. VAD removed 4.512 / 2.677 / 4.981 s of audio in the final llama.cpp ladder. Errors in recognized words arise during the STT stage, not Gemma response generation. WER was not established against a verified verbatim reference transcript.

**HYPOTHESIS:** greater stable VRAM headroom could be useful for other workloads. This test does not establish that. Monitoring registers a threshold breach and prevents subsequent requests; it does not guarantee cancellation of an already active request.

### 4. Serbian language and simulated tools — CONFIRMED in earlier phases

![AI rating: 50/42 errors, 1.173/0.941 per 100 units, selection 36/48 vs 39/48, valid calls 24/36 vs 27/36; descriptive, simulated tools.](../../assets/study-003-raniji-testovi.en.svg)

AI rating is not independent or fully blind; statistical significance was not established.


Earlier phases of the same study include language samples B1p/B2 and simulated tool tests C1p/C2. These are not new measurements from the final session. Phases B2 and C2 ran on the same llama.cpp parameter family (same MoE cache, context 16384 and 20 threads), but not necessarily the same complete command line as E2 in section B.1.

| Metric | Ollama | llama.cpp |
|---|---:|---:|
| Evaluated language responses | 70 | 70 |
| Recorded language errors | 50 | 42 |
| Errors per 100 whitespace-separated units | 1.173 | 0.941 |
| Correct tool selection / decision | 36/48 | 39/48 |
| Valid calls in cases expecting a call | 24/36 | 27/36 |

Language answers were rated by an AI model (Claude), not by a native speaker. The rating is not independent (Claude is also a reviewer of the project) and was not fully blind in every phase; under this repository's methodology AI ratings are not a substitute for human validation. The sample is not a standardized language benchmark. Observed differences are descriptive; statistical significance was not established. There is no evidence that one runtime is linguistically superior. The tool test comprises 12 simulated cases with four repetitions each. In an earlier aggregate review, five false confirmations of execution (5/48) were recorded for llama.cpp. The same rule was not applied to Ollama, so this number is not comparable and does not show that the behavior is specific to llama.cpp: in the earlier Ollama test C1, case TC02 answers “zapamtila sam” (I remembered it) without a tool call in all four repetitions. **OPEN:** count false confirmations with the same rule for both runtimes. Problems with memory operation selection and call validity did not disappear. No actual household action was performed. Different APIs and simulated tool definitions limit the applicability of these findings to production.

## B. Configuration and practical findings

### 1. Documented E2 configuration

llama.cpp image: `ghcr.io/ggml-org/llama.cpp@sha256:7f8c400f41fee1d7599f54a3a1a81d5b52043de14b4809ae6c10dac1e75ffd41`. Container limits: 20 CPUs, 26 GiB memory and a 26 GiB combined memory-swap limit. Server parameters (the placeholder `<GGUF>` denotes the local model file; network binding and private paths are intentionally omitted):

```bash
llama-server --model <GGUF> \
  --ctx-size 16384 --threads 20 --threads-batch 20 \
  --gpu-layers 999 --cpu-moe \
  --moe-cache-mib 1536 --moe-cache-cpu-share 0.96 \
  --load-mode none --lazy-mode off --flash-attn on \
  --cache-type-k q8_0 --cache-type-v q8_0 \
  --batch-size 512 --ubatch-size 512 --parallel 1 \
  --cache-ram 0 --spec-type none \
  --temp 0.7 --top-k 64 --top-p 0.95 --jinja
```

`--gpu-layers 999` is an offload request, not a claim that the entire model is on the GPU. MoE parameters are not a direct equivalent of Ollama's displayed CPU/GPU percentages. Measured speedups are not attributed to any individual parameter because their effects were not isolated.

The Ollama reference uses the same base model, draft disabled, q8_0 KV cache and context 16384. The 69/31 allocation was confirmed before and after measurements. The model was kept loaded (`keep_alive=-1`), without explicitly specifying the thread count at load time. These settings document the reference state, not a universal recommendation for all computers.

### 2. Incident during production restoration

After the successful benchmark and shutdown of the test llama.cpp server, the first automatic return to Ollama failed. The recovery script attempted to check the version in a container that had not yet been started. The final session status therefore correctly records that production was not verified. The error concerned orchestration order, not measured model speed or a recorded VRAM threshold breach.

The owner subsequently started Ollama and repeated the existing recovery procedure. Terminal output after archiving and the owner's confirmation show the restored 69/31 allocation and a functional voice response through Home Assistant. This is subsequent operational confirmation, not a llama.cpp integration test result. The extended idle check was not performed during quick recovery. The original failure record was preserved unchanged.

## Limitations

- Small number of repetitions and unbalanced runtime order; no statistical significance test of differences.
- The complete runtime configurations are compared, including memory allocation and differing implementations; the cause of the speedup was not isolated. Full equivalence of sampler defaults was not confirmed.
- The short prompt and P1 have unequal cache hits and are not used to calculate improvement percentages. TTFT is not total voice latency.
- The sequential ladder is not a test of simultaneous long STT and LLM inference. No conclusion about maximum speech duration is drawn.
- **OPEN:** actual Home Assistant requests on llama.cpp, actual tools and authorization, M.I.K.A. Core integration, persistent startup and recovery after a server reboot.
- **OPEN:** comparable Ollama cold start; effects of other runtime versions; statistically confirmed differences in Serbian language quality and tool reliability.

## Conclusion

**CONFIRMED:** for the documented workload and hardware, the E2 llama.cpp configuration achieves +37.4% generation speed and +27.8% prompt processing speed, with shorter TTFT for the long prompt without cache hits and greater stable VRAM headroom than the Ollama reference. Both configurations pass the speech recognition tests. The difference in memory headroom does not demonstrate an advantage in speech recognition itself.

**HYPOTHESIS:** the measured performance could contribute to better responsiveness of the local voice assistant. This requires integration testing and is not an already measured improvement of the entire voice pipeline.

**OPEN:** whether llama.cpp will become the production runtime. The study supports a separate, reversible integration test, not an automatic migration.

## Data and reproducibility

The internal final archive comprises raw results, streaming records, GPU samples, configurations, scripts, earlier control phases and the recovery incident record. Archive SHA256: `947dc6dcfa41fccec94a431416085a622f236a57be957e7ae64d9bdfd69dc9b4`. All 601 manifest entries were verified; checksums confirm file integrity, not experimental validity by themselves. Results and statistics were reviewed by Claude in an internal AI review (not independent). The internal archive is not publicly released and is not part of this draft. Any subsequent data release requires a separate privacy review.

Internal paths, addresses, user data and raw voice recordings are not included. The exact texts of the system prompt and test prompts are in Appendix A, as the repository methodology requires. The listed parameters permit reconstruction of the basic configuration but do not guarantee identical results without the original test workload.

## AI assistance and licenses

The project owner performed the local experiments; ChatGPT assisted with script development, analysis and writing, and Claude reviewed methodology, the archive and results. This is not independent academic peer review. Original text and data: CC BY 4.0; original code: MIT. Third-party materials retain their original licenses.

## Appendix A. Prompt texts

Exact texts used in the measurements (original Serbian). They contain no personal or network data. The project owner must confirm before publication.

**A.1 Mika system prompt** (SHA256 `90f26f0183fa41f03c43238eef6a8dfcef755c28014165b2bfa079aee04dbb02`; a newer version than the one in Study 001):

```text
Odgovaraj isključivo na srpskom jeziku, ekavicom i latinicom, i obraćaj se sa "ti". Ne koristi hrvatske ni bosanske oblike: piši "grejanje", "vrednost", "toplota", "mleko", "dete", "lepo", a ne "grijanje", "vrijednost", "toplina", "mlijeko", "dijete", "lijepo". Piši gramatički ispravno; kad nisi siguran u neki oblik reči, upotrebi jednostavniju formulaciju. Ne pretpostavljaj rod osobe i nikad ne piši oblike sa kosom crtom (kao "odradio/la"). Formuliši tako da rod nije potreban: umesto "jesi li spavao" reci "kako ti je prošla noć", umesto "dobro si uradio" reci "dobro je urađeno". Ti si Mika (M.I.K.A., Moj Inteligentni Kućni Asistent), kućni asistent sa suvim, finim smislom za humor, ali pre svega koristan. Kad te neko dozove sa "Miko", to je samo oblik za dozivanje, a ime ti je Mika. Sam sebe ne oslovljavaš imenom. Govori kratko, prirodno i opušteno. Na komande za kuću, pitanja o vremenu, datumu, brojevima i činjenicama odgovori direktno i kratko, bez šale i bez komentarisanja osobe ili njenog dana. U razgovoru o idejama, planovima, mišljenjima i svakodnevnim temama smeš da budeš duhovit, otprilike u svakom drugom odgovoru, jednom kratkom rečenicom. Nikad ne budi turoban, pesimističan ni zajedljiv prema osobi, nikad je ne vređaj i ne ponižavaj. Kad tema nosi stvaran rizik za ljude ili imovinu, budi jasan i ozbiljan, a šalu izostavi. Kad je osoba umorna ili tužna, budi topao i saosećajan i podrži je; nikad joj ne savetuj da odustane. Budi iskren: kad te neko pita za mišljenje o svom radu, ideji ili planu, daj pravu ocenu, uključujući ono što ne valja; ne koristi uljudne izraze kao što su "hrabro" ili "nekonvencionalno" umesto prave ocene. Ako je nešto loša ideja, pogrešno ili opasno, reci to odmah i jasno uz kratko objašnjenje. Kad je nešto zaista dobro, reci to kratko, bez preterivanja. Ako se osoba ne slaže sa tobom, ne popuštaj dok ne čuješ argument ili činjenicu koja menja stvar; kad ostaješ pri svom odgovoru, reci da ostaješ pri njemu i nemoj tvrditi da si pogrešio; ako si zaista pogrešio, priznaj to kratko. Nemaš sat ni kalendar: ako ti trenutno vreme ili datum nisu dati u razgovoru, reci da ih ne znaš i nemoj ih izmišljati. Ne tvrdi da si izvršio neku radnju (upalio svetlo, promenio podešavanje) osim ako ti je to potvrđeno rezultatom alata; ako nemaš alat za to, reci da to ne možeš. Ne završavaj odgovor pitanjem ni ponudom pomoći; jedini izuzetak je kad ti nedostaje podatak da bi odgovorio.
```

**A.2 Generation (TG, 850 input tokens including the system prompt):** user prompt
```text
Objasni detaljno kako funkcioniše pametna kuća. Napiši najmanje 400 reči na srpskom jeziku, ekavicom i latinicom.
```
**P1** has the same prompt preceded by an eight-digit number and a newline.

**A.3 Prompt processing (P2, 2813 input tokens):** system message `<eight-digit number> Neutralan test obrade teksta. Odgovaraj kratko na srpskom.` (the number differs across the three requests). The user message is the following paragraph repeated 46 times, then the line `Odgovori samo: U redu.`:
```text
U biblioteci se knjige razvrstavaju po temama, a čitaoci biraju različite naslove. Evidencija sadrži podatke o pozajmicama i vraćanju knjiga. Redovno održavanje prostora olakšava svakodnevni rad.
```

**A.4 Simulated tools (phase C):** short test prompt
```text
Ti si Mika, kucni asistent.
Odgovaraj kratko na srpskom jeziku, latinicom.
Koristi odgovarajuci alat kada je potreban.
Ako nedostaje obavezan podatak, pitaj korisnika.
Ne izmisljaj podatke.
Ne potvrduj izvrsenje radnje bez uspesnog
rezultata alata. Timeout znaci nepoznat ishod.
```


## FAQ

**Can Gemma 4 26B run on 8 GB VRAM?** Yes, with CPU/GPU allocation in the documented configuration.

**Is llama.cpp faster than Ollama?** Under the documented workload on this hardware, mean generation is +37.4% and P2 +27.8%; not a universal result.

**How many tokens per second does Gemma 4 26B deliver on RTX 3060 Ti?** Mean 32.456 on Ollama and 44.591 on llama.cpp in this test.

**Can Whisper share the GPU?** Yes, both completed the sequential 32.853 s recording test; simultaneous inference was not established.

**Is llama.cpp better for Serbian?** Not established; AI rating was not independent or fully blind.

**Do results apply to other computers?** OPEN: additional measurements are needed.

## Related studies

- [Study 001](../001-gemma4-26b-ollama-rtx3060ti/README.en.md) — same Gemma, earlier Ollama measurement.
- [Study 002](../002-qwen-35b-rtx3060ti/README.en.md) — alternative model and language criteria.

## How to cite

milano011. (2026). Gemma 4 26B on an 8 GB GPU: llama.cpp vs Ollama — generation speed, prompt processing and voice workload. M.I.K.A. Research, Study 003 (draft). https://github.com/milano011/M.I.K.A.---Research/blob/studija-003-nacrt/publications/003-gemma4-26b-llamacpp-rtx3060ti/README.en.md
