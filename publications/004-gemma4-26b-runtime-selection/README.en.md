# Study 004 — Choosing a runtime for Gemma 4 26B on an RTX 3060 Ti 8 GB

Experiments: 9 December 2026.  
Status: published; the Home Assistant test section will be added in an update.

[Srpski](README.md)

## Abstract
Same day, same model, same card: old Ollama 31.6 tok/s, new Ollama with default settings 32.3, new Ollama tuned 45.3, llama.cpp 47.4. Upgrading Ollama alone did not make the model noticeably faster. Additional tuning brought the new release close to llama.cpp. The results apply to the documented configuration on a card with 8 GB of VRAM.

![Generation, medians, same day: Ollama 0.34.4 31.56; Ollama 0.40.21 default 32.25; Ollama 0.40.21 tuned 45.26; llama.cpp 47.39 tok/s.](../../assets/study-004-pregled.en.svg)

## Method
9 December 2026; Gemma 4 26B MoE Q4_K_M, ctx 16384. A: Ollama 0.34.4; B: llama.cpp b13024 (2ed8d0971); C/D/V: Ollama 0.40.21 (runner 1.1.0-dev, 59b716523). Source: [data package v2](../../data/004-005/paket-v2/) and [review](../../reviews/004-005-paket-v2-provera-Claude.md). TG: generation; PP: prompt processing. Valid purpose-built groups only, excluding flagged first requests; PP without a cached prompt. TG with a cached input is not a PP measurement. An unknown warm-up state is not evidence of a warm state. Median and min–max, n=3 per metric.

## Baseline comparison — phase 1, r1
| Variant | TG tok/s | PP tok/s |
|---|---:|---:|
| A | 31.56 (31.45–31.63) | 387.85 (387.69–390.11) |
| B | 47.35 (47.28–47.47) | 504.74 (504.10–507.96) |
| C0 | 32.25 (32.18–32.26) | 396.71 (395.23–399.10) |

## Supplementary comparison — phase 2b, Study 005
| Variant | TG tok/s | PP tok/s |
|---|---:|---:|
| A | 31.56 (31.55–31.62) | 396.26 (388.76–397.68) |
| B | 47.39 (47.07–47.39) | 504.17 (502.49–507.91) |
| D3 | 45.26 (45.18–45.54) | 499.72 (494.07–502.34) |

D3 reaches 95.5% of the B TG reference. Different expert caches and projector placement prevent a clean runtime-to-runtime comparison. Study 003 compares specific configurations, not a universal runtime advantage. The new results show that settings can explain a large part of the difference; individual contributions were not isolated.

## VRAM alongside Whisper
Phase 2b, stt-2, 32.9 s of speech: A 796 MiB, B 1314 MiB, D3 1546 MiB minimum free. All three stayed above the 500 MiB threshold in that measurement.

## Functional results
In progress: the Home Assistant test assessment will be added in an update of this study.

## Limitations and reproduction
One machine, one model, few repetitions; no evidence of long-term production stability. Do not mix different days or cold requests. Independent GGUF SHA256 and the digest of A are pending verification.
