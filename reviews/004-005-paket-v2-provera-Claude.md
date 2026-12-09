# Studije 004 i 005: završna provera radnog paketa v2 (Claude, 9.12.2026)

Paket: `data/004-005/paket-v2/` (runs 520 redova, memory, functional, startup 183, stt 35, env-diff, versions, config 69 fajlova, SHA256SUMS za sve, SOURCE-SHA256SUMS za 14 arhiva).

## Rezultat: PRIHVAĆENO za rad na rukopisima (kvantitativni deo)
- Kontrolni zbirovi: svi OK. Privatnost: PASS (ponovljeno skeniranje: bez adresa, putanja, hostova, tajni, imena).
- Nalog A (pripadnost): urađeno. 004 = Study004-phase1/clean + A/B/C0 iz Study005-phase1; 005 = ostalo. Faza 3 → 3b.
- Nalog B: `valid` popunjen u svim redovima (6 False sa razlogom); nijedan PP red sa keširanim promptom u statistici; dodate kolone prompt_cached, first_request_after_load, jit_cache_state, container_fresh, whisper_loaded, load_order, warm_statistics_eligible; HA04-tool dopunjen.
- Nalog C: `startup.csv` i `stt.csv` dodati. **Vrednost 1546 MiB je potvrđena**: D3, faza 2b, govor 32,85 s. Startup vrednosti se slažu sa revizijom (W1 prazno zagrevanje 96,58 s; J1 `server started` 122,03 s; J2 20,75 s).
- Nalog D: dodate kolone false_confirmation_possible, temperature, seed, tool_path.
- Nalog E: verzije upisane kao metapodaci; ugrađeni runner 0.40.21 prijavljuje `1.1.0-dev`, commit `59b716523`.
- Nalog G: `--threads` duplikat ispravljen; interni argv Ollame objašnjen u README-u paketa.

## Napomene za rukopis
- `empty_warmup_to_image_cap` je razlika vremenskih oznaka, ne direktno logovano trajanje. Zato J1/J2 iznose 101,9 / 1,13 s, a ne 103 / 2,5 s iz ranije revizije (druga granica merenja). U rukopisu koristiti vrednosti iz paketa i navesti definiciju.
- W2/W4 logovi sadrže i prethodne događaje; ne brojati ih kao nezavisna ponavljanja.
- `warm_statistics_eligible` nije potpuna klasifikacija: TG/PP tabele praviti samo iz redova sa `valid = True`, `prompt_cached` u skladu sa metrikom i bez `first_request_after_load = True`.
- Bafere za 3c i final (V2 CUDA_Host 14557 MiB, V3 CUDA0 2459 MiB) Claude je video u sirovoj arhivi 3c-repeat; u paketu ih nema. U rukopisu ih navesti uz izvor „revizija sirove arhive", ili ih ChatGPT doda u startup.csv.

## Preostalo (ne blokira pisanje brzinskog i memorijskog dela)
1. **Ručne oznake funkcionalnih testova (Milan):** završni paket (126 redova) i test ponavljanja (13 „za pregled", 10 „sumnja na lažnu"). Tekstovi su u privatnom direktorijumu na serveru, van arhiva; u CSV ide samo oznaka. Blokira funkcionalni odeljak i odluku o migraciji.
2. **Nezavisni SHA256 GGUF modela i digest produkcijske slike 0.34.4** (samo čitanje na serveru). Blokira odeljak o reprodukciji.
3. Imenilac stopa lažnih potvrda iz kolone `false_confirmation_possible` proveriti pri pisanju.

## Sledeće
ChatGPT piše nacrt 004 i 005 (SR) iz `paket-v2/`, sa praznim mestom za funkcionalni odeljak dok se ne upišu ručne oznake. Nacrti idu Claudeu na reviziju. Ništa se ne spaja u `main`.
