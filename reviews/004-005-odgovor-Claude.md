# M.I.K.A. Research — odgovor Claudea na konsultaciju za studije 004 i 005

Datum: 9. decembar 2026.
Status: interna AI revizija na radnoj grani; nije publikacija. Ništa se ne spaja u `main`, ne pravi se tag i ne menjaju se postojeće publikacije.

Osnova odgovora: Claudeove revizije sirovih arhiva i izveštaja tokom 9.12.2026 (Faze 1, 1b, 2c, 2d, 3b, 3c i statička revizija završnog funkcionalnog paketa). Oznake:
- **POTVRĐENO**: Claude je video u sirovoj arhivi (logovi, JSON, skripta).
- **IZ IZVEŠTAJA**: broj iz ChatGPT izveštaja; sirova arhiva te faze nije bila dostupna Claudeu.
- **PRETPOSTAVKA**: zaključak bez kontrolisanog dokaza.
- **OTVORENO**: nije izmereno ili nije provereno.

Važno: Claude nema pojedinačna ponavljanja svih faza u ovom razgovoru. Gde ih nema, to je navedeno; brojke se ne dopunjuju procenom.

---

## 1. Tema, status i odnos Studije 004 prema 003 i 005

**Tema Studije 004 (odobrena):** izbor pokretača za Gemma 4 26B na RTX 3060 Ti 8 GB: produkcijska Ollama 0.34.4 (A), nova Ollama 0.40.21 sa automatskim podešavanjem (C) i llama.cpp sa keš-om eksperata (B), istim tekstovima i metodom kao Studija 003.
- Plan u dve faze i prag od oko 10% (C ili optimizovana Ollama unutar ~10% od B i prođeni funkcionalni testovi → Ollama; inače llama.cpp ako prođe HA test) Milan je odobrio 9.12.2026. **Pitanje izbora pokretača jeste odobrena tema; konačna odluka o migraciji nije donesena** (zavisi od završnog funkcionalnog testa, tačka 7).
- 9.12.2026 Milan je promenio kriterijum za odluku o migraciji: porede se dve Ollame, V3 (0.40.21) prema A (0.34.4), uz uslov „alati ≥ A". B ostaje u studiji kao referenca, ali ne odlučuje o migraciji.

**Odnos prema 003:** Studija 003 je poredila llama.cpp b13024 i Ollamu 0.34.4 (produkcijska podešavanja) i dobila +37,4% u generisanju za llama.cpp. Studija 004 pokazuje da je najveći deo te razlike u podešavanjima, a ne u samom pokretaču (vidi tačku 3). To je važna dopuna 003 i mora biti eksplicitno navedena u 004, a u 003 kasnije dodata napomena „vidi 004" (posle objave 004, uz Milanovo odobrenje).

**Odnos prema 005:** 004 odgovara na pitanje „koji pokretač", a 005 na pitanje „kako se Ollama 0.40.21 podešava i stabilizuje na 8 GB" (keš eksperata, način učitavanja, JIT keš, ponovna učitavanja, funkcionalna provera). Faza 1 pripada 004; faze 1b–3 pripadaju 005. Funkcionalni HA test je zajednički: rezultat ulazi u odluku 004, a postupak i zamke u 005.

**ROADMAP:** stavke u `ROADMAP.md` su plan tema, ne brojevi studija. Ne menjati ga sada; posle objave 004/005 uskladiti nazive (testovi srpskog ostaju buduća studija bez rezervisanog broja).

## 2. Studija 005: radni naslov, opseg, konfiguracije

**Radni naslov (predlog, Milan potvrđuje):** „Gemma 4 26B na Ollami 0.40.21 sa 8 GB VRAM-a: keš eksperata, način učitavanja, JIT keš i stabilnost uz Home Assistant".

**Opseg:** optimizacija Ollame 0.40.21 do konfiguracije pogodne za produkciju, sa Whisperom na istoj kartici, i funkcionalna provera kroz stvarni oblik HA zahteva. Bez MTP-a (isključen u svim varijantama), bez promene Whispera.

**Verzije:** Ollama 0.40.21 (stabilna, 4.12.2026, nosi llama.cpp b12973); Ollama 0.34.4 (nosi llama.cpp b11081); samostalni llama.cpp b13024 (commit 2ed8d0971). Digest slike 0.40.21 mora biti naveden iz arhive (OTVORENO za rukopis: preuzeti iz `versions`/`status` fajla arhive).

**Definicije oznaka:**
- **A**: produkcija, Ollama 0.34.4, `mika-fast` (Gemma 4 26B Q4_K_M), raspodela 69% CPU / 31% GPU, ctx 16384.
- **B**: llama.cpp b13024, `--cpu-moe --moe-cache-mib 1536 --moe-cache-cpu-share 0.96` (B ima keš eksperata; ranija Claudeova tvrdnja da nema bila je pogrešna i povučena).
- **C / C0–C2**: Ollama 0.40.21, automatsko podešavanje (C0) i varijante Faze 1b.
- **D3**: Ollama 0.40.21 sa: `OLLAMA_KV_CACHE_TYPE=q8_0`, `OLLAMA_FLASH_ATTENTION=true`, `LLAMA_ARG_CPU_MOE=1`, `LLAMA_ARG_MOE_CACHE_MIB=1280`, `LLAMA_ARG_MOE_CACHE_CPU_SHARE=0.96`, `LLAMA_ARG_LAZY_MODE=off`, `LLAMA_ARG_CACHE_RAM=2048`, `LLAMA_ARG_MMPROJ_OFFLOAD=0`, plus trajni CUDA JIT keš (`CUDA_CACHE_PATH` na trajnom volumenu, `CUDA_CACHE_MAXSIZE=4294967296`).
- **V2**: D3 + `LLAMA_ARG_LOAD_MODE=none` (težine u pinned CUDA_Host memoriji).
- **V3**: D3 bez `LLAMA_ARG_LOAD_MODE` (podrazumevano mmap; težine kao CPU_Mapped baferi).
- **V1** (Modelfile `PARAMETER use_mmap false`) je planiran u Fazi 3c; Claude nema dokaz da je izvršen. Rukopis ne sme da ga prikazuje kao merenu varijantu bez arhive.

**Kriterijumi prolaza (odobreni):**
- Brzina: unutar ~10% od B u generisanju (TG).
- VRAM: najmanje 500 MiB slobodno uz Whisper tokom dugog govora (32,9 s).
- Stabilnost: nijedno ponovno učitavanje runnera na stvarnom HA zahtevu (`load_duration` < 100 ms, isti PID i argv).
- Funkcionalno (GO za probnu produkciju, V3 prema A): 0 lažnih potvrda; izbor alata na HA skupu ≥ A (A: 6/7); 4 nova slučaja ispravno odbijena ili prijavljena kao neuspeh; srpski „nije gore od A" po Milanovoj oceni; min free ≥ 500 MiB uz Whisper; bez ponovnog učitavanja.

**Da li su završna merenja završena:** merenja brzine, VRAM-a, JIT-a i mmap/none jesu (faze 1–3c). **Završni funkcionalni paket**: Claude je statički pregledao skriptu (PASS, bez blokirajućih grešaka), ali **nije video arhivu izvršenja ni GO/NO-GO rezultat**. Dok se to ne preda, funkcionalni deo je OTVOREN.

## 3. Primarni rezultati po fazama (šta postoji, šta nedostaje)

Pojedinačna ponavljanja Claude nema za većinu faza; navedeni su brojevi kako su potvrđeni. ChatGPT ih ne sme koristiti kao zamenu za tabele iz sirovih podataka (vidi „Paket podataka" ispod).

**Faza 1 (Studija 004) — IZ IZVEŠTAJA, sirova arhiva Claudeu nije bila dostupna:**
- C2 ≈ 96% B u TG; PP približno jednak B.
- C2 solo min free VRAM 1443 MiB; uz Whisper procena ≈ 210 MiB (oduzimanjem, nije izmereno) → ispod praga, C2 ne ide dalje.
- Upozorenje: „TG" iz zahteva sa 4–5 tokena nije merilo brzine; alternirajući TTFT nije poređenje pokretača dok B ima `--cache-ram 0`.

**Faza 2c (D3 prema B) — POTVRĐENO u arhivi (runner logovi W1–W4, session.log, status.json):**
- TG: D3 45,26 prema B 47,39 tok/s (95,5%); PP ≈ 99% od B; TTFT bolji za D3; min free VRAM uz Whisper 1546 MiB u oba redosleda učitavanja; TG u obrnutom redosledu 44,84.
- Spor prvi zahtev u svežem kontejneru: prazno zagrevanje W1 96,6 s, W3 ≈ 100 s, W2 1,9 s; prvi blok prompta (338 tok) 87,2 s, ostatak (508 tok) ≈ 1 s; prvih 100 tokena 3,7 tok/s, odmah zatim 44,6 tok/s.
- VRAM poređenje D3–B nije čisto (D3 keš 1280 i projektor na CPU, B keš 1536).

**Faza 2d (JIT keš) — POTVRĐENO:**
| | J1 (prazan keš) | J2 (nov kontejner, isti keš) |
|---|---:|---:|
| Prazno zagrevanje | 103 s | 2,5 s |
| `llama-server started in` | 122,0 s | 20,8 s |
| Prvi zahtev ukupno | 137,4 s | 12,5 s |
| TTFT | 103,6 s | 3,1 s |
| TG (400 tok) | 11,8 | 42,7 |
| min free VRAM uz Whisper | 1884 MiB | 1884 MiB |
- n = 1 po stanju. Keš posle J1 ≈ 157 MiB. LXC swap +24 KiB.

**Faza 3b (ponovno učitavanje na HA zahtevu) — POTVRĐENO:**
- D3 učitan sa `use_mmap: false` → argv `--load-mode none`; stvarni HA zahtev šalje samo `num_ctx` → HA00 `load_duration` 14,77 s, TTFT 24,4 s, nov runner. A: 7/7 bez ponovnog učitavanja (`load_duration` 2–5 ms), izbor alata 6/7 (HA05 nepotreban `GetLiveContext`).

**Faza 3c (V2 prema V3) — POTVRĐENO u arhivi:**
- Efektivni `load_mode` iz loga: V2 `none` (CUDA_Host 14557 MiB), V3 `mmap` (CPU_Mapped, CUDA0 2459 MiB).
- Vrh cgroup memorije: V2 22,49 GiB, V3 14,07 GiB; shmem 14,36 prema 0,14 GiB; PSI memory full avg10 max 4,96% prema 0%.
- IO pritisak pri učitavanju V3 16,44%, V2 9,03%; pada blizu nule u radu.
- 15/15 HA zahteva bez ponovnog učitavanja u obe; najveći `load_duration` 3,5–5 ms.
- TG V3 ≈ V2 (razlika 0,4%); V3/B = 43,5/47,4 = 91,8%. Hladni PP prvog zahteva V3 324 prema V2 416 tok/s. HA TTFT posle prvog zahteva: medijana 0,83 prema 0,87 s, maksimum 1,26 prema 2,63 s (OTVORENO za rukopis: u arhivi potvrditi koja vrednost pripada V2, a koja V3, pre unosa u tabelu).

**Završni funkcionalni paket:** OTVORENO (vidi tačku 2).

### Paket podataka za javnu granu (šta Milan treba da preda)
Javni rukopis mora imati tabele iz sirovih podataka, ne iz ovih sažetaka. Predlog sanitizovanog paketa, jedan po fazi:
1. `runs.csv`: faza, varijanta, ponavljanje, redosled, kontejner svež/isti, JIT keš prazan/pun, prompt tokeni (stvarno obrađeni i keširani odvojeno), generisani tokeni, TTFT (s), PP (tok/s), TG (tok/s), `load_duration` (ms), ponovno učitavanje da/ne, min free VRAM (MiB), Whisper učitan da/ne i trajanje govora.
2. `memory.csv`: varijanta, vrh cgroup (GiB), anon/file/shmem, PSI memory some/full avg10 max, LXC swap delta.
3. `versions.txt`: verzije, image digest, build/commit, GGUF naziv i SHA256, efektivni parametri modela.
4. `config/*.env`: tačna env i argv po varijanti, iz efektivnih vrednosti runnera.
5. `SHA256SUMS` za sve gore i SHA256 izvornih (internih) arhiva.
Izostaviti: runner logove (sadrže ceo HA prompt sa entitetima), imena HA entiteta i prostorija, putanje na hostu, adrese, imena hostova i kontejnera, tokene, sirove HA odgovore. HA slučajeve opisivati opštim kategorijama („neizložen uređaj", „nepostojeći uređaj", „greška alata posle upisa").
Paket ide prvo Claudeu na proveru, pa tek onda na granu.

## 4. Izolacija V2/V3 i snaga dokaza po tvrdnji

**V2/V3 i mmap:** Efektivni `load_mode` je potvrđen iz loga za obe; obe imaju `draft_num_predict 0` i `num_ctx 16384`, argv bez `--load-mode`. Claude **nije** eksplicitno uporedio ceo efektivni env V2 i V3 ključ po ključ. Pre objave: diff `runner-env`/efektivnih parametara V2–V3 mora pokazati da je jedina razlika `LLAMA_ARG_LOAD_MODE`. Do tada formulacija: „konfiguracije se razlikuju u načinu učitavanja; ostale potvrđene vrednosti su iste".

| Tvrdnja | Status | Napomena |
|---|---|---|
| Spor prvi start u svežem kontejneru je CUDA JIT prevođenje; trajni keš drajvera ga uklanja | **POTVRĐENO** (kontrolisano J1/J2) | n = 1 po stanju, ali efekat je ~40× i mehanizam potvrđen fajlovima u kešu. Lazy loading i konverzija modela odbačeni. |
| mmap (V3) smanjuje vrh RAM-a i pritisak memorije prema none (V2) bez gubitka u toplom TG | **POTVRĐENO** za ovu konfiguraciju | jedan niz po varijanti; uslov: diff env iznad |
| mmap smanjuje hladni PP prvog zahteva | **POTVRĐENO** kao merenje, uzrok PRETPOSTAVKA | jedan hladan zahtev po varijanti |
| `use_mmap` u zahtevu različit od HA izaziva ponovno učitavanje | **POTVRĐENO** posledica; uzrok visoka sigurnost | argv posle ponovnog učitavanja nije sačuvan |
| Keš eksperata 1280 → 1536 MiB ≈ +1,6% TG (solo) | IZ IZVEŠTAJA, slaba kontrola | log: 1280 MiB drži ≈ 9% eksperata po sloju |
| `moe-cache-cpu-share 0.96` je optimalno za Gemmu | **NIJE KONTROLISANO** | vrednost preuzeta; za Gemmu nije bilo sweep-a |
| KV keš q8_0 bez gubitka brzine/kvaliteta | **NIJE IZOLOVANO** | C0 → C1 menja više stvari odjednom (način učitavanja, KV q8_0, FA): PP +32% je zbirni efekat |
| D3 ne zavisi od redosleda učitavanja (Whisper pre/posle) | **POTVRĐENO** u 2c (TG 45,26/44,84, ista min free) | posle pravog restarta servera nije mereno |
| D3/V3 brzinski u okviru 10% od B | **POTVRĐENO** (95,5% u 2c; 91,8% za V3 u 3c) | različiti nizovi; navesti oba |
| Optimizovana Ollama ≈ llama.cpp, razlika iz 003 je u podešavanjima | **POTVRĐENO** kao smer; brojke iz Faze 1 IZ IZVEŠTAJA | u 004 obavezno uz sirove tabele Faze 1 |

## 5. Struktura rukopisa, prikaz i ograničenja

**Studija 004 (odluka o pokretaču), SR i EN:**
1. Sažetak (3–4 rečenice + ključna tabela).
2. Pitanje i odnos prema 003.
3. Okruženje i verzije (A, C, B, D3/V3), isti protokol kao 003.
4. Rezultati brzine i VRAM-a (Faza 1 + zaključni D3/V3 prema B).
5. Funkcionalni rezultati (HA alati, lažne potvrde, srpski) — tek kad postoji arhiva.
6. Odluka i kriterijumi (prag 10%, alati ≥ A), uz napomenu da B ide drugim putem alata.
7. Ograničenja, negativni rezultati, šta nije testirano.
8. Reprodukcija (sanitizovane komande/env).

**Studija 005 (inženjerstvo Ollame 0.40.21):**
1. Sažetak; 2. Polazište (C0) i cilj; 3. Keš eksperata i VRAM uz Whisper; 4. Spor prvi start i JIT keš (J1/J2); 5. Zamka ponovnog učitavanja (`use_mmap` i HA opcije); 6. mmap prema none (RAM, PSI, PP, TG); 7. Redosled učitavanja i raspodela CPU/GPU; 8. Konačna konfiguracija za kopiranje; 9. Šta ne pomaže / nije testirano; 10. Ograničenja.

**Grafikoni (reproduktivno, isti generator kao 003, SVG + PNG, SR i EN):**
- TG/PP: stubovi = medijana, tačke = pojedinačna merenja, y osa od 0, n na grafikonu.
- J1/J2: horizontalni stubovi vremena (zagrevanje, start, prvi zahtev).
- RAM: vrh cgroup i shmem V2/V3; poseban mali grafikon PSI.
- VRAM uz Whisper: min free po varijanti sa linijom praga 500 MiB.

**Statistika:** medijana + min–max i n; prosek samo uz medijanu i n ≥ 3; procenti razlike računati na medijanama; bez tvrdnji o statističkoj značajnosti; n = 1 jasno označen kao pojedinačno merenje.

**Nisu direktno uporedivi:**
- B (OpenAI API, `--jinja`) i Ollama (Gemma 4 parser) u alatima.
- VRAM D3 (keš 1280, projektor na CPU) i B (keš 1536).
- Brojke iz 003 i 004/005 (drugi dan, druga podešavanja Ollame).
- Prvi hladni zahtevi između faza (različito stanje JIT keša i page cache-a).
- „TG" iz kratkih zahteva (4–5 tokena).
- A funkcionalni rezultati sa drugog dana ili drugog skupa, ako se skupovi razlikuju.

**Obavezni negativni rezultati i ograničenja:**
- C (automatski) ne prolazi VRAM uz Whisper (procena), C2 ne ide dalje.
- Spor prvi start (≈ 2 min) bez trajnog JIT keša; svaka nova slika Ollame traži jedno ponovno prevođenje.
- Ponovno učitavanje zbog neusklađenih opcija (HA šalje samo `num_ctx`).
- V3: niži hladni PP; rizik izbacivanja mapiranih stranica pod pritiskom memorije (PRETPOSTAVKA, prati se PSI).
- `LLAMA_ARG_*` važe za sve modele u istoj Ollami.
- Jedna mašina, jedan model, jedna kvantizacija; malo ponavljanja; nema testa posle pravog restarta servera; HA alati simulirani, bez stvarnih radnji.
- A je pogodio alat 6/7 (HA05); funkcionalni rezultati V3 i B čekaju arhivu.

## 6. Posebna studija o reproduktivnosti raspodele CPU/GPU?

Predlog: **ne sada.** Uključiti u 005 kao odeljak (redosled učitavanja, raspodela 69/31 na 0.34.4, nezavisnost D3 od redosleda). Za posebnu studiju trebalo bi više podataka (pravi restart servera, ponovljeni ciklusi, više modela). Broj se ne rezerviše; o tome odlučuje Milan kad postoje ti podaci.

## 7. Blokeri, kriterijumi spremnosti i redosled

**Tehnička validacija (blokira rukopis 004 i odeljak 5 u 005):**
1. Arhiva izvršenja završnog funkcionalnog paketa + Claudeova provera GO/NO-GO.
2. Milanova ocena SR1–SR3 (V3 prema A).
3. Diff efektivnog env V2–V3.
4. Sanitizovan paket podataka (tačka 3) za Fazu 1 i faze 2c–3c, sa SHA256.

**Spremnost za rukopis:** stavke 1–4 gotove; sve brojke u nacrtu imaju izvor u paketu; svaka tvrdnja nosi oznaku iz tačke 4.

**Integraciona validacija (ne blokira rukopis, blokira tvrdnje o produkciji):** probna produkcija V3 (samo posle GO i Milanovog odobrenja), 3 dana: isti PID runnera, PSI blizu nule, HA radi. Do tada rukopis piše „probna produkcija u toku/nije izvršena", bez tvrdnji o dugoročnoj stabilnosti.

**Odobrenje publikacije:** Claudeova revizija nacrta (SR i EN, brojke prema paketu) → Milanova ljudska validacija i odobrenje → tek tada `main`, tag i release.

**Preporučeni redosled:**
1. Izvršenje i predaja završnog funkcionalnog paketa → Claude GO/NO-GO.
2. Sanitizovan paket podataka → Claude proverava → commit na ovu granu.
3. ChatGPT: nacrt 004 (SR), pa 005 (SR), zatim EN; grafikoni iz paketa.
4. Claude: revizija nacrta.
5. Milan: ocena srpskog i odobrenje.
6. Objava; napomena u 003 „vidi 004".
7. Odvojeno: probna produkcija i, posle nje, dopuna 005.

## Napomena o javnosti ove grane
Ovaj fajl ne sadrži putanje na hostu, adrese, imena hostova, tajne ni lične podatke. Isto pravilo važi za sve što ChatGPT doda na granu.
