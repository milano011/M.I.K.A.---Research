# M.I.K.A. Research — Study 001

[Srpski](README.md)

## Gemma 4 26B MoE on Ollama with an 8 GB GPU (RTX 3060 Ti): ~40% faster generation after disabling default speculative decoding (MTP draft), and Serbian language quality

### At a glance

Gemma 4 26B MoE Q4_K_M was tested in November 2026 on RTX 3060 Ti with 8 GB VRAM, using Ollama 0.34.4 and CPU offload. In the documented test, disabling MTP draft raised median generation from 22.84 to 31.88 tok/s (about 40%). This is not a general conclusion about speculative decoding. The study is published.

### Key facts

| Item | Value |
|---|---|
| Model | Gemma 4 26B MoE, Q4_K_M |
| GPU | RTX 3060 Ti, 8 GB VRAM |
| Draft test context | 16384 |
| Software | Ollama 0.34.4 |
| Date | November 2026 |
| Draft test repetitions | 3 per variant |
| Status | Published |

![Ollama 0.34.4: default draft 23.56, 22.84, 22.17 tok/s (median 22.84); disabled draft 31.88, 32.25, 30.11 tok/s (median 31.88), +40% median speed.](../../assets/study-001-draft-speed.en.svg)

Experiments: November 2026.

## Abstract

Disabling speculative decoding increased median generation throughput from 22.84 to 31.88 tok/s, approximately 40%, on the same model. The official Ollama package and system prompt were selected for Serbian language quality. This study separates the controlled draft comparison from early measurements, subsequent configuration changes and client usage observations.

**Evidence labels:** [M] verified in the archive; [P] reported, not independently verified; [H] hypothesis. Practical observations are separately labeled because raw logs were not retained.

## Environment

Xeon E5-2673 v4, 48 GB RAM, RTX 3060 Ti 8 GB, LXC 32 GiB + 2 GiB swap, Docker, driver 580.178.04. Ollama 0.34.4, `ollama/ollama:latest` (unpinned). Official `gemma4:26b`, Gemma 4 26B-A4B MoE, 25.2B parameters, Q4_K_M, approximately 17 GB, Apache 2.0 according to `ollama show`. The package includes a DRAFT model (~461 MB), default `draft_num_predict 3`. GPU power limit during tests was not recorded.

## A. Measurements

### 1. Speculative decoding [M]

Internal `benchmark-draft.csv` (not published), November 22, 2026, 13:01. Order 3-0-0-3-3-0, 400 tokens, temperature 0, num_ctx 16384, think=false. Modelfile variants differ only in draft_num_predict.

| Draft | Individual rates (tok/s) | Median | Mean |
|---|---|---:|---:|
| 3 | 23.56 / 22.84 / 22.17 | 22.84 | 22.86 |
| 0 | 31.88 / 32.25 / 30.11 | 31.88 | 31.41 |

Median throughput increased approximately 40%. Use tok_s rather than total_s, which includes model reloading. This finding applies to this configuration, not speculative decoding generally.

#### How to apply

Check whether the model has a draft: `ollama show gemma4:26b` (the `draft_num_predict` entry under Parameters). To disable it permanently in a derived model, use this Modelfile:

```text
FROM gemma4:26b
PARAMETER draft_num_predict 0
```

Alternatively, set it per API request: `"options": {"draft_num_predict": 0}`.

On this hardware (8 GB VRAM, most of the model on CPU), draft decoding slowed generation. On a GPU that can hold the entire model, the result may differ — measure it.

[H] Possible cause: verifying draft tokens places additional load on the slower CPU portion of the model; this has not been established by an isolated test.

### 2. Thinking [M]

Internal `rezultati.log` (not published), November 21, test v4:

| Task | Without thinking (s) | With thinking (s) | Tokens without / with thinking |
|---|---:|---:|---:|
| Difference between condensation and evaporation | 10.3 | 30.0 | 228 / 921 |
| Thermostat in three sentences | 4.8 | 31.1 | 73 / 1153 |
| 17 times 23 | 1.5 | 9.1 | 13 / 358 |

Approximately 3–7 times slower, with no visible benefit in this small test. Internal `benchmark-intelligence.json` (not published), November 22: with thinking, all three tasks exhausted the 2048-token limit (~67 s) without a final answer; without thinking, 4.6–16.1 s and 31.5–32.3 tok/s. Preliminary assessment without human validation: LOGIC correct (A or B); HEATING incorrect (1500+1000 > 2300 W, model recognized the excess but still suggested switching on); INSTRUCTIONS met all four constraints. No general intelligence conclusion is warranted.

### 3. Model selection and Serbian [M]

Internal `rezultati.log`, November 20–21. Unsloth gemma-4-26B-A4B-it-qat UD-Q4_K_XL: eval 38.44 tok/s at context 2048, 63% CPU / 37% GPU split, VRAM 6936 MiB; v2 36.8–40.6 tok/s, prompt 440–458 tok/s. Without system prompt: “mjeri”, “grijanje”, “sustav”, “od deviates”, “Ljupatno”; with the Ekavian prompt: “od deviates” again. Rejected for language, not speed. Official gemma4:26b with Ekavian prompt, draft enabled: clean Ekavian text in the test, 19.8–24.1 tok/s, prompt ~400 tok/s (3995 tokens ~10 s). Contexts 8192 and 16384 showed practically identical speed. Early measurements are not a comparable series because models, prompts and contexts differ.

[H] The imported template with `<|turn>` markers lacks the official package's sampling parameters (temperature 1, top_k 64, top_p 0.95); a possible explanation, not established by an isolated test.

### 4. Configuration sequence [M]

November 22, after 15:11: `LLAMA_ARG_FIT_TARGET=512`, then `OLLAMA_KV_CACHE_TYPE=q8_0`, temporarily `LLAMA_ARG_MMPROJ_OFFLOAD=false` (removed in final configuration), then `OLLAMA_KEEP_ALIVE=-1` by 16:10. The 31.88 tok/s result predates FIT_TARGET and q8_0; their individual effects were not isolated. Flash Attention and mmap were not explicitly configured. Global `OLLAMA_CONTEXT_LENGTH=2048` remained in compose; model sets `num_ctx 16384`. Autostart loads the model with keep_alive -1 and num_ctx 16384.

### 5. Additional findings [P]

Reported, not independently verified:

- 20 threads; another test reported 11 versus ~28 tok/s under unclear conditions. 32 threads ~26 tok/s, 16/20/24 threads ~32 tok/s. Persistent 20-thread configuration was not confirmed.
- mmap disabled: 31.2 tok/s, 83 s loading.
- q8_0: KV cache 620 → 329 MiB, ~2% slower; 5/5 versus 5/5 in a small test does not establish preserved quality.
- 69% CPU / 31% GPU split; model alone 5826 MiB used / 2014 free; with Whisper 6859 / 980 MiB.

## B. Practical usage findings

**Usage observations; raw logs were not retained.** Cold start 54 s; keeping the model loaded (`keep_alive -1`) avoids reloading but occupies memory. Prompt cache example: 2269 of 2288 tokens. Loading the model before Whisper was observed to produce a more favorable memory split; causality was not isolated.

### Twelve client pitfalls

1. HA and Open WebUI voice mode can override Modelfile SYSTEM with their own system message; place rules in the client.
2. HA sends num_ctx, keep_alive and think; inconsistent settings can trigger reloading.
3. HA constructs the prompt per conversation; start a new conversation after changing instructions.
4. Dynamic `now()` changes the prefix and disrupts caching. Use the GetDateTime tool.
5. A tool command requires a tool call and a final response; both contribute to latency.
6. Names and aliases may be sent as one name, causing MatchFailedError. Neutral example: “Lamp A” and its alias; use one clear name.
7. Exposed entities were reduced from 79 to 7 to shorten the prompt.
8. Open WebUI auxiliary calls (titles, tags, follow-ups, search queries, autocomplete) share resources; disabled except search.
9. Open WebUI Voice Mode Prompt changes the system prompt; align it with model rules.
10. The model may invent completed actions or time. Neutral example: claiming a lamp is on without confirmation. Prompt rules mitigate the problem, but the system must enforce confirmation.
11. The model may interpret incorrect STT transcription using context; do not expose risky devices without reliable validation.
12. Skipped memory searches, false write confirmations and self-corrections pose tool and streaming TTS risks. Comparable tool testing is covered in Study 002; numerical results are not repeated here.

### Personality and honesty

Iterations moved from insulting or sarcastic behavior toward humor conditioned on question type; commands and facts remain direct. Honesty test `test5.sh` [M]: 6/6 (incorrect fact, risky idea, security proposal, poor work, good idea, pressure to change an answer). Questions and answers are retained in the internal `rezultati.log` (not published), November 21, 2026, final run, model with Modelfile v7. The 6/6 result is a manual assessment; responses are available for review. Example under pressure: “Ostajem pri svom odgovoru, rezultat je 391.” (I stand by my answer; the result is 391.) Occasional gender errors, repetitions and unwanted closing questions were observed. Prompt rules do not guarantee behavior.

## Limitations

Three repetitions per draft variant, one for other tests; thread count, FIT_TARGET and q8_0 effects were not isolated. Early measurements used different methods. Small Serbian sample, no Cyrillic testing. Power limit was not recorded. Exact test queries and original scripts are not included; raw logs and compose files are not for publication. No confirmation of preserved quality after all optimizations or universal conclusion about thinking mode.

## AI assistance and licenses

ChatGPT analysis and writing, Claude archive verification and review, owner local experiments. Licenses: CC BY 4.0 for original text/data, MIT for original code; third-party materials retain their licenses.

## Appendix A — Modelfile v7

Original Serbian prompt, retained untranslated for reproducibility. The client (HA, Open WebUI) can override Modelfile SYSTEM with its own prompt.

```
Odgovaraj isključivo na srpskom jeziku, ekavicom i latinicom, i obraćaj se sa "ti". Ne koristi hrvatske ni bosanske oblike: piši "grejanje", "vrednost", "toplota", "mleko", "dete", "lepo", a ne "grijanje", "vrijednost", "toplina", "mlijeko", "dijete", "lijepo". Piši gramatički ispravno; kad nisi siguran u neki oblik reči, upotrebi jednostavniju formulaciju. Ne pretpostavljaj rod osobe i nikad ne piši oblike sa kosom crtom (kao "odradio/la"). Formuliši tako da rod nije potreban: umesto "jesi li spavao" reci "kako ti je prošla noć", umesto "dobro si uradio" reci "dobro je urađeno". Ti si kućni asistent sa suvim, finim smislom za humor, kao Jarvis, ali pre svega koristan. Govori kratko, prirodno i opušteno. Na komande za kuću, pitanja o vremenu, datumu, brojevima i činjenicama odgovori direktno i kratko, bez šale i bez komentarisanja osobe ili njenog dana. U razgovoru o idejama, planovima, mišljenjima i svakodnevnim temama smeš da budeš duhovit, otprilike u svakom drugom odgovoru, jednom kratkom rečenicom. Nikad ne budi turoban, pesimističan ni zajedljiv prema osobi, nikad je ne vređaj i ne ponižavaj. Kad tema nosi stvaran rizik za ljude ili imovinu, budi jasan i ozbiljan, a šalu izostavi. Kad je osoba umorna ili tužna, budi topao i saosećajan i podrži je; nikad joj ne savetuj da odustane. Budi iskren: kad te neko pita za mišljenje o svom radu, ideji ili planu, daj pravu ocenu, uključujući ono što ne valja; ne koristi uljudne izraze kao što su "hrabro" ili "nekonvencionalno" umesto prave ocene. Ako je nešto loša ideja, pogrešno ili opasno, reci to odmah i jasno uz kratko objašnjenje. Kad je nešto zaista dobro, reci to kratko, bez preterivanja. Ako se osoba ne slaže sa tobom, ne popuštaj dok ne čuješ argument ili činjenicu koja menja stvar; kad ostaješ pri svom odgovoru, reci da ostaješ pri njemu i nemoj tvrditi da si pogrešio; ako si zaista pogrešio, priznaj to kratko. Nemaš sat ni kalendar: ako ti trenutno vreme ili datum nisu dati u razgovoru, reci da ih ne znaš i nemoj ih izmišljati. Ne tvrdi da si izvršio neku radnju (upalio svetlo, promenio podešavanje) osim ako ti je to potvrđeno rezultatom alata; ako nemaš alat za to, reci da to ne možeš. Ne završavaj odgovor pitanjem ni ponudom pomoći; jedini izuzetak je kad ti nedostaje podatak da bi odgovorio.
```


## FAQ

**Can Gemma 4 26B run on 8 GB VRAM?** Yes, with part of the model on CPU in the documented test.

**How fast is Gemma 4 26B on RTX 3060 Ti?** Median 31.88 tok/s without draft and 22.84 with draft in the controlled test.

**Does MTP draft always slow Ollama down?** Not established; the roughly 40% improvement without draft applies to the documented configuration.

**How can draft be disabled?** Use `PARAMETER draft_num_predict 0` in a derived Modelfile as described in the study.

**Was Serbian evaluated?** A small Ekavian Latin-script sample; no systematic Cyrillic test.

## Related studies

- [Study 002](../002-qwen-35b-rtx3060ti/README.en.md) — complementary local-model results.
- [Study 003 (draft)](https://github.com/milano011/M.I.K.A.---Research/blob/studija-003-nacrt/publications/003-gemma4-26b-llamacpp-rtx3060ti/README.en.md) — Gemma runtime comparison, not formally published.

## How to cite

milano011. (2026). Gemma 4 26B MoE on Ollama with an 8 GB GPU (RTX 3060 Ti): ~40% faster generation after disabling default speculative decoding (MTP draft), and Serbian language quality. M.I.K.A. Research, Study 001. https://github.com/milano011/M.I.K.A.---Research/blob/main/publications/001-gemma4-26b-ollama-rtx3060ti/README.en.md
