# Study 006 — Qwen4-35B-A3B before and after Multilingual Fix LoRA v3.2

[Srpski](README.md) | English

**M.I.K.A. Research · December 18, 2026 · v1.0 · Published pilot (not independently reviewed)**

## Abstract

In 15 paired Serbian prompts without and with an existing Multilingual Fix LoRA v3.2 adapter, all 30 responses ended with `stop`. Two clear, unrequested English insertions in base-model output disappeared from the corresponding adapter responses. However, grammatical, lexical and other errors remained common, while aggregate API request duration increased from **105.666 to 155.980 s (+47.62%)**. B was slower in 14 of 15 pairs. The adapter is not demonstrated to be a solution for natural standard Serbian in a local voice assistant. This is a small pilot without independent human language validation.

![Total duration of 15 requests: A 105.666 s; B 155.980 s; +47.62%.](timing.en.svg)

## 1. Aim and method

[Study 002](../002-qwen-35b-rtx3060ti/README.en.md) documented 45.56 tok/s in a different Qwen benchmark, but Serbian did not meet project criteria. This pilot asks whether an existing adapter improves output for the same 15 prompts (everyday assistance, translation, grammar, explanations and technical advice) with the same V1 system prompt. No custom adapter training was performed.

According to the [author's model card](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA), LPFchan Global v3.2 (GGUF F16, rank 37, around 17.67 MiB) suppresses unwanted output tokens. Serbian is listed in the Cyrillic group, not separately in the Latin group; v3.2 changes concern traditional Chinese script. It is not a dedicated Serbian grammar adapter. License according to the source: Apache-2.0. The exact used adapter revision and hash are unavailable.

| Item | Detail |
|---|---|
| Test date | December 18, 2026 |
| Model | Qwen4-35B-A3B, Unsloth UD-Q4_K_XL GGUF |
| Runtime | llama.cpp, context 16,384; exact build/digest not in available extract |
| GPU | RTX 3060 Ti 8 GB |
| Reference inventory | Xeon E5-2673 v4, 48 GB RAM, LXC 32 GiB + 2 GiB swap; driver 580.178.04, reported CUDA 13.0 (earlier inventory) |
| A | No LoRA |
| B | Multilingual Fix LoRA v3.2 |
| Design | 15 identical prompts, one answer per prompt per condition, isolated test without Strata |
| Evidence | Supplied terminal extract with individual responses, API request durations and finish reasons |

All 30 responses and individual durations were checked against the extracted record. We publish derived numeric data in [paired-metrics.csv](paired-metrics.csv) and selected short language examples. Full system prompt, prompts and responses are not public. Aggregate metrics can therefore be recalculated from the CSV, but full independent reproduction of the language evaluation is not possible from the public package.

## 2. Performance

| Metric | A — no LoRA | B — with LoRA | Difference / note |
|---|---:|---:|---|
| `stop` finish | 15/15 | 15/15 | All 30 |
| Sum of API request durations (s) | 105.666 | 155.980 | **+50.314 s (+47.62%)** |
| Mean (s) | 7.0444 | 10.3987 | +3.3543 s |
| Median (s) | 7.931 | 10.800 | +36.17% ratio of medians |
| Range (s) | 2.583–11.500 | 2.824–19.533 | 15 prompts per condition |
| Median of paired differences B−A (s) | — | — | +3.043 |
| B slower than A | — | 14/15 | SR13 only faster B |
| Whitespace-separated units | 1575 | 1724 | +9.46%; not model tokens |
| Minimum sampled free VRAM (MiB) | 1408 | 1398 | −10 MiB |
| TTFT, PP, TG tok/s, model-token counts | N/A | N/A | Unavailable |

The sum of individual A durations is 105.666 s; the final server summary displayed 105.66 s (difference 0.006 s). We use the sum of individual times. B matches the summary. B responses are longer in aggregate by whitespace-separated unit count. Increased aggregate duration **is not** a measured loss in token generation speed or evidence that the adapter alone caused it. VRAM minima are sampled values, not a measure of the adapter's allocation.

## 3. Language findings

No Cyrillic or Han characters were detected in the 15 A and 15 B responses. A contained two clear, unrequested English insertions in Serbian prose (SR02 and SR04); no instance of this narrow category was flagged in B. Intentional English quotations and technical terms were excluded. This does not mean that B is free of lexical distortions or that language switching is solved in general.

A retrospective, unblinded review by one AI tool flagged at least one clear grammatical, orthographic or lexical issue in **11/15 A and 10/15 B responses**. Eight pairs were flagged in both conditions, three A only, two B only and two neither. Labels are not human-validated, categories were not preregistered, and absence of a flag does not mean correctness or a semantic pass. These counts are not an overall quality score.

| Pair | A (no LoRA) | B (with LoRA) | Observation |
|---|---|---|---|
| SR02 | “possible je” | “kapice vode” | English insertion disappears; lexical error remains. |
| SR04 | “six-sided zvezdice” | “u oblacima koje” | English insertion disappears; agreement error remains. |
| SR05 | “Trebale bi mi merdevine” | “Treba mi za sitna popravka” | New case error after the preposition. |
| SR07 | “radni glagolski imenice” | “radni glagolski pridež” | Terminology improves; both change ‘poneo’ to ‘doneo’, altering meaning. |
| SR09 | “tvornik” | “instrumentalu” | Terminology improves; B still adds an unsupported explanation. |
| SR13 | “lakim putom” | “Bez truda i rada nema znanja i veštine.” | More natural wording in this pair. |
| SR14 | “forenicu ladice” | “Svaka alata” | Both show lexical or grammatical errors. |
| SR15 | “ne reaguješ preterano” | “želi da ti kažeš” | B introduces an incorrect construction. |

The examples are exact excerpts of generated responses, not recommended wording. SR07 in particular shows why surface-level lexical correction does not guarantee preservation of meaning.

## 4. Limitations and next steps

- Only 15 prompts on one model and machine, one pass per condition; no repeats, locked holdout, or blinded independent human assessment.
- No dated runtime-argument manifest for both conditions, full sampling settings, model/prompt hashes, precise adapter hash, controlled run order or evidence of identical cache and workload state.
- The public CSV permits recalculation of metrics, not independent language annotation of the full corpus.
- Cyrillic tasks, voice integration, Home Assistant, Blender and other languages were not evaluated here.
- Next: repeated runs with documented parameters and token-level metrics, blinded human assessment of Ekavian Serbian in Latin script, separate Cyrillic test set and locked holdout. Compare dedicated language training with token masking separately.

**Operational conclusion:** NO-GO for replacing Gemma with this LoRA configuration in voice mode, based on this pilot. Qwen remains a candidate for other tasks and targeted language improvement. The experiment and analysis of the available extract are complete; validation of the language effect remains open.

## 5. Data and disclosure

- [CSV: 15 paired measurements](paired-metrics.csv) · [Data dictionary](DATA.md) · [Project methodology](../../METHODOLOGY.en.md)
- The project owner initiated the experiment and approved publication. ChatGPT processed the record, checked calculations, conducted the retrospective AI language assessment, wrote the documentation and translated it. Additional Claude review did not take place because it was unavailable; no independent human peer review was conducted.
- [Base GGUF model](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) · [Multilingual Fix LoRA](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA)
- Text and derived data: [CC BY 4.0](../../LICENSE). Third-party materials and models retain their respective licenses.

## Follow-up research

[Study 008 — targeted Serbian LoRA fine-tuning](../008-qwen-serbian-lora-v2/README.en.md) documents two project-trained adapters using the same quantized Qwen base, separately from this third-party adapter experiment.
