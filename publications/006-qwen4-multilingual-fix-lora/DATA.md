# Data dictionary / Opis podataka

[Srpski](README.md) · [English](README.en.md)

`paired-metrics.csv` contains one row per paired prompt (15 rows, 30 responses). / Jedan red po uparenom upitu (15 redova, 30 odgovora).

| Column | Meaning / značenje |
|---|---|
| id | Study-local anonymized prompt ID / Anonimizovana oznaka upita |
| a_*, b_* | A: no adapter / bez adaptera; B: Multilingual Fix LoRA v3.2 |
| *_api_duration_ms | Recorded API request duration, integer milliseconds / Zabeleženo trajanje API zahteva u milisekundama |
| *_whitespace_units | Number of whitespace-separated units, not tokens / Broj jedinica odvojenih belinama, ne tokeni |
| *_finish | Recorded API finish reason / Zabeležen razlog završetka |
| *_ai_language_flag | 1 = at least one clear issue flagged by retrospective, unblinded AI review; 0 = no such flag, not a pass / 1 = bar jedna označena greška u retrospektivnom neslepom AI pregledu; 0 = bez oznake, ne znači ispravno |
| *_clear_unrequested_english_insertion | 1 = narrow category of unrequested English insertion into Serbian prose; 0 = no instance flagged / 1 = jasno neželjeno englesko umetanje u srpsku prozu; 0 = nije označen primer |

Full prompts and outputs are not distributed; exact short examples and limitations appear in both reports. The CSV is derived from the supplied record, not a full raw experiment log. / Puni upiti i odgovori nisu distribuirani; doslovni kratki primeri i ograničenja nalaze se u obe verzije izveštaja. CSV je izveden iz dostavljenog zapisa, nije kompletan sirovi log eksperimenta.

Arithmetic: sum durations divided by 1000 yields seconds; median is the middle of 15 sorted values; relative change = (B−A)/A × 100. / Zbir se deli sa 1000, medijana je srednja vrednost od 15 sortiranih vrednosti, relativna promena = (B−A)/A × 100.

License / Licenca: [CC BY 4.0](../../LICENSE).
