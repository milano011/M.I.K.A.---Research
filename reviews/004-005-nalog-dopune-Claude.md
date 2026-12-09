# Studije 004 i 005: revizija radnog paketa i nalog za dopune (Claude, 9.12.2026)

Pregledano: `MIKA-004-005-SANITIZED-REVIEW.zip` (77 fajlova; `runs.csv` 514 redova, `memory.csv` 69, `functional.csv` 333, `env-diff.csv`, `versions.txt`, `config/`, `SHA256SUMS`, `SOURCE-SHA256SUMS` za 14 izvornih arhiva).
Status: interno. Paket se **ne stavlja na granu** dok se ne završe tačke A–D ispod. Ništa se ne spaja u `main`.

## Rezultat provere

**Integritet:** svi fajlovi prolaze `SHA256SUMS`. SHA256 završnog funkcionalnog paketa (`6b5482fc…`) poklapa se sa onim koji je Claude ranije video.

**Privatnost: PASS.** Nema adresa, putanja na hostu, imena hostova, tajni, imena ukućana ni prostorija. Putanje su zamenjene sa `<REDACTED_PATH>`. Imena arhiva sadrže PID; to nije privatni podatak, ali se u objavljenom paketu mogu skratiti.

**V2/V3 diff: PASS.** Od 11 sačuvanih ključeva runner env-a jedina razlika je `LLAMA_ARG_LOAD_MODE` (V2 `none`, V3 odsutan). Ograničenje: poređen je samo sačuvan env, ne ceo env procesa (README to tačno navodi).

**Unakrsna provera sa `verified-summary.csv`:** većina vrednosti se poklapa (J1/J2, W1–W4, D3 HA00 ponovno učitavanje, A HA `load_duration`, V2/V3 vrh memorije, PSI u 3c, hladni PP, C2 min free 1443, C0 → C1 PP +32,4%, zbir testa ponavljanja). Pronađene su i **greške u Claudeovom sažetku** (ispravljene u `data/004-005/verified-summary.csv`, oznaka ISPRAVKA 9.12):
1. D3 45,26 i B 47,39 tok/s su iz **faze 2b** (Whisper učitan prvi), a ne iz 2c. D3 44,84 je iz faze 2 (LLM učitan prvi), a ne „obrnuti redosled".
2. V3/V2 TG = **0,996** (medijane 43,52 / 43,69), a ne 1,004: V3 je 0,4% sporiji, ne brži.
3. shmem: V2 **14,27 GiB**, V3 **0,05 GiB** (ranije 14,36 i 0,14). Ranije vrednosti nisu nađene u paketu.
4. HA TTFT posle prvog zahteva (3c-repeat, 11 zahteva po varijanti): V2 medijana **0,754 s**, max **2,632 s**; V3 **0,813 s**, max **1,204 s**.
5. B referenca 47,39 je iz 2b; B nije meren u 3c.
6. D3 „min free 1546 MiB uz Whisper" nije nađen u paketu (paket ima 1866–1978). Status OTVORENO.

**Novi nalazi iz paketa koji moraju u rukopis:**
- U završnom paketu V3 ima **PSI memory full 3,40% pri učitavanju** i vrh memorije **17,0 GiB** na kraju (3c-repeat: 0% i 14,07). Tvrdnja „V3 bez pritiska memorije" mora se ograničiti na rad posle učitavanja.
- Studija 004 je potvrđena podacima: na isti dan C0 (0.40.21 automatski) 32,25 tok/s ≈ A 31,56, a B 47,35. Ollama 0.40.21 je brza tek sa podešavanjima (C2 46,02).
- C3 runner ima i blob `491f38…` (MTP/draft). Navesti da je C3 varijanta sa draftom.

## Nalog za dopune i korekcije (ChatGPT)

### A. Pripadnost studijama (odluka Claudea, Milan može da promeni)
1. **Studija 004:** `Study004-phase1`, `Study004-clean`, `Study005-phase0` (provera slike) i iz `Study005-phase1` samo varijante **A, B, C0** (isti dan, polazno stanje). Kolonu `study` u tim redovima postaviti na `004`.
2. **Studija 005:** iz `Study005-phase1` varijante **C1, C2, C3**, zatim faze 1b, 2, 2b, 2c, 2d, 3b, 3c, 3c-repeat, final i repeat.
3. Fazu `3` preimenovati u `3b` (po dokumentaciji).

### B. Ispravke u `runs.csv`
1. **Nevažeći redovi:** `r2-A-p2-0..2` imaju `evaluated_prompt = 5` (prompt iz keša), a grupa je PP od 2813 tokena. Označiti `valid = False` sa razlogom. Proveriti sve PP grupe po pravilu `evaluated_prompt == total_prompt`.
2. **Kolona `valid`** je prazna u 157 redova. Popuniti za sve (True/False + `invalid_reason`).
3. **Oznaka „warm" je pogrešna** za prvi zahtev od 850 tokena posle učitavanja Ollama varijanti (TG ≈ 11–15, PP ≈ 8,5 zbog hladnog JIT keša). Dodati kolone:
   `first_request_after_load` (da/ne), `jit_cache_state` (hladan/topao/nepoznat), `container_fresh` (da/ne), `prompt_cached` (`evaluated_prompt < total_prompt`), `whisper_loaded` i `load_order` (llm_first/whisper_first/nepoznato).
4. **Nedostaju HA04-tool redovi** u 3c i 3c-repeat (postoje u `memory.csv`). Dodati.
5. Zadržati sirove vrednosti; ne zaokruživati. Jedinice navesti u zaglavlju README-a (već delimično).

### C. Nove tabele
1. **`startup.csv`** iz runner logova (samo brojevi i oznake, bez teksta loga): `load_mode` iz loga, trajanje praznog zagrevanja, `llama-server started in`, trajanje prvog bloka prompta, brzina prvih 100 tokena, bafer CUDA_Host / CPU_Mapped / CUDA0 (MiB), MoE keš (MiB). Za W1–W4, J1–J2, V2, V3 (3c-repeat i final) i D3 (3b). Time se zamenjuju vrednosti iz Claudeovog sažetka koje sada nemaju izvor u paketu (W1 96,6 s, W3 ≈ 100 s, W2 1,9 s, J1 103 s, J2 2,5 s, prvi blok 87,2 s, prvih 100 tokena 3,7 tok/s, V2 CUDA_Host 14557 MiB, V3 CUDA0 2459 MiB).
2. **`stt.csv`:** min free VRAM uz Whisper po dužini govora (uključujući 32,9 s), da bi se potvrdila ili odbacila vrednost 1546 MiB.

### D. `functional.csv`
1. **Završni paket (`final`, 126 redova):** `auto_label` i `manual_label` su prazni. Upisati ishod konačnog odgovora iz Milanove ocene (samo oznaka: ispravno / lažna potvrda / prazno / bez alata), bez teksta odgovora. Očekivano prema reviziji: lažne potvrde A: HA03 i TC02; V3: HA02; B: nijedna.
2. **Test ponavljanja (`3-repeat`, 140 redova):** automatske oznake se slažu sa revizijom (A: 53 / 6 / 5 / 6; V3: 48 / 10 / 8 / 4 za ispravno / prazno / za pregled / sumnja na lažnu). `manual_label` je prazan. Potrebna je ručna ocena **13 redova „za pregled"** (A 5, V3 8) i potvrda **10 „sumnja na lažnu"** (A 6, V3 4). Ocenjuje Milan (ili Claude na anonimizovanom tekstu); u CSV ide samo oznaka.
3. Dodati kolonu `false_confirmation_possible` (da/ne) po slučaju, da imenilac za stope bude jednoznačan.
4. Dodati uzorkovanje po redu: temperatura, `seed` da/ne, put (Ollama HA / sintetički / B OpenAI-jinja).

### E. `versions.txt`
Sada sadrži samo digest slike i hash-eve referenciranih blobova. Dodati:
1. verziju Ollame za svaki kontejner (`ollama --version` ili oznaka slike) i potvrdu da digest `0d86bde2…` jeste 0.40.21;
2. digest produkcijske slike 0.34.4;
3. build i commit llama.cpp za B (b13024, `2ed8d0971`) i build ugrađenog runnera u 0.40.21;
4. identitet modela: ime i manifest `mika-fast:latest`, koji blob je model (`a8bdd07a…`), koji projektor (`7e78b02d…`), koji draft/MTP (`491f38…`), kvantizacija; SHA256 GGUF-a nezavisno izračunat za glavni model.

### F. `memory.csv`
1. Dodati kolonu `stage` (load / warm / HA / unload) i jedinicu u zaglavlje (bajtovi).
2. Napomenuti da je `cgroup_peak` kumulativan; za tabelu u rukopisu koristiti vrh po fazi i varijanti, ne po zahtevu.
3. Uključiti V3 iz završnog paketa (PSI 3,40% pri učitavanju, vrh 17,0 GiB) pored 3c-repeat.

### G. `config/`
1. U `B-runner.txt.env` (final) postoji prazan red `--threads ` (duplikat bez vrednosti, artefakt filtera). Ispraviti.
2. V3 argv sadrži `--no-jinja --chat-template chatml` i `-b 512 -ub 512`: to je interni način pokretanja runnera u Ollami (Ollama sama renderuje prompt). Navesti u README-u da to nije ručno podešavanje.
3. Za B u završnom paketu nedostaje `runner-env` (ima samo argv). Dodati ako postoji, ili navesti da ga nema.

## Kriterijum spremnosti paketa za granu
- A–G završeno; `valid` popunjen svuda; nijedan red sa keširanim promptom u PP ili sa hladnim JIT-om u „warm" statistici.
- Svaka vrednost iz `verified-summary.csv` sa statusom POTVRDJENO ili ISPRAVKA ima red u paketu iz kog se dobija (ChatGPT dodaje kolonu `summary_ref` ili kratku tabelu izvora).
- Ručne oznake funkcionalnih testova upisane i potvrđene od Milana.
- Ponovna provera privatnosti i nov `SHA256SUMS`.
- Paket ide Claudeu na završnu proveru, pa tek onda na granu (u `data/004-005/`).

## Šta ostaje van paketa (i van ove grane)
Tekstovi HA odgovora, runner logovi, promptovi sa entitetima, privatni `review.json`, putanje i imena hostova.
