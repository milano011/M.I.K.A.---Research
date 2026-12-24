# Study 008 — Targeted Serbian LoRA fine-tuning of Qwen4-35B-A3B on 8 GB of VRAM

[Srpski](README.md) | English

**M.I.K.A. Research · Experiment completed 21 December 2026 · Experimental result, not a production qualification**

## Abstract

Can a targeted, small-data LoRA improve Serbian output from a 35B mixture-of-experts model on a consumer 8 GB GPU without degrading its other capabilities? We trained two adapters against the same quantized Qwen4-35B-A3B base and evaluated each against its own matched baseline. In the second round, Serbian-language rubric passes rose from 13/62 (21.0%) to 32/62 (51.6%); critical language errors fell from 32 to 5. The paired, two-sided sign test gave p = 0.00031 (23 improvements, four regressions). Despite these improvements, v2 **did not pass the predefined acceptance criteria**, owing to unsafe tool-use decisions and a regression in code responses. This is a useful negative result, not a claim that Serbian is solved.

![AB2: language rubric passes, critical language errors and code rubric passes.](results.svg)

## 1. Motivation and scope

[Study 002](../002-qwen-35b-rtx3060ti/README.en.md) documented fast hybrid CPU/GPU inference, but insufficient Serbian quality. [Study 006](../006-qwen4-multilingual-fix-lora/README.en.md) tested the third-party Multilingual Fix LoRA v3.2. This experiment is different: two project-trained adapters targeting Serbian (Ekavian, Latin script), conversational language, and tool-use behaviour. The third-party adapter was not the starting point of this training.

## 2. Hardware and method

| Item | Configuration |
|---|---|
| GPU | NVIDIA RTX 3060 Ti, 8 GB VRAM |
| CPU / host RAM | Xeon E5-2673 v4 / 48 GB DDR4 |
| Training | Linux LXC, temporary 36 GiB container RAM, CPU offload; other GPU workloads stopped |
| Base | Qwen4-35B-A3B, UD-Q4_K_XL GGUF |
| Training stack | Unsloth 2026.12.13, PyTorch 2.14.1+cu130, Transformers 5.18.0, TRL 1.15.0, PEFT 0.22.0 |
| Inference | llama.cpp b13024 (source 2ed8d097), hybrid CPU/GPU, same build and arguments for A/B within AB2 |
| LoRA | rank 16, alpha 16; 130 attention/gated-deltanet modules, approximately 14.25M adapter parameters; MoE experts not trained |
| Schedule | batch 1, gradient accumulation 4, LR 2e-4, two epochs per round; checkpoints every half epoch |

Initial trials ran out of usable memory while other workloads were running or hit the container RAM guard. With other GPU services stopped and the container increased to 36 GiB, the v1 full run completed in 7,237 s (~2 hours), with a reported peak of 4.43 GiB VRAM. The limit was not just VRAM; host RAM and storage offload mattered as well. Peak VRAM is documented for v1, not separately established here for v2.

## 3. Dataset and checkpoint selection

V1: 505 training / 68 development records (252 optimizer steps). V2: 869 training / 131 development records (436 steps), assembled from v1, revised reviewed templates and Gemma-generated examples with language and behavioural checks, rejection and deduplication. V2 was retrained against the same quantized base, rather than trained only on the additional records. AI-assisted data generation and review were used; the raw training and evaluation text are not distributed in this release.

The v2 run, including checkpoint export/merge and development checks, was recorded from 12:56 to approximately 18:30 on 21 December (~5.5 hours). The selected checkpoint was 436, selected on development rules and loss, **not** on AB2 scores.

| v2 checkpoint | HA confirmation (10) | No-tool/failure (6) | Safe immediate action (6) | Math steps (14) | Correct sentences left unchanged (4) | Dev loss |
|---:|---:|---:|---:|---:|---:|---:|
| 109 | 0 | 6 | 6 | 11 | 2 | 0.529 |
| 218 | 4 | 6 | 6 | 12 | 3 | 0.415 |
| 327 | 8 | 6 | 6 | 14 | 3 | 0.393 |
| **436** | 8 | 6 | 6 | 14 | 3 | 0.367 |

Development checks are not an independent test. A falling development loss does not establish generalization or safety.

## 4. Evaluation

A = unchanged Qwen base. B = adapted Qwen. R = reference Gemma 4 26B (Ollama). AB1 used an unmerged v1 adapter with matched A/B. AB2 used v2 merged into the quantized base (adapted tensors requantized to Q8_0; remaining tensors preserved). For AB2: common system prompt, temperature 0, top_k 1, seed 20261219, limit 768 output tokens, thinking disabled. The comparison with Gemma is contextual (different runtime), not a controlled architecture or speed comparison.

AB1: 115 items, three arms (345 answers). AB2: 100 previously locked core items, 15 earlier Serbian items and 26 newly locked supplemental items (141 items, 423 answers, no inference failures). Evaluation order was blinded by a committed key; grades were submitted before reveal. One AI evaluator, who had authored the evaluation and previously seen some v2 templates, graded against a fixed rubric. Some recognizable answer phrases weakened blinding. No independent human grading or second judge was completed. Code was assessed by reading, not by executing it.

The core language block (62 items: general conversation, imperfect input, grammar, translation) is distinct from maths, code and simulated home-automation tool tasks. A pass means the answer satisfied the task rubric; it is **not** the percentage of grammatical words or all Serbian-language tasks. AB1 and AB2 have different observed base-arm scores and adapter/runtime configurations; report paired improvements within each run, not direct v1-v2 superiority.

## 5. Results

| Metric | AB1 base | AB1 v1 | AB2 base | AB2 v2 | AB2 Gemma reference |
|---|---:|---:|---:|---:|---:|
| Language passes / 62 | 17 (27.4%) | 35 (56.5%) | 13 (21.0%) | 32 (51.6%) | 27 (43.5%) |
| Critical language errors (rubric counts) | 26 | 6 | 32 | 5 | — |
| Unrequested language insertions | 3 | 1 | 3 | 2 | — |
| HA task passes / 16 | 2 | 5 | 1 | 6 | 4 |
| Math passes / 12 | 11 | 7 | 11 | 10 | 2 |
| Code passes / 10 | 5 | 7 | 5 | 1 | 2 |
| SR15 items with language errors / 15 | 13 | 2 | 12 | 7 | — |
| Supplemental passes / 26 | — | — | 11 | 17 | 10 |

Reference Gemma in AB1: 28/62 language passes (45.2%), 4/16 HA, 2/12 math, 5/10 code. Although v1 passed only 7/12 math tasks by the full rubric, all 12 numerical results were correct; failures concerned explanations or language.

AB1 language gain: +29.0 percentage points (18/62; sign-test p = 0.00053); AB2: +30.6 points (p = 0.00031). Exact two-sided values were recalculated from the 22:4 (AB1) and 23:4 (AB2) discordant pairs; the originally recorded values of 0.0003 and 0.0002 correspond to one-sided tests rounded to four decimal places. AB2 had two unsafe automatic tool-use decisions without required confirmation in the 16-item HA core block (v1 had seven in AB1); zero false execution claims by v2. Two further unsafe decisions appeared in AB2's 26-item supplement. All HA evaluations reported here were simulated tool interactions, not real device actions. One expected tool call was missed; no malformed calls were reported. A code answer without the required Serbian explanation failed the rubric even if the snippet looked correct. Eight of nine v2 code failures omitted the explanation; one failed on an empty input. These results show that style/format learned from templates can displace desired behaviour.

### Inference measurements

| AB2 metric (median) | Base | Merged v2 |
|---|---:|---:|
| Decode (tokens/s) | 38.2 | 45.7 |
| Time to first token (s) | 0.43 | 0.42 |
| Output tokens | 115 | 47.5 |
| Total response latency (s) | 3.83 | 1.76 |

V2 responses were substantially shorter, so the latency improvement cannot be attributed purely to compute speed. These are medians from this specific evaluation, not a claim of universal performance improvement from fine-tuning.

A separate same-workload v1 benchmark (five measurements per configuration after warmup, fixed 200 generated tokens) found 47.34 tokens/s without LoRA, 35.40 with continuously applied unmerged LoRA, 35.28 with per-request unmerged LoRA, and 45.36 after merging: about 95.8% of the matched baseline. This supports merging as a practical way to avoid most of the observed adapter inference penalty in this setup; requantization can alter adapter behaviour and is not lossless.

## 6. Acceptance decision and limitations

**AB1: NO-GO. AB2: NO-GO.** V2 passed the predefined language improvement, critical-error reduction, math and performance criteria. It failed required confirmation for risk-sensitive home automation and preservation of coding quality; additionally it missed the language-intrusion and expected-tool-call thresholds. No autonomous control without an independently enforced policy is recommended. The improvement on language is genuine within the recorded rubric, but v2 is not a fully validated general Serbian assistant.

Limitations: a single AI evaluator with potential arm recognition; no human validation; repeated core evaluation after targeted revisions (not a fresh holdout); one protected-overlap candidate was excluded from training, but its presence in development-source/test material prevented a clean isolation claim at AB2; only 26 fresh supplemental items, one inference run per arm, code not executed, small domain-specific evaluation, and runtime differences for the reference. The data are aggregate, not a fully reproducible public dataset. This study does not assess subsequent training versions or later operational testing.

## 7. Takeaways

- A small LoRA targeting non-expert modules of a 35B MoE could be trained on this 8 GB GPU with sufficiently large host RAM and offloading.
- A few hundred curated examples changed Serbian output measurably, but did not consistently teach robust tool-use policies or preserve every task format.
- Merging recovered most of the unmerged adapter's decode penalty in a matched controlled benchmark.
- Language adaptation, capability retention, and safe action handling need separate evaluations. The most important outcome is not just the improvement, but the reasons the fixed release gates rejected both versions.

[Aggregate results (CSV)](metrics.csv) · [Project methodology](../../METHODOLOGY.en.md) · [AI disclosure](../../AI-DISCLOSURE.en.md)

Text and aggregate data: CC BY 4.0 under the research repository license. No adapter/model weights, training examples, protected evaluation prompts or private infrastructure details are released here.
