# Study 005 — Gemma 4 26B on Ollama 0.40.21 with 8 GB of VRAM

Experiments: 9 December 2026.  
Status: published; the Home Assistant test section will be added in an update.

[Srpski](README.md)

## Abstract
Tuning Ollama lets the model generate text faster on a card with 8 GB of VRAM. A persistent CUDA cache cuts server start after a container is recreated from about 122 s to about 21 s. Memory-mapping the model reduces peak RAM use in the documented test.

## Method
9 December 2026; RTX 3060 Ti 8 GB, Gemma 4 26B MoE Q4_K_M, ctx 16384. A: Ollama 0.34.4; B: llama.cpp b13024 (2ed8d0971); C/D/V: Ollama 0.40.21 (runner 1.1.0-dev, 59b716523). Source: [data package v2](../../data/004-005/paket-v2/) and [review](../../reviews/004-005-paket-v2-provera-Claude.md). Valid purpose-built TG/PP groups only, excluding flagged first requests; PP without a cached prompt. TG with a cached input is not a PP measurement. An unknown warm-up state is not evidence of a warm state. Median and min–max, n=3 per metric in the speed tables.

## Tuned variants
| Variant | TG tok/s | PP tok/s |
|---|---:|---:|
| C1 | 33.81 (33.75–33.84) | 525.06 (524.83–526.45) |
| C2 | 46.02 (45.67–46.05) | 515.08 (513.10–516.25) |
| C3 (draft) | 35.36 (34.82–35.47) | 515.47 (513.96–516.56) |

C3 includes MTP; it is not part of the no-draft comparison. C0–C1 changes several parameters at once.

## Load order
| Phase | Variant | TG tok/s | PP tok/s |
|---|---|---:|---:|
| 2, LLM first | B | 47.30 (46.97–47.30) | 505.09 (501.32–506.22) |
| 2 | D3 | 44.84 (44.77–45.16) | 505.52 (505.22–505.60) |
| 2b | A | 31.56 (31.55–31.62) | 396.26 (388.76–397.68) |
| 2b, Whisper first | B | 47.39 (47.07–47.39) | 504.17 (502.49–507.91) |
| 2b | D3 | 45.26 (45.18–45.54) | 499.72 (494.07–502.34) |

A is the existing reference. D3 expert cache 1280 MiB, share 0.96; B 1536 MiB. D3 with 32.9 s of speech: 1578 MiB (2) and 1546 MiB (2b), stt-2. Not evidence that the share value is optimal.

## Persistent CUDA JIT cache
| Metric | J1 empty | J2 filled |
|---|---:|---:|
| From empty warm-up to image cap (s) | 101.9 | 1.13 |
| Server start (s) | 122.03 | 20.75 |
| First request total (s) | 137.45 | 12.48 |
| TTFT (s) | 103.56 | 3.12 |
| TG (tok/s) | 11.80 | 42.74 |

startup.csv J1/J2 and runs.csv phase 2d. The first metric is a difference between timestamps, not a directly logged duration. For server start, the first log entry is used. n=1 per state. W2/W4 contain earlier events and are not independent repetitions.

## Model reloads
Phase 3b: a mismatched use_mmap at load time and a Home Assistant request carrying only num_ctx caused D3 to reload (Claude's review). The effective argv after the reload was not saved.

## mmap vs none
| Metric | V2 none | V3 mmap |
|---|---:|---:|
| cgroup peak (GiB) | 22.49 | 14.07 |
| shmem peak (GiB) | 14.27 | 0.05 |
| PSI memory full avg10 max (%) | 4.96 | 0 |
| First-request PP (tok/s) | 415.55 | 323.91 |

memory.csv, 3c-repeat, maximum per variant (cgroup peak is cumulative); runs.csv V2/V3-TG1-warm, which despite its name is the first request. Peak RAM 37.4% lower. Final V3: 17.00 GiB and PSI 3.40%; do not claim absence of memory pressure at load time. The saved env (11 keys) differs only in LLAMA_ARG_LOAD_MODE; it is not the complete process env.

Warm generation (TG2 and TG3, cached prompt, TTFT about 0.3 s; TG1 is the first request after load and is excluded): V2 44.14 and 43.69 tok/s, V3 43.96 and 43.52 tok/s (n=2 per variant). The difference is within noise. The `first_request_after_load=yes` flag for TG2/TG3 in the package is a classification error (Claude, 9 December 2026).

## Configuration
D3: q8_0 KV, flash attention, CPU MoE, 1280 MiB expert cache, share 0.96, lazy off, cache RAM 2048, projector on CPU, persistent CUDA cache. V3 omits LLAMA_ARG_LOAD_MODE. LLAMA_ARG settings apply to every model in the instance. Ollama's internal argv is not manual configuration.

## Functional results
In progress: the Home Assistant test assessment will be added in an update of this study.

## Limitations
One machine, few repetitions, no test of a real server restart. The effects of the KV cache and the optimal share value were not isolated. Independent GGUF SHA256 and the digest of A are missing. The functional and reproduction sections await an update.
