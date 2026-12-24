![M.I.K.A. Research](banner.jpg)

# M.I.K.A. — Research

**Moj Inteligentni Kućni Asistent (My Intelligent Home Assistant)**

[Srpski](README.md) | English

Independent research into local AI, language model optimization on accessible hardware, and Serbian language quality.

## Key findings

![Ollama 0.34.4: default draft 23.56, 22.84, 22.17 tok/s (median 22.84); disabled draft 31.88, 32.25, 30.11 tok/s (median 31.88), +40% median speed.](assets/study-001-draft-speed.en.svg)

- Gemma 4 26B on Ollama 0.34.4, 8 GB VRAM, partial CPU offload: disabling the default MTP draft (`draft_num_predict 0`) raised median generation speed from 22.84 to 31.88 tok/s (~40%). [Study 001](publications/001-gemma4-26b-ollama-rtx3060ti/README.en.md)
- Qwen4-35B-A3B on llama.cpp reached 45.56 tok/s alongside Whisper on the same 8 GB GPU, but Serbian output did not meet project criteria. [Study 002](publications/002-qwen-35b-rtx3060ti/README.en.md)
- Gemma 4 26B on an RTX 3060 Ti with 8 GB VRAM, llama.cpp b13024 vs Ollama 0.34.4: under the documented workload and on this hardware, mean generation was 44.591 vs 32.456 tok/s (+37.4%) and 2813-token prompt processing 504.450 vs 394.650 tok/s (+27.8%). This compares two configurations; it is not a universal runtime advantage. [Study 003](publications/003-gemma4-26b-llamacpp-rtx3060ti/README.en.md)

![Mean generation 32.456 vs 44.591 tok/s (+37.4%), processing 394.650 vs 504.450 tok/s (+27.8%), TTFT 7.265 vs 5.519 s; documented workload and hardware.](assets/study-003-pregled.en.svg)

- Qwen4-35B-A3B with Multilingual Fix LoRA v3.2: two clear unrequested English insertions disappeared in matched responses, but language errors remained; aggregate API duration +47.62% in the 15-pair pilot. [Study 006](publications/006-qwen4-multilingual-fix-lora/README.en.md)

- Autonomous Blender modelling: Qwen 3/3 BLEND+FBX and 2/3 owner-rated deliverable; Gemma 1/3 BLEND+FBX and 0/3 deliverable. Small single-task pilot. [Study 007](publications/007-qwen-gemma-blender-rtx3060ti/README.en.md)

- Targeted Qwen4-35B-A3B LoRA training on an RTX 3060 Ti (8 GB VRAM) with CPU offload: v2 language rubric passes 13/62 → 32/62, critical language errors 32 → 5. Both variants failed predefined acceptance gates. [Study 008](publications/008-qwen-serbian-lora-v2/README.en.md)

## Research areas

- Local LLM performance and CPU/GPU offloading.
- Natural Serbian language understanding and generation.
- Speech recognition and synthesis.
- Local home assistant architecture and security.

## Research environment

| Component | Configuration |
|---|---|
| CPU | Intel Xeon E5-2673 v4 |
| RAM | 48 GB |
| GPU | NVIDIA GeForce RTX 3060 Ti, 8 GB VRAM |
| Virtualization | Proxmox / LXC |
| LXC memory | 32 GiB RAM + 2 GiB swap |
| Containers | Docker |
| NVIDIA driver | 580.178.04 |
| CUDA (reported version) | 13.0 |

Reference environment as of December 2026. Each study specifies its own measurement conditions. RAM speed, storage and OS version await confirmation.

## Publications

[Study 001](publications/001-gemma4-26b-ollama-rtx3060ti/README.en.md): Gemma 4 26B MoE on Ollama, RTX 3060 Ti 8 GB — **Published**.

[Study 002](publications/002-qwen-35b-rtx3060ti/README.en.md): Qwen 35B MoE on an RTX 3060 Ti with 8 GB VRAM. **Published**.

[Study 003](publications/003-gemma4-26b-llamacpp-rtx3060ti/README.en.md): Gemma 4 26B on an RTX 3060 Ti 8 GB: llama.cpp vs Ollama. **Published**.

[Study 004](publications/004-gemma4-26b-runtime-selection/README.en.md): Choosing a runtime for Gemma 4 26B on an RTX 3060 Ti 8 GB. **Published** (Home Assistant section in an update).

[Study 005](publications/005-gemma4-26b-ollama-optimization/README.en.md): Gemma 4 26B on Ollama 0.40.21 with 8 GB of VRAM. **Published** (Home Assistant section in an update).

[Study 006](publications/006-qwen4-multilingual-fix-lora/README.en.md): Qwen4-35B-A3B before and after Multilingual Fix LoRA v3.2. **Published** (pilot, not independently reviewed).

[Study 007](publications/007-qwen-gemma-blender-rtx3060ti/README.en.md): Qwen4 and Gemma 4 autonomous Blender modelling. **Published baseline pilot**.

[Study 008](publications/008-qwen-serbian-lora-v2/README.en.md): Targeted Serbian LoRA fine-tuning of Qwen4-35B-A3B on 8 GB of VRAM. **Published** (experimental result; v1/v2 NO-GO).

## Studies at a glance

| No. | Title | Key finding | Status |
|---|---|---|---|
| 001 | [Gemma 4 26B on Ollama](publications/001-gemma4-26b-ollama-rtx3060ti/README.en.md) | 22.84 → 31.88 tok/s, median, without draft in the documented test | Published |
| 002 | [Qwen4-35B-A3B on llama.cpp](publications/002-qwen-35b-rtx3060ti/README.en.md) | 45.56 tok/s in the documented test; Serbian did not meet project criteria | Published |
| 003 | [Gemma 4 26B: llama.cpp vs Ollama](publications/003-gemma4-26b-llamacpp-rtx3060ti/README.en.md) | +37.4% generation and +27.8% prompt processing under the documented workload on RTX 3060 Ti | Published |
| 004 | [Runtime choice: old Ollama, new Ollama, llama.cpp](publications/004-gemma4-26b-runtime-selection/README.en.md) | Same day: 31.6 / 32.3 / 45.3 (new Ollama tuned) / 47.4 tok/s; upgrading alone does not speed things up | Published |
| 005 | [Tuning Ollama 0.40.21 on 8 GB](publications/005-gemma4-26b-ollama-optimization/README.en.md) | Persistent CUDA cache: start 122 → 21 s; mmap: peak RAM −37.4% | Published |
| 006 | [Qwen4 before and after Multilingual Fix LoRA](publications/006-qwen4-multilingual-fix-lora/README.en.md) | 2 → 0 clear unrequested English insertions; aggregate API duration +47.62%; language errors remain | Published pilot |
| 007 | [Qwen4 and Gemma 4 in Blender](publications/007-qwen-gemma-blender-rtx3060ti/README.en.md) | Qwen 2/3 owner-rated deliverable, Gemma 0/3; small pilot | Published pilot |
| 008 | [Targeted Qwen4 LoRA for Serbian](publications/008-qwen-serbian-lora-v2/README.en.md) | AB2: 13/62 → 32/62 language passes; critical errors 32 → 5; NO-GO | Published |

[Methodology](METHODOLOGY.en.md) · [AI disclosure](AI-DISCLOSURE.en.md) · [Privacy](PRIVACY.en.md) · [Roadmap](ROADMAP.en.md)

## License

Text, results and data: [CC BY 4.0](LICENSE). Code and scripts: [MIT](LICENSE-CODE). Free to use with attribution.

Third-party materials retain their original licenses.

Project lead: [milano011](https://github.com/milano011).
