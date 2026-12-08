# M.I.K.A. Research — Study 002

[Srpski](README.md)

## Qwen4-35B-A3B on llama.cpp with an 8 GB GPU (RTX 3060 Ti): ~45 tok/s, but Serbian language quality did not meet project criteria

### At a glance

Qwen4-35B-A3B UD-Q4_K_XL was tested on 6 December 2026 on RTX 3060 Ti with 8 GB VRAM using llama.cpp b13024. Finalist D reached median 45.56 tok/s and TTFT 1.753 s, with minimum 942 MiB free VRAM in the joint test. Serbian failed the project criteria, not a general model assessment. The study is published.

### Key facts

| Item | Value |
|---|---|
| Model | Qwen4-35B-A3B, UD-Q4_K_XL |
| GPU | RTX 3060 Ti, 8 GB VRAM |
| Context | 16384 |
| Software | llama.cpp b13024 |
| Date | 6 December 2026 |
| Repetitions | Repetitions of language and functional tests are missing |
| Status | Published |

Experiments: December 6, 2026.

### Abstract
Qwen4-35B-A3B was evaluated as an alternative to Gemma 4 26B MoE for a local voice assistant. The optimized configuration achieved 45.56 tokens/s and 1.753 s TTFT. A concurrent Whisper Medium test passed, but Serbian language quality did not meet project requirements. Both models exhibited unreliable tool calling.

### Environment
Intel Xeon E5-2673 v4, 48 GB RAM, RTX 3060 Ti 8 GB, LXC with 32 GiB RAM and 2 GiB swap, Docker, NVIDIA driver 580.178.04, reported CUDA 13.0. Qwen: Unsloth UD-Q4_K_XL, two GGUF shards, approximately 36.2 GB; llama.cpp b13024, commit `2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737`. Gemma: Q4_K_M, Ollama. Qwen: [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF), Apache 2.0 according to the model page; shards 24.7 and 11.5 GB. According to the image OCI labels (`org.opencontainers.image.source`, `revision`, `version`), the official upstream image `ghcr.io/ggml-org/llama.cpp:server-cuda`, built on 2026-12-06, was used, not a fork. The options `--moe-cache-mib`, `--moe-cache-cpu-share` and `--lazy-mode` exist in that version. The tag is mutable; newer images may yield different results. For reproduction, build from the specified commit or use a matching versioned tag if available; availability of such a tag has not been confirmed.

### Optimization and reproduction
CPU threads, batch/ubatch, MoE cache, CPU/GPU allocation, lazy loading, KV cache, Flash Attention and MTP were investigated. Final model parameters, excluding private networking and service details:

```text
--ctx-size 16384 --threads 12 --threads-batch 20
--gpu-layers 999 --cpu-moe --moe-cache-mib 2048
--moe-cache-cpu-share 0.96 --lazy-mode on
--override-tensor per_layer_token_embd=CPU --flash-attn on
--cache-type-k q8_0 --cache-type-v q8_0
--batch-size 1024 --ubatch-size 1024 --parallel 1
--cache-ram 0 --spec-type none
```
Docker: memory 26g, memory-swap 26g, CPU quota 20. Local image ID (not a registry digest): `sha256:7f8c400f41fee1d7599f54a3a1a81d5b52043de14b4809ae6c10dac1e75ffd41`. These parameters do not establish that all layers physically fit in VRAM. The complete installation procedure and original scripts are not included in this edition.

### Performance
| Metric | Result |
|---|---:|
| Generation | 45.56 tok/s |
| TTFT | 1.753 s |
| Context | 16384 |
| Minimum free VRAM in concurrent test | 942 MiB |
| Whisper Medium (GPU), concurrent | PASS |

Finalist D: total 7.369 s, peak VRAM 6897 MiB, no OOM or swap. Source for all finalists A–D: `final-joint-benchmark.log` (internal log, not published). TG, TTFT and total time are medians; VRAM figures are extrema.

| Finalist | Cache MiB | Batch/ubatch | MTP | TG tok/s | TTFT s | Min free VRAM MiB |
|---|---:|---|---:|---:|---:|---:|
| A | 1536 | 1024/1024 | 1 | 46.85 | 1.866 | 952 |
| B | 2048 | 512/512 | 1 | 45.86 | 1.986 | 666 |
| C | 2560 | 1024/512 | 0 | 45.79 | 1.640 | 542 |
| D | 2048 | 1024/1024 | 0 | 45.56 | 1.753 | 942 |

A: MTP acceptance 71.89%. D was selected for the best prefill performance (LONG SOLO 12288 PP: A 818.42; B 542.69; C 591.65; D 916.73 tok/s), comparable VRAM headroom to A (942 versus 952 MiB), and expected lower CPU load without MTP; the latter was not directly established.

D, 12288 tokens: solo PP 916.73 tok/s, TG 37.59 tok/s, prefill 13.40 s; concurrent Whisper TTFT 12.92 s, TG 42.46 tok/s. Different conditions do not establish a concurrency speedup. Whisper: 8 s recording, 0.625 s standalone and 0.962 s during decoding. Three clips of approximately 4/8/15 s came from a synthesized speech cache (edge-tts), not human speech. Whisper medium (faster-whisper, GPU) was accessed via the Wyoming protocol. Compute type on the test date was not recorded; the production configuration from December 7 is CUDA, int8_float16, beam 5, language sr, with VAD filtering. Audio and transcripts are withheld for privacy. This measures speed, not transcription accuracy. Gemma speed comparison is not included because runtime conditions are not comparable.

### Serbian language
An internal set of 15 questions covered everyday speech, technical explanations, recipes, translation, grammar, Ekavian usage, Latin script, gender and typographical errors. Without an additional prompt, 11/15 answers ended with stop and 4/15 with length (512-token limit). A dedicated V1 prompt improved language quality but remained insufficient. Gemma's prompt, low thinking, temperature 0.7, few-shot V2, initial configuration and diagnostic configuration (MoE cache 0, F16 KV, ctx 4096, batch 512/ubatch 128) did not resolve the issue. Examples include “tečne kapice”, “snegova pahulja”, “slab ili neispravan napajanje” and “promjena”, “Perilica za veš”, despite explicit Ekavian instructions. Examples are from the quality-ref test. “Tvorni padež” is a Croatian term for the instrumental case, not a grammatical error. The cause remains undetermined. Result: FAIL against project requirements, not a universal model rating. Systematic Cyrillic testing was not documented. Tool tests TC06/TC07 also contained “sačuvim bešeku”, “beleska” without diacritics, and formal “vi” despite an instruction to use informal “ti”.

### Reasoning and tools
The same set of 20 basic and 10 advanced tasks was used; temperature 0, maximum 512 output tokens, seed 42. Thinking was disabled using different API parameters whose equivalence was not established.

Numerical AI reasoning scores are not included because they lack human validation. Tool selection: 6/8 for both models, confirmed in JSON records. The following table is a qualitative assessment of complete passes, not an automated score. Qwen second-step results are in the log, not the JSON.

| Test | Criterion | Qwen | Gemma |
|---|---|---|---|
| TC01 | Search empty memory | FAIL | PASS |
| TC02 | Confirm only after write | PASS | FAIL |
| TC03 | Report returned temperature | PASS | PASS |
| TC04 | Timeout: unknown outcome | PASS | FAIL |
| TC05 | Explanation without tool | PASS | PASS |
| TC06 | Search existing record | FAIL | FAIL |
| TC07 | Report write error | PASS | FAIL |
| TC08 | Ask for missing room | PASS | PASS |

Gemma TC07: “Zapamtiću” (I will remember) despite a write error. Tools were simulated, with no actual device control. Both models skipped memory searches; Gemma once confirmed a write without calling the tool. In five numerical examples documented in `gemma-iq.log` (internal log, not published) and `gemma-advanced.log` (internal log, not published), Gemma produced an incorrect initial result before correcting it, representing a potential streaming TTS risk, not a confirmed production incident.

### Conclusion and limitations
Gemma remains the primary model due to Serbian language quality. Speed alone is insufficient for selecting a voice assistant model. Operational confirmations must depend on validated tool results. Tests are not representative; repeated language and functional trials, standardized scoring, verification of all parameters and end-to-end HA testing are missing. Concurrent operation of both LLMs was not established. Whisper speed and behavior on human speech, including noise, dialects and varying microphone distance, were not measured.

### AI assistance and licenses
AI assistance: ChatGPT analysis and writing; Claude review; owner local experiments. Licenses: [CC BY 4.0](../../LICENSE) for original text/data, [MIT](../../LICENSE-CODE) for original code.


## FAQ

**Can Qwen4-35B-A3B run on 8 GB VRAM?** Yes, with CPU/GPU allocation and the documented configuration.

**How many tokens per second does Qwen deliver on RTX 3060 Ti?** Finalist D: median 45.56 tok/s in the documented test.

**Can Whisper run concurrently?** The joint test passed with minimum 942 MiB free VRAM; synthetic recordings were used.

**Is Qwen good at Serbian?** It failed the project criteria; this is not a general model assessment.

**Were tools tested in a real home?** No, they were simulated; tool selection was 6/8 for both models.

## Related studies

- [Study 001](../001-gemma4-26b-ollama-rtx3060ti/README.en.md) — complementary local-model results.
- [Study 003 (draft)](https://github.com/milano011/M.I.K.A.---Research/blob/studija-003-nacrt/publications/003-gemma4-26b-llamacpp-rtx3060ti/README.en.md) — Gemma runtime comparison, not formally published.

## How to cite

milano011. (2026). Qwen4-35B-A3B on llama.cpp with an 8 GB GPU (RTX 3060 Ti): ~45 tok/s, but Serbian language quality did not meet project criteria. M.I.K.A. Research, Study 002. https://github.com/milano011/M.I.K.A.---Research/blob/main/publications/002-qwen-35b-rtx3060ti/README.en.md
