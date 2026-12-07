# Methodology

[Srpski](METHODOLOGY.md)

For each experiment, record hardware, software versions, model identity and quantization, runtime parameters, inputs and raw outputs. Separate prompt processing speed, generation speed and end-to-end latency. Report repetitions and measurement conditions. Comparisons require comparable conditions.

## Required data for every measurement

- Measurement date.
- Hardware: CPU, GPU, VRAM, RAM; driver and CUDA version.
- Software: exact version or commit (e.g. llama.cpp build).
- Model: exact name, source (link), quantization.
- Parameters: context length, GPU layers, threads, batch size, temperature, top-p, seed.
- Exact system prompt and user prompt text, subject to mandatory anonymization before publication.
- Number of repetitions; report median and range (min–max).

## Serbian language evaluation

Serbian evaluation distinguishes grammar, naturalness, comprehension and answer accuracy. Human judgments are labeled subjective; AI assessments do not replace human validation.

Serbian is tested in both scripts, Cyrillic and Latin. Each test states the script of the prompt and of the answer, and records whether the model switches script unprompted. Speed comparisons also report token counts, since the same text in Cyrillic can require considerably more tokens than in Latin.

## Publication

Report limitations, failed attempts and upstream optimization credits. Never invent missing measurements. Review [privacy](PRIVACY.en.md) and distribution rights before publication.

A published study number is permanent and does not change.
