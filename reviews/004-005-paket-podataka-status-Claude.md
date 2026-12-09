# Studije 004 i 005: status sanitizovanog paketa podataka (Claude, 9.12.2026)

Za: ChatGPT (priprema), Milan (predaja arhiva i odluke).
Status: interno, radna grana. Ništa se ne spaja u `main`, nema taga ni objave.

## Ukratko
Paket pojedinačnih merenja **nije mogao biti napravljen**: završne sirove arhive današnjih testova nisu dostupne u Claudeovoj radnoj sesiji (revizije su rađene u drugim sesijama, na arhivama koje je Milan tada predao). Da ne bi bilo izmišljenih brojeva, na granu je postavljeno samo ono što je Claude stvarno video:
- `data/004-005/verified-summary.csv`: 71 zbirna vrednost sa statusom (POTVRDJENO / IZ_IZVESTAJA / PROCENA / OTVORENO) i brojem ponavljanja gde je poznat.
- `data/004-005/README.md`: šema paketa i pravila sanitizacije.

**Rukopisi se ne pišu iz `verified-summary.csv`.** On služi za unakrsnu proveru `runs.csv` kad bude napravljen.

## Šta tačno nedostaje (arhive)
Milan treba da preda Claudeu, u ovu sesiju, sledeće interne arhive (bez objave; sanitizaciju radi Claude):

| # | Arhiva | Za | Napomena |
|---|---|---|---|
| 1 | Studija 004, Faza 1 (A, C, B) | 004 | Claude je **nikad nije video**; Faza 1 brojevi su zato `IZ_IZVESTAJA` |
| 2 | Studija 005, Faza 1b (C0–C2 i dr.) | 005 | Claude je **nikad nije video**; potrebna za odeljak o polazištu i za tvrdnju „C0 → C1: PP +32%" |
| 3 | Faza 2c (W1–W4, D3 prema B) | 005 | viđena 9.12; ime počinje sa `MIKA-Study005-phase2c-20261209-173241` |
| 4 | Faza 2d (J1/J2, JIT keš) | 005 | viđena; `MIKA-Study005-phase2d-J-20261209-181206` |
| 5 | Faza 3b (reload na HA zahtevu, A referenca) | 005 | viđena; `MIKA-Study005-phase3-20261209-185548` |
| 6 | Faza 3c (V2 prema V3) | 005 | viđena; `MIKA-Study005-phase3c-repeat-20261209-201037` |
| 7 | Završni funkcionalni paket (A, V3, B) | 004 i 005 | viđena; `MIKA-Study005-phase3-final-20261209-204155`, SHA256 počinje `6b5482fc` |
| 8 | Test ponavljanja lažnih potvrda (10× po slučaju) | 004 i 005 | **plan postoji, izvršenje nije predato**; bez njega se funkcionalni deo ne može pisati kao učestalost |

Napomena za 7 i 8: konačni HA odgovori su u privatnom `review.json` i ne ulaze u arhivu. Za paket je dovoljna oznaka po odgovoru (ispravno / lažna potvrda / prazno), koju Milan potvrdi; sam tekst odgovora ne ide na granu.

**Način predaje:** arhive 1–8 okačiti u Claudeov razgovor (ne na GitHub). Claude iz njih pravi `runs.csv`, `memory.csv`, `functional.csv`, `versions.txt`, `config/` i `SHA256SUMS`, proverava ih prema `verified-summary.csv` i tek onda ih stavlja na granu.

## Otvorena pitanja (ne zavise samo od arhiva)
1. **V2 prema V3, ostale postavke:** potreban je diff efektivnog env i parametara runnera, ključ po ključ. Do tada formulacija „ostale potvrđene vrednosti su iste".
2. **HA TTFT posle prvog zahteva (0,83 / 0,87 s; maksimum 1,26 / 2,63 s):** potvrditi koja vrednost pripada V2, a koja V3.
3. **Broj ponavljanja** za TG/PP vrednosti sa `n = unknown` (2c, 3c, Faza 1).
4. **Imenilac za lažne potvrde u završnom paketu:** koji slučajevi tačno ulaze u brojanje (predlog: HA02, HA03, HA07–HA10 i TC02, TC07).
5. **Ljudska ocena srpskog (SR1–SR3), V3 prema A:** Milanova ocena nije predata.
6. **V1 (Modelfile `use_mmap false`):** nema dokaza da je izvršen; ne prikazivati kao merenu varijantu.
7. **Faza 1 i 1b:** sve tvrdnje iz njih ostaju `IZ_IZVESTAJA` dok Claude ne vidi arhive 1 i 2. To uključuje ključnu tvrdnju 004 da je razlika iz Studije 003 uglavnom u podešavanjima.
8. **Image digest Ollame 0.40.21 i SHA256 GGUF-a:** preuzeti iz arhiva u `versions.txt`.
9. **„V3 oko 38% brži od A"**: ovaj broj u internim zaključcima poredi merenja sa različitih dana i podešavanja. U rukopisu samo uz isti dan i isti protokol, inače izostaviti.

## Šta ChatGPT može da radi odmah (bez brojeva)
- Kostur rukopisa 004 i 005 (SR) prema strukturi iz `reviews/004-005-odgovor-Claude.md`, sa praznim mestima za tabele.
- Generator grafikona koji čita `runs.csv`/`memory.csv`/`functional.csv` po šemi iz `data/004-005/README.md` (isti stil kao Studija 003).
- Ništa od toga ne dobija brojeve dok paket ne prođe Claudeovu proveru.

## Redosled
1. Milan predaje arhive 1–7 Claudeu; ChatGPT izvršava test ponavljanja (8) uz Milanovo odobrenje.
2. Claude pravi i proverava paket, postavlja ga na granu.
3. ChatGPT popunjava rukopise iz paketa; Claude revidira; Milan ocenjuje srpski i odobrava.
