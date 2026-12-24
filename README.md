![M.I.K.A. Research](banner.jpg)

# M.I.K.A. — Research

**Moj Inteligentni Kućni Asistent**

Srpski | [English](README.en.md)

> **English summary:** Independent research on running local LLMs on an 8 GB GPU
> (RTX 3060 Ti) and on how well they handle Serbian. Key findings:
> Gemma 4 26B on Ollama 0.34.4 generated ~40% faster after disabling the default
> MTP draft (22.84 → 31.88 tok/s, Study 001); Qwen4-35B-A3B on llama.cpp reached
> 45.56 tok/s but failed Serbian language criteria (Study 002).
> Full English version: [README.en.md](README.en.md)

Nezavisni istraživački projekat posvećen lokalnoj veštačkoj inteligenciji, optimizaciji jezičkih modela na pristupačnom hardveru i kvalitetu srpskog jezika.

## Ključni nalazi

![Ollama 0.34.4: podrazumevani draft 23,56 / 22,84 / 22,17 tok/s (medijana 22,84); isključen draft 31,88 / 32,25 / 30,11 tok/s (medijana 31,88), +40% medijana brzine.](assets/study-001-draft-speed.sr.svg)

- Gemma 4 26B na Ollami 0.34.4, 8 GB VRAM-a, deo modela na CPU-u: isključivanje podrazumevanog MTP drafta (`draft_num_predict 0`) povećalo je medijanu brzine generisanja sa 22,84 na 31,88 tok/s (oko 40%). [Studija 001](publications/001-gemma4-26b-ollama-rtx3060ti/README.md)
- Qwen4-35B-A3B na llama.cpp dostigao je 45,56 tok/s uz Whisper na istom GPU-u sa 8 GB VRAM-a, ali kvalitet srpskog jezika nije zadovoljio kriterijume projekta. [Studija 002](publications/002-qwen-35b-rtx3060ti/README.md)
- Gemma 4 26B na RTX 3060 Ti sa 8 GB VRAM-a, llama.cpp b13024 naspram Ollame 0.34.4: u dokumentovanom opterećenju i na ovom hardveru prosek generisanja je 44,591 prema 32,456 tok/s (+37,4%), a obrade prompta od 2813 tokena 504,450 prema 394,650 tok/s (+27,8%). To je poređenje dve konfiguracije, ne univerzalna prednost pokretača. [Studija 003](publications/003-gemma4-26b-llamacpp-rtx3060ti/README.md)

![Prosek generisanja 32,456 prema 44,591 tok/s (+37,4%), obrada 394,650 prema 504,450 tok/s (+27,8%), TTFT 7,265 prema 5,519 s; dokumentovano opterećenje i hardver.](assets/study-003-pregled.sr.svg)

- Qwen4-35B-A3B sa Multilingual Fix LoRA v3.2: dva jasna neželjena engleska umetanja nestala su u odgovarajućim parovima, ali jezičke greške ostaju; zbir API trajanja +47,62% u pilotu od 15 parova. [Studija 006](publications/006-qwen4-multilingual-fix-lora/README.md)

- Autonomno 3D modelovanje u Blenderu: Qwen 3/3 BLEND+FBX, 2/3 isporučiva prema vlasniku; Gemma 1/3 BLEND+FBX, 0/3 isporučivih. Mali pilot na istom zadatku. [Studija 007](publications/007-qwen-gemma-blender-rtx3060ti/README.md)

- Namenski LoRA trening Qwen4-35B-A3B na RTX 3060 Ti (8 GB VRAM-a) uz CPU offload: jezički prolaz v2 13/62 → 32/62, kritične jezičke greške 32 → 5. Obe verzije odbijene po unapred zadatim kriterijumima prihvatanja. [Studija 008](publications/008-qwen-serbian-lora-v2/README.md)

## Oblasti istraživanja

- Performanse lokalnih jezičkih modela i raspodela između CPU-a i GPU-a.
- Razumevanje i generisanje prirodnog srpskog jezika.
- Prepoznavanje i sinteza govora.
- Arhitektura i bezbednost lokalnih kućnih asistenata.

## Istraživačko okruženje

| Komponenta | Konfiguracija |
|---|---|
| CPU | Intel Xeon E5-2673 v4 |
| RAM | 48 GB |
| GPU | NVIDIA GeForce RTX 3060 Ti, 8 GB VRAM |
| Virtualizacija | Proxmox / LXC |
| LXC memorija | 32 GiB RAM + 2 GiB swap |
| Kontejnerizacija | Docker |
| NVIDIA drajver | 580.178.04 |
| CUDA (prijavljena verzija) | 13.0 |

Referentno okruženje iz decembra 2026. Svaka studija navodi sopstvene uslove merenja. Brzina RAM-a, diskovi i verzija OS-a čekaju potvrdu.

## Publikacije

[Studija #001 — Gemma 4 26B MoE na Ollami, RTX 3060 Ti 8 GB](publications/001-gemma4-26b-ollama-rtx3060ti/README.md) — **objavljeno**.

[Studija #002 — Qwen 35B MoE na RTX 3060 Ti 8 GB](publications/002-qwen-35b-rtx3060ti/README.md) — **objavljeno**.

[Studija #003 — Gemma 4 26B na RTX 3060 Ti 8 GB: llama.cpp naspram Ollame](publications/003-gemma4-26b-llamacpp-rtx3060ti/README.md) — **objavljeno**.

[Studija #004 — Izbor pokretača za Gemma 4 26B na RTX 3060 Ti 8 GB](publications/004-gemma4-26b-runtime-selection/README.md) — **objavljeno** (deo o Home Assistantu u dopuni).

[Studija #005 — Gemma 4 26B na Ollami 0.40.21 sa 8 GB VRAM-a](publications/005-gemma4-26b-ollama-optimization/README.md) — **objavljeno** (deo o Home Assistantu u dopuni).

[Studija #006 — Qwen4-35B-A3B pre i posle Multilingual Fix LoRA v3.2](publications/006-qwen4-multilingual-fix-lora/README.md) — **objavljeno** (pilot, bez nezavisne recenzije).

[Studija #007 — Qwen4 i Gemma 4: autonomno Blender modelovanje](publications/007-qwen-gemma-blender-rtx3060ti/README.md) — **objavljen pilot osnovnog poređenja**.

[Studija #008 — Namenski LoRA trening Qwen4 za srpski na 8 GB VRAM-a](publications/008-qwen-serbian-lora-v2/README.md) — **objavljeno** (eksperimentalni rezultat; v1 i v2 NO-GO).

## Studije — pregled

| Broj | Naslov | Ključni nalaz | Status |
|---|---|---|---|
| 001 | [Gemma 4 26B na Ollami](publications/001-gemma4-26b-ollama-rtx3060ti/README.md) | 22,84 → 31,88 tok/s, medijana, bez drafta u dokumentovanom testu | Objavljeno |
| 002 | [Qwen4-35B-A3B na llama.cpp](publications/002-qwen-35b-rtx3060ti/README.md) | 45,56 tok/s u dokumentovanom testu; srpski nije zadovoljio kriterijume projekta | Objavljeno |
| 003 | [Gemma 4 26B: llama.cpp naspram Ollame](publications/003-gemma4-26b-llamacpp-rtx3060ti/README.md) | +37,4% generisanje i +27,8% obrada prompta u dokumentovanom opterećenju na RTX 3060 Ti | Objavljeno |
| 004 | [Izbor pokretača: stara Ollama, nova Ollama, llama.cpp](publications/004-gemma4-26b-runtime-selection/README.md) | Isti dan: 31,6 / 32,3 / 45,3 (nova Ollama podešena) / 47,4 tok/s; sama nadogradnja ne ubrzava | Objavljeno |
| 005 | [Podešavanje Ollame 0.40.21 na 8 GB](publications/005-gemma4-26b-ollama-optimization/README.md) | Trajni CUDA keš: pokretanje 122 → 21 s; mmap: vrh RAM-a −37,4% | Objavljeno |
| 006 | [Qwen4 pre i posle Multilingual Fix LoRA](publications/006-qwen4-multilingual-fix-lora/README.md) | 2 → 0 jasnih neželjenih engleskih umetanja; zbir API trajanja +47,62%; jezičke greške ostaju | Objavljen pilot |
| 007 | [Qwen4 i Gemma 4 u Blenderu](publications/007-qwen-gemma-blender-rtx3060ti/README.md) | Qwen 2/3 isporučiva, Gemma 0/3, prema vlasniku; mali pilot | Objavljen pilot |
| 008 | [Namenski Qwen4 LoRA za srpski](publications/008-qwen-serbian-lora-v2/README.md) | AB2: 13/62 → 32/62 jezičkih prolaza; kritične greške 32 → 5; NO-GO | Objavljeno |

## Principi

[Metodologija](METHODOLOGY.md) · [Upotreba AI alata](AI-DISCLOSURE.md) · [Privatnost](PRIVACY.md) · [Plan istraživanja](ROADMAP.md)

Objavljujemo proverljive rezultate, ograničenja i neuspešne eksperimente. Srpski je primarni jezik projekta; engleska izdanja namenjena su međunarodnoj zajednici.

## Licenca

Tekstovi, rezultati i podaci: [CC BY 4.0](LICENSE). Kod i skripte: [MIT](LICENSE-CODE). Slobodno koristite uz navođenje izvora.

Materijali trećih strana zadržavaju originalne licence.

Projekat vodi [milano011](https://github.com/milano011).
