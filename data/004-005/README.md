# Podaci za studije 004 i 005 (radna grana, nije objavljeno)

Status 9.12.2026 (23:45): **radni paket v2 je u `paket-v2/`**, proveren od Claudea (privatnost, kontrolni zbirovi, unakrsna provera brojki). Kvantitativni deo (brzina, memorija, startup, STT) je spreman za rukopis. Funkcionalni deo čeka ručne oznake. Status ispod je istorijski.

Ranije: **paket je bio nepotpun.** Pojedinačna merenja (`runs.csv`, `memory.csv`, `versions.txt`, `config/`, `SHA256SUMS`) još nisu napravljena, jer završne sirove arhive nisu dostupne u Claudeovoj radnoj sesiji. Šta tačno nedostaje i kako se predaje: `reviews/004-005-paket-podataka-status-Claude.md`.

## Šta je ovde sada
- `verified-summary.csv`: zbirne vrednosti koje je Claude video u sirovim arhivama tokom revizija 9.12.2026, ili koje su preuzete iz izveštaja (kolona `status`).
  - `POTVRDJENO`: Claude je video vrednost u sirovoj arhivi (log, JSON).
  - `IZ_IZVESTAJA`: broj iz ChatGPT izveštaja; sirova arhiva nije predata Claudeu.
  - `PROCENA`: izračunato, nije mereno.
  - `OTVORENO`: vrednost postoji, ali dodela ili uslovi nisu potvrđeni.
  - `n = unknown`: broj ponavljanja nije zabeležen u reviziji; preuzima se iz sirovih podataka.

- `ISPRAVKA 9.12` / `NOVO 9.12` u napomeni: vrednost je ispravljena ili dodata posle unakrsne provere sa radnim sanitizovanim paketom (ChatGPT ekstrakcija iz 14 arhiva); paket još nije konačan.

**Upotreba:** `verified-summary.csv` služi samo za unakrsnu proveru. Tabele i grafikoni u rukopisima prave se isključivo iz `runs.csv` i `memory.csv` kad budu predati i provereni.

## Planirani sadržaj (po fazi)
1. `runs.csv`: faza, varijanta, ponavljanje, redosled, kontejner svež/isti, JIT keš prazan/pun, prompt tokeni (obrađeni i keširani odvojeno), generisani tokeni, TTFT (s), PP (tok/s), TG (tok/s), `load_duration` (ms), ponovno učitavanje (da/ne), min free VRAM (MiB), Whisper (da/ne, trajanje govora).
2. `memory.csv`: varijanta, vrh cgroup (GiB), anon/file/shmem, PSI memory some/full avg10 max, LXC swap delta.
3. `functional.csv`: slučaj (opšta kategorija), pokretač, ponavljanje, izabran alat (tačno/netačno), ishod konačnog odgovora (ispravno / lažna potvrda / prazno), uzorkovanje (temperatura, seed da/ne).
4. `versions.txt`: verzije, image digest, build/commit, naziv i SHA256 GGUF-a, efektivni parametri modela.
5. `config/*.env`: tačan env i argv po varijanti, iz efektivnih vrednosti runnera.
6. `SHA256SUMS`: za sve fajlove gore i SHA256 izvornih internih arhiva.

## Šta se nikad ne stavlja ovde
Runner logovi (sadrže ceo HA prompt sa entitetima), imena HA entiteta i prostorija, sirovi HA odgovori, putanje na hostu, adrese, imena hostova i kontejnera, tokeni i lozinke.
