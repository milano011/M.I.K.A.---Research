# Study 007 — Qwen4-35B-A3B and Gemma 4 26B: autonomous Blender 3D modelling on an RTX 3060 Ti 8 GB

[Srpski](README.md) | English

**M.I.K.A. Research · December 18, 2026 · v1.0 · Published baseline pilot**

## Abstract

Two local LLMs were given the same task: autonomously model a kitchen cabinet, export it for KeyShot and render it. In three baseline attempts each, Qwen produced BLEND and FBX files in all three, Gemma in one. The project owner rated two Qwen results deliverable for further work in KeyShot, and one as needing a single structural correction. Gemma's only generated model was unusable. This is a small practical pilot comparing two working configurations, not isolated model capabilities. Complete numerical geometry reports and total times for each attempt are unavailable.

![Three baseline attempts per model: Qwen 2 deliverable, 1 needs correction; Gemma 0 deliverable, 1 unusable, 2 unfinished.](outcomes.en.svg)

## 1. Aim and task

Evaluate whether a local LLM with terminal access and Blender's Python API can turn a Serbian-language specification into a separate, organized, editable 3D model prepared for KeyShot, without manual modelling intervention during the initial attempt.

Reference object: a freestanding lower kitchen cabinet, 60 × 60 × 90 cm excluding handles, with a 10 cm plinth, 18 mm boards and fronts, 2 mm front gaps, 38 mm oak worktop, one full-width drawer, two doors, an internal divider and shelf. Three metal handles, matte white body and fronts, anthracite plinth. The task specifies 19 named parts, separate studio geometry, preview and final renders, a Python script, and BLEND/FBX export.

The protocol called for three independent baseline attempts (A) per model, in fresh conversations and empty project folders, with the same shared system prompt and workflow; up to 30 minutes per attempt and no interventions during A. A follow-up change (B) was attempted after each model's first run within the same conversation: width 80 cm, plinth 12 cm, total height unchanged at 90 cm. A was archived before B. The earlier developmental Q06 pilot is excluded from these six attempts.

## 2. Environment and method

| Item | Qwen | Gemma |
|---|---|---|
| Model | Qwen4-35B-A3B, UD-Q4_K_XL GGUF | Gemma 4 26B-A4B MoE, Q4_K_M |
| Runtime | llama.cpp, vision mode with BF16 projector | Ollama, V3 test configuration |
| Context | 32,768 | 32,768 (confirmed load) |
| GPU | RTX 3060 Ti 8 GB | RTX 3060 Ti 8 GB |
| Additional | MoE cache 1024 MiB, CPU share 0.96 | Detailed effective weight allocation unconfirmed |
| Blender | bpy 4.5.18 LTS | bpy 4.5.18 LTS |

Reference host: Xeon E5-2673 v4, 48 GB RAM. Both models used the same Blender worker, terminal tool and shared workflow for script creation, preview, correction, export and display; the LLMs did not run concurrently. Generated code executed locally. A shared export script was designed to export only model geometry, bake procedural materials and reimport FBX for export checks. A synthetic reference model was imported into KeyShot before comparison and its texture was visible. This does not guarantee correctness of all subsequent generated exports.

All six A folders were archived with reported successful SHA-256 manifest verification; the owner then reviewed the four results containing BLEND/FBX under neutral labels without model names. The label-to-attempt mapping was confirmed after evaluation. Criteria: construction, part arrangement, visual review and practical KeyShot usability; three categories: deliverable, one correction, or unusable. Attempts that never produced a model are recorded separately. “Deliverable” is the owner's judgment for further work, not certified geometric compliance.

## 3. All baseline attempts

| Attempt | BLEND + FBX | Texture directory | Owner rating / outcome | Observation |
|---|---|---|---|---|
| Q-A01 | Yes | Yes | One correction | Divider extends into the drawer space. |
| Q-A02 | Yes | Yes | Deliverable | Good geometry; wood appearance needs refinement. |
| Q-A03 | Yes | Yes | Deliverable | Good geometry; wood appearance needs refinement. |
| G-A01 | Yes | No | Unusable | Narrow drawer, incomplete divider and no visible texture. |
| G-A02 | No | No | Unfinished | Invalid JSON tool argument; empty SPEC and build files. |
| G-A03 | No | No | Unfinished | Attempted unavailable Blender CLI instead of available bpy; no BLEND/FBX. |

Texture directory indicates directory presence in the archive, not verified texture correctness or completeness.

| Metric | Qwen (n=3) | Gemma (n=3) |
|---|---:|---:|
| BLEND and FBX generated | 3/3 | 1/3 |
| Owner-rated deliverable | 2/3 | 0/3 |
| One correction | 1/3 | 0/3 |
| Generated but unusable | 0/3 | 1/3 |
| No BLEND/FBX | 0/3 | 2/3 |

Neutral mapping confirmed by the owner's terminal output on December 18, 2026: MODEL-1 → Q-A02, MODEL-2 → G-A01, MODEL-3 → Q-A03, MODEL-4 → Q-A01. The evaluator is the project owner and KeyShot user, not an independent reviewer. Practical usability, not merely file presence, determined the preferred model.

## 4. Follow-up change B

Qwen: the modification request was rejected at 32,849 tokens against the 32,768 limit, before further modelling. Gemma: modified BLEND, FBX and renders were saved; the model reported 80 cm width, 12 cm plinth and 90 cm height, but actual dimensions were not verified. The owner rated the modification visually poor; the model displaying the render was not confirmed. Neither configuration demonstrated an acceptable completed B modification. Baseline A counts remain separate.

## 5. Limitations

- One object, three baseline attempts and one modification attempt per model; not representative of all 3D workloads.
- The comparison concerns entire model/runtime/tool configurations. It does not isolate model weights.
- Individual numerical R3 helper-validator reports for these models, full dimensional checks, complete conversations, effective sampling and total times for all attempts are unavailable in the publication evidence. No comparable time-to-deliverable or comprehensive peak VRAM measurements. No speed-up percentages or final numerical geometry scores are inferred.
- Visual/practical ratings by one user, blinded using neutral labels rather than an independent expert panel.
- Full scripts, models, prompts, renders and raw private logs are not distributed; the [CSV](attempts.csv) gives numeric and categorical outcomes for all six attempts, not a full reproducibility package.
- Planned reasoning optimization tests and more complex real-world objects are outside this pilot.

## 6. Conclusion

In this baseline pilot, Qwen is the more successful configuration for autonomous modelling of the specified cabinet: two of three results were rated deliverable, the third requires one correction. Gemma did not produce a usable result in this set. Both systems struggled with follow-up changes; textures and geometry still require checks for professional use.

Qwen is the preferred candidate for subsequent 3D experiments, but this does not establish superiority for every task, particularly natural Serbian speech (see [Study 006](../006-qwen4-multilingual-fix-lora/README.en.md)).

## 7. Disclosure

The owner specified the task, ran the experiments, rated the models and authorized publication. Claude contributed to protocol design and the common export workflow; ChatGPT contributed to planning, preparation, analysis, documentation verification and translation. Codex technically reviewed earlier validator candidates, not this final study finding. Additional Claude review of the final manuscript was not performed due to unavailability; no independent peer review took place.

[Data: all six A attempts](attempts.csv) · [Methodology](../../METHODOLOGY.en.md) · [Privacy](../../PRIVACY.en.md) · [CC BY 4.0](../../LICENSE).
