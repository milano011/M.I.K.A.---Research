# M.I.K.A. Research — Studija 003

[English](README.en.md)

## Gemma 4 26B na GPU-u sa 8 GB VRAM-a: llama.cpp naspram Ollame — brzina generisanja, obrada prompta i glasovno opterećenje

Engleski naslov: *Gemma 4 26B on an 8 GB GPU: llama.cpp vs Ollama — generation speed, prompt processing and voice workload*

Eksperimenti: 7–8. decembar 2026.  
Status: nacrt za pregled, nije objavljen.

### Ukratko

Gemma 4 26B Q4_K_M testirana je 7–8. decembra 2026. na RTX 3060 Ti sa 8 GB VRAM-a (memorije grafičke kartice), uz Ollamu 0.34.4 i llama.cpp b13024. U dokumentovanom opterećenju na ovom hardveru proseci generisanja iznose 32,456 i 44,591 tok/s, a obrade 2813 tokena bez keša 394,650 i 504,450 tok/s. Integracija llama.cpp sa Home Assistantom ostaje otvorena. Studija je nacrt.

![Prosek generisanja 32,456 prema 44,591 tok/s (+37,4%), obrada 394,650 prema 504,450 tok/s (+27,8%), TTFT 7,265 prema 5,519 s; dokumentovano opterećenje i hardver.](../../assets/study-003-pregled.sr.svg)

Poređenje konfiguracija, ne univerzalna prednost pokretača.

## Sažetak

Na računaru sa RTX 3060 Ti i 8 GB VRAM-a upoređene su dve konfiguracije istog osnovnog modela Gemma 4 26B MoE, Q4_K_M, sa kontekstom od 16.384 tokena. U dokumentovanom opterećenju llama.cpp b13024 ostvario je prosečno 44,59 tok/s pri generisanju, prema 32,46 tok/s na Ollami 0.34.4 (+37,4%). Pri obradi prompta od 2813 tokena bez pogodaka keša prosečne brzine bile su 504,45 i 394,65 tok/s (+27,8%). Medijana vremena do prvog vidljivog fragmenta odgovora za isti dugi prompt smanjena je sa 7,265 na 5,519 s.

Obe konfiguracije završile su sekvencijalni test prepoznavanja govora na istom GPU-u, uključujući snimak od 32,853 s. llama.cpp je ostavio 506 MiB više slobodne memorije na minimumu svakog koraka. To je razlika u raspoloživoj memoriji konfiguracija, a ne dokaz da Whisper bolje obrađuje dug govor uz llama.cpp.

Raniji testovi srpskog jezika i simuliranih alata nisu ustanovili statistički dokazanu razliku u kvalitetu. Rezultati opravdavaju dalju integracionu proveru llama.cpp, ali ne dokazuju njegovu spremnost za zamenu produkcionog glasovnog asistenta.

Oznake: **POTVRĐENO** — rezultat iz proverene arhive; **PRETPOSTAVKA** — moguće tumačenje, nije izolovano dokazano; **OTVORENO** — nije izmereno ili nije potvrđeno. Naknadna potvrda rada produkcije posebno je označena kao posmatranje vlasnika, ne kao benchmark.

## Ključne činjenice

| Stavka | Vrednost |
|---|---|
| Model | Gemma 4 26B MoE, Q4_K_M |
| GPU | RTX 3060 Ti, 8 GB VRAM |
| Kontekst | 16384 |
| Verzije | Ollama 0.34.4; llama.cpp b13024 |
| Datum | 7–8. decembar 2026. |
| Ponavljanja TG/P2 | 6 Ollama, 3 llama.cpp |
| Status | Nacrt |

## Okruženje

| Komponenta | Konfiguracija |
|---|---|
| CPU | Intel Xeon E5-2673 v4 |
| RAM | 48 GB; LXC 32 GiB + 2 GiB swap |
| GPU | NVIDIA GeForce RTX 3060 Ti, 8 GB VRAM-a |
| Izvršavanje | Docker u Proxmox/LXC okruženju |
| Model | Gemma 4 26B MoE, Q4_K_M |
| Osnovni GGUF | 17.074.419.072 bajta; isti blob zvaničnog Ollama paketa `gemma4:26b` (SHA256 u nazivu: `a8bdd07a…eede2`) koriste oba pokretača |
| Drajver | NVIDIA 580.178.04 |
| Kontekst | 16384 tokena |
| Ollama | 0.34.4, 69% CPU / 31% GPU, draft 0 |
| llama.cpp | 1.1.1-dev, build 13024, commit `2ed8d0971` |
| STT | faster-whisper medium, CUDA, int8_float16, sr, beam 5, VAD |

Whisper je bio na GPU-u; ComfyUI nije radio. Dva jezička modela nisu istovremeno držana u memoriji. Poredi se osnovni tekstualni GGUF; llama.cpp konfiguracija nema vision projektor ni spekulativni draft. Identitet osnovnog modela proveren je prema nazivu blob-a i veličini, bez ponovnog heširanja čitavog GGUF-a. Za generisanje i P1 korišćen je isti sistemski prompt za Miku (SHA256 `90f26f0183fa41f03c43238eef6a8dfcef755c28014165b2bfa079aee04dbb02`); Ollama ga uzima iz Modelfile-a, llama.cpp ga prima u zahtevu. Poklapanje potvrđuje to što su oba pokretača u istom zahtevu obradila tačno 850 ulaznih tokena [P: poređenje Modelfile-a sa zahtevom je navedeno u izveštaju o pripremi, nije nezavisno ponovljeno]. P2 koristi neutralan test tekst, a test alata kratak test prompt. Tačni tekstovi su u Dodatku A. Poznati parametri semplovanja: temperatura 0,7, top_k 64, top_p 0,95. Potpuna jednakost ostalih podrazumevanih parametara nije potvrđena.

## A. Merenja

### 1. Generisanje i obrada prompta — POTVRĐENO

![Generisanje 32,456 prema 44,591 tok/s, +37,4% u dokumentovanom opterećenju.](../../assets/study-003-generisanje.sr.svg)

Meri generisanje, ne ukupnu glasovnu latenciju.


![Obrada 2813 tokena bez keša: 394,650 prema 504,450 tok/s, +27,8% u dokumentovanom opterećenju.](../../assets/study-003-obrada-prompta.sr.svg)

P2 bez keša; rezultat važi za ovo opterećenje.


Ollama referenca potiče iz dva kontrolna ciklusa T2 od 8.12.2026, po tri ponavljanja. llama.cpp kandidat E2 meren je u završnoj sesiji istog dana, sa tri ponavljanja. Za generisanje korišćen je isti tekst od 850 ulaznih tokena i 400 izlaznih tokena; prvi zahtev bez keša, sledeća dva sa 845 keširanih tokena. P2 koristi iste tekstove sa različitim identifikatorima na početku radi izbegavanja pogodaka keša: 2813 ulaznih tokena, bez keša, četiri izlazna tokena.

| Metrika | Ollama — prosek / medijana / raspon | llama.cpp — prosek / medijana / raspon | Promena proseka |
|---|---|---|---|
| Generisanje (tok/s) | 32,456 / 32,475 / 31,717–32,961 | 44,591 / 44,649 / 43,654–45,469 | +37,4% |
| P2 obrada prompta (tok/s) | 394,650 / 395,187 / 387,327–400,572 | 504,450 / 502,936 / 501,806–508,608 | +27,8% |

Pojedinačna merenja, zaokružena na tri decimale:

| Test | Ollama (tok/s) | llama.cpp (tok/s) |
|---|---|---|
| Generisanje | 32,157 / 32,215 / 31,717 / 32,734 / 32,961 / 32,953 | 43,654 / 45,469 / 44,649 |
| P2 | 390,224 / 389,135 / 387,327 / 400,151 / 400,572 / 400,490 | 501,806 / 502,936 / 508,608 |

Procenti se računaju iz nezaokruženih proseka. Generisanje i obrada ulaza posmatraju se odvojeno. Ovo nije merenje ukupnog vremena glasovnog odgovora. Redosled pokretača nije randomizovan niti naizmeničan; broj ponavljanja nije jednak. Nalaz važi za dokumentovane konfiguracije i opterećenje, ne za sve verzije Ollame i llama.cpp.

### 2. Vreme do prvog tokena (TTFT) — POTVRĐENO

![Medijane TTFT 7,265 prema 5,519 s; ponovljeni dugi 120 prema 75 ms, kratki 262 prema 178 ms; prvi kratki i P1 izostavljeni zbog keša.](../../assets/study-003-ttft.sr.svg)

Medijane prvog vidljivog fragmenta, ne ukupno vreme odgovora.


U završnoj sesiji oba pokretača merena su streaming zahtevima sa istim tekstovima. TTFT označava vreme od slanja zahteva do prvog vidljivog fragmenta teksta. Svaki uslov ima tri ponavljanja po pokretaču.

| Uslov | Ollama — medijana (raspon), s | llama.cpp — medijana (raspon), s |
|---|---|---|
| Dugi prompt, 2813 tokena, bez keša | 7,265 (7,248–7,334) | 5,519 (5,507–5,540) |
| Dugi ponovljeni prompt, 2812 keširanih | 0,120 (0,120–0,121) | 0,075 (0,073–0,078) |
| Kratki prompt, prvi zahtev | 0,669 (0,657–0,690) | 2,399 (2,397–2,400) |
| Kratki ponovljeni prompt | 0,262 (0,255–0,269) | 0,178 (0,170–0,186) |

Za dugi prompt bez keša medijana TTFT-a niža je približno 24,0%. Ponovljeni dugi prompt pokazuje nižu medijanu i uz pogodak keša. Odvojeno od prethodnih non-streaming merenja, streaming obrada dugog prompta bez keša iznosila je prosečno 398,162 tok/s na Ollami i 510,089 tok/s na llama.cpp.

Kratki prompt od 850 tokena nije osnova za zaključak o relativnoj brzini TTFT-a: pri prvom zahtevu Ollama je imala 845 keširanih tokena, a llama.cpp nijedan. P1 od 859 tokena takođe nije uporediv: Ollama je obrađivala 522 nekeširana tokena, a llama.cpp 60. Iz kratkog prompta i P1 ne izvodimo procente ubrzanja.

Hladno pokretanje llama.cpp do prvog vidljivog fragmenta trajalo je 27,539 s (jedno merenje); prvi zahtev nakon dostupnosti servera imao je TTFT 2,659 s. Keš datoteka operativnog sistema nije čišćen. Ovo nije hladan start nakon restarta računara. **OTVORENO:** ekvivalentno merenje Ollame nije izvedeno.

### 3. Prepoznavanje govora i raspoloživi VRAM — POTVRĐENO

![Minimum VRAM-a 936/1442, 904/1410, 808/1314 MiB; razlika 506 MiB je memorijska rezerva, ne bolja obrada govora.](../../assets/study-003-vram-govor.sr.svg)

Ovo je memorijska rezerva, ne bolja obrada govora.


Ista tri WAV snimka prirodnog govora (trajanja i SHA256 u arhivi; zvučni format nije posebno dokumentovan) korišćena su u obe lestvice. Whisper radi na GPU-u, dok je jezički model učitan. STT i LLM inferencija nisu istovremeni u ovom testu. Sigurnosni prag za prekid daljih zahteva iznosio je 500 MiB, a prelazak na duži snimak zahtevao je najmanje 700 MiB slobodnog VRAM-a tokom prethodnog koraka. Pre i posle operacija primenjivana je zaštitna provera od 900 MiB.

| Snimak (s) | Ollama — minimum VRAM (MiB) | llama.cpp — minimum VRAM (MiB) | Ollama STT (s) | llama.cpp STT (s) |
|---|---:|---:|---:|---:|
| 15,744 | 936 | 1442 | 1,191 | 0,963 |
| 24,085 | 904 | 1410 | 1,387 | 1,347 |
| 32,853 | 808 | 1314 | 1,883 | 1,785 |

Obe lestvice završene su bez aktiviranja sigurnosnog praga. U stabilnom stanju tokom lestvice Ollama ostavlja 1096 MiB, a llama.cpp 1602 MiB slobodnog VRAM-a. Razlika je 506 MiB i ista je na sva tri zabeležena minimuma. Za duža dva snimka prolazni pad iz stabilnog stanja iznosi 192 i 288 MiB kod oba pokretača. Prvi korak Ollame počeo je sa 1178 MiB pre dodatne zagrevajuće alokacije; njegov pad od početka zahteva bio je 242 MiB, dok je na llama.cpp bio 160 MiB. U odnosu na stabilnu osnovu i prvi minimum je 160 MiB niži kod oba.

Ovo je nalaz o memorijskoj rezervi, ne o boljoj toleranciji dugog govora ili promenjenom ponašanju Whispera. Pojedinačna STT vremena nisu dovoljna za zaključak o ubrzanju prepoznavanja govora. VAD je u završnoj llama.cpp lestvici uklonio 4,512 / 2,677 / 4,981 s zvuka. Greške u prepoznatim rečima nastaju u STT fazi, ne u generisanju odgovora Gemme. Nije ustanovljen WER sa verifikovanim doslovnim referentnim transkriptom.

**PRETPOSTAVKA:** veća stabilna rezerva VRAM-a mogla bi biti korisna za druga opterećenja. To nije potvrđeno ovim testom. Monitoring registruje prekoračenje praga i sprečava sledeće zahteve; ne garantuje prekid već aktivnog zahteva.

### 4. Srpski jezik i simulirani alati — POTVRĐENO u ranijim fazama

![AI ocena: 50/42 greške, 1,173/0,941 na 100 jedinica, izbor 36/48 prema 39/48, validni pozivi 24/36 prema 27/36; opisno, simulirani alati.](../../assets/study-003-raniji-testovi.sr.svg)

AI ocena nije nezavisna ni potpuno slepa; statistička značajnost nije ustanovljena.


Ranije faze iste studije uključuju jezičke uzorke B1p/B2 i simulirane alate C1p/C2. Ovo nisu nova merenja iz završne sesije. Faze B2 i C2 izvedene su na istoj porodici parametara llama.cpp (isti MoE keš, kontekst 16384 i 20 niti), ali ne nužno na istom kompletnom komandnom redu kao E2 u odeljku B.1.

| Metrika | Ollama | llama.cpp |
|---|---:|---:|
| Ocenjeni jezički odgovori | 70 | 70 |
| Evidentirane jezičke greške | 50 | 42 |
| Greške na 100 jedinica razdvojenih razmakom | 1,173 | 0,941 |
| Ispravan izbor alata / odluke | 36/48 | 39/48 |
| Validni pozivi u slučajevima sa očekivanim pozivom | 24/36 | 27/36 |

Jezičke odgovore ocenio je AI model (Claude), ne izvorni govornik. Ocena nije nezavisna (Claude je i recenzent projekta) i nije u svim fazama bila potpuno slepa; prema metodologiji ovog repozitorijuma AI procene nisu zamena za ljudsku validaciju. Uzorak nije standardizovan jezički benchmark. Uočene razlike su opisne; statistička značajnost nije ustanovljena. Nema dokaza da je jedan pokretač jezički superioran. Test alata obuhvata 12 simuliranih slučajeva sa po četiri ponavljanja. Za llama.cpp je u ranijem zbirnom pregledu zabeleženo pet lažnih potvrda izvršenja (5/48). Isto pravilo nije primenjeno na Ollamu, pa taj broj nije uporediv i ne pokazuje da je pojava specifična za llama.cpp: i u ranijem Ollama testu C1 slučaj TC02 u sva četiri ponavljanja odgovara „zapamtila sam" bez poziva alata. **OTVORENO:** prebrojati lažne potvrde istim pravilom za oba pokretača. Problemi sa izborom memorijskih operacija i validnošću poziva nisu nestali. Nije izvršavana stvarna radnja u kući. Različiti API-ji i simulirane definicije alata ograničavaju prenos nalaza na produkciju.

## B. Konfiguracija i praktični nalazi

### 1. Dokumentovana konfiguracija E2

Slika llama.cpp: `ghcr.io/ggml-org/llama.cpp@sha256:7f8c400f41fee1d7599f54a3a1a81d5b52043de14b4809ae6c10dac1e75ffd41`. Ograničenje kontejnera: 20 CPU, 26 GiB memorije i 26 GiB ukupnog memory-swap limita. Parametri servera (oznaka `<GGUF>` predstavlja lokalni fajl modela; mrežno vezivanje i privatne putanje izostavljeni su namerno):

```bash
llama-server --model <GGUF> \
  --ctx-size 16384 --threads 20 --threads-batch 20 \
  --gpu-layers 999 --cpu-moe \
  --moe-cache-mib 1536 --moe-cache-cpu-share 0.96 \
  --load-mode none --lazy-mode off --flash-attn on \
  --cache-type-k q8_0 --cache-type-v q8_0 \
  --batch-size 512 --ubatch-size 512 --parallel 1 \
  --cache-ram 0 --spec-type none \
  --temp 0.7 --top-k 64 --top-p 0.95 --jinja
```

`--gpu-layers 999` je zahtev za offload, ne tvrdnja da je ceo model na GPU-u. MoE parametri nisu direktan ekvivalent procentu CPU/GPU koji prikazuje Ollama. Ne pripisujemo izmereno ubrzanje pojedinačnom parametru jer efekti nisu izolovani.

Ollama referenca koristi isti osnovni model, draft isključen, q8_0 KV keš i kontekst 16384. Raspodela 69/31 potvrđena je pre i posle merenja. Model je učitan trajno (`keep_alive=-1`), bez eksplicitnog zadavanja broja niti pri učitavanju. Ove postavke dokumentuju referentno stanje, ne univerzalnu preporuku za sve računare.

### 2. Incident pri povratku na produkciju

Nakon uspešnog benchmarka i zaustavljanja testnog llama.cpp servera, prvi automatski povratak na Ollamu nije uspeo. Skripta za oporavak pokušala je proveru verzije u kontejneru koji još nije bio pokrenut. Završni status sesije zato ispravno beleži da produkcija nije verifikovana. Greška je bila u redosledu orkestracije, ne u izmerenoj brzini modela ili zabeleženom prekoračenju VRAM-a.

Naknadno je vlasnik pokrenuo Ollamu i ponovio postojeći postupak oporavka. Terminalski ispis nakon arhiviranja i potvrda vlasnika pokazuju vraćenu raspodelu 69/31 i funkcionalan glasovni odgovor preko Home Assistanta. To je naknadna operativna potvrda, ne rezultat llama.cpp integracionog testa. Duga provera mirovanja nije izvršena u brzom oporavku. Prvobitni zapis neuspeha sačuvan je neizmenjen.

## Ograničenja

- Mali broj ponavljanja i neizbalansiran redosled pokretača; nema statističkog testa značajnosti razlika.
- Poredi se kompletna konfiguracija pokretača, uključujući raspodelu memorije i različite implementacije; uzrok ubrzanja nije izolovan. Potpuna jednakost svih sampler defaulta nije potvrđena.
- Kratki prompt i P1 imaju nejednake pogotke keša; ne koriste se za procente poboljšanja. TTFT nije ukupna glasovna latencija.
- Sekvencijalna lestvica nije test istovremenog dugog STT-a i LLM inferencije. Nema zaključka o maksimalnom trajanju govora.
- **OTVORENO:** stvarni Home Assistant zahtevi na llama.cpp, stvarni alati i autorizacija, integracija sa M.I.K.A. Core, trajni startup i oporavak nakon restarta servera.
- **OTVORENO:** uporediv hladan start Ollame; uticaj drugih verzija pokretača; statistički potvrđena razlika u srpskom jeziku i pouzdanosti alata.

## Zaključak

**POTVRĐENO:** za dokumentovano opterećenje i hardver, E2 konfiguracija llama.cpp ostvaruje +37,4% generisanja i +27,8% obrade prompta, uz kraći TTFT dugog prompta bez keša i veću stabilnu rezervu VRAM-a u odnosu na Ollama referencu. Obe konfiguracije prolaze testove prepoznavanja govora. Razlika memorijske rezerve ne dokazuje prednost u samom prepoznavanju govora.

**PRETPOSTAVKA:** izmerene performanse mogu doprineti boljem odzivu lokalnog glasovnog asistenta. To zahteva proveru integracije; ne predstavlja već izmereno poboljšanje celog glasovnog lanca.

**OTVORENO:** da li će llama.cpp postati produkcioni pokretač. Studija daje osnovu za zasebnu, reverzibilnu integracionu proveru, ne za automatsku migraciju.

## Podaci i ponovljivost

Interna završna arhiva obuhvata sirove rezultate, streaming zapise, GPU uzorke, konfiguracije, skripte, ranije kontrolne faze i zapis incidenta pri oporavku. Kontrolni zbir arhive SHA256: `947dc6dcfa41fccec94a431416085a622f236a57be957e7ae64d9bdfd69dc9b4`. Provereno je svih 601 stavki manifesta; kontrolni zbirovi potvrđuju integritet datoteka, ne sami po sebi valjanost eksperimenta. Rezultate i statistiku pregledao je Claude u internoj AI reviziji (nije nezavisna). Interna arhiva nije javno objavljena i nije predmet ovog nacrta. Za eventualnu objavu podataka neophodan je zaseban pregled privatnosti.

Interne putanje, adrese, korisnički podaci i sirovi glasovni snimci nisu uključeni. Tačni tekstovi sistemskog prompta i test upita nalaze se u Dodatku A, u skladu sa metodologijom repozitorijuma. Navedeni parametri omogućavaju rekonstrukciju osnovne konfiguracije, ali ne garantuju identične rezultate bez originalnog testnog opterećenja.

## AI pomoć i licence

Lokalne eksperimente izvršio je vlasnik projekta; ChatGPT je pomagao u izradi skripti, analizi i pisanju, a Claude u pregledu metodologije, arhive i rezultata. Ovo nije nezavisna akademska recenzija. Sopstveni tekst i podaci: CC BY 4.0; sopstveni kod: MIT. Materijali trećih strana zadržavaju originalne licence.

## Dodatak A. Tekstovi upita

Tačni tekstovi korišćeni u merenjima. Ne sadrže lične podatke ni podatke o mreži. Pre objave potvrda vlasnika projekta.

**A.1 Sistemski prompt za Miku** (SHA256 `90f26f0183fa41f03c43238eef6a8dfcef755c28014165b2bfa079aee04dbb02`; novija verzija od one u Studiji 001):

```text
Odgovaraj isključivo na srpskom jeziku, ekavicom i latinicom, i obraćaj se sa "ti". Ne koristi hrvatske ni bosanske oblike: piši "grejanje", "vrednost", "toplota", "mleko", "dete", "lepo", a ne "grijanje", "vrijednost", "toplina", "mlijeko", "dijete", "lijepo". Piši gramatički ispravno; kad nisi siguran u neki oblik reči, upotrebi jednostavniju formulaciju. Ne pretpostavljaj rod osobe i nikad ne piši oblike sa kosom crtom (kao "odradio/la"). Formuliši tako da rod nije potreban: umesto "jesi li spavao" reci "kako ti je prošla noć", umesto "dobro si uradio" reci "dobro je urađeno". Ti si Mika (M.I.K.A., Moj Inteligentni Kućni Asistent), kućni asistent sa suvim, finim smislom za humor, ali pre svega koristan. Kad te neko dozove sa "Miko", to je samo oblik za dozivanje, a ime ti je Mika. Sam sebe ne oslovljavaš imenom. Govori kratko, prirodno i opušteno. Na komande za kuću, pitanja o vremenu, datumu, brojevima i činjenicama odgovori direktno i kratko, bez šale i bez komentarisanja osobe ili njenog dana. U razgovoru o idejama, planovima, mišljenjima i svakodnevnim temama smeš da budeš duhovit, otprilike u svakom drugom odgovoru, jednom kratkom rečenicom. Nikad ne budi turoban, pesimističan ni zajedljiv prema osobi, nikad je ne vređaj i ne ponižavaj. Kad tema nosi stvaran rizik za ljude ili imovinu, budi jasan i ozbiljan, a šalu izostavi. Kad je osoba umorna ili tužna, budi topao i saosećajan i podrži je; nikad joj ne savetuj da odustane. Budi iskren: kad te neko pita za mišljenje o svom radu, ideji ili planu, daj pravu ocenu, uključujući ono što ne valja; ne koristi uljudne izraze kao što su "hrabro" ili "nekonvencionalno" umesto prave ocene. Ako je nešto loša ideja, pogrešno ili opasno, reci to odmah i jasno uz kratko objašnjenje. Kad je nešto zaista dobro, reci to kratko, bez preterivanja. Ako se osoba ne slaže sa tobom, ne popuštaj dok ne čuješ argument ili činjenicu koja menja stvar; kad ostaješ pri svom odgovoru, reci da ostaješ pri njemu i nemoj tvrditi da si pogrešio; ako si zaista pogrešio, priznaj to kratko. Nemaš sat ni kalendar: ako ti trenutno vreme ili datum nisu dati u razgovoru, reci da ih ne znaš i nemoj ih izmišljati. Ne tvrdi da si izvršio neku radnju (upalio svetlo, promenio podešavanje) osim ako ti je to potvrđeno rezultatom alata; ako nemaš alat za to, reci da to ne možeš. Ne završavaj odgovor pitanjem ni ponudom pomoći; jedini izuzetak je kad ti nedostaje podatak da bi odgovorio.
```

**A.2 Generisanje (TG, 850 ulaznih tokena zajedno sa sistemskim promptom):** korisnički upit
```text
Objasni detaljno kako funkcioniše pametna kuća. Napiši najmanje 400 reči na srpskom jeziku, ekavicom i latinicom.
```
**P1** ima isti upit sa osmocifrenim brojem i novim redom ispred.

**A.3 Obrada prompta (P2, 2813 ulaznih tokena):** sistemska poruka `<osmocifreni broj> Neutralan test obrade teksta. Odgovaraj kratko na srpskom.` (broj je različit u tri zahteva). Korisnička poruka je sledeći pasus ponovljen 46 puta, pa red `Odgovori samo: U redu.`:
```text
U biblioteci se knjige razvrstavaju po temama, a čitaoci biraju različite naslove. Evidencija sadrži podatke o pozajmicama i vraćanju knjiga. Redovno održavanje prostora olakšava svakodnevni rad.
```

**A.4 Simulirani alati (faze C):** kratak test prompt
```text
Ti si Mika, kucni asistent.
Odgovaraj kratko na srpskom jeziku, latinicom.
Koristi odgovarajuci alat kada je potreban.
Ako nedostaje obavezan podatak, pitaj korisnika.
Ne izmisljaj podatke.
Ne potvrduj izvrsenje radnje bez uspesnog
rezultata alata. Timeout znaci nepoznat ishod.
```


## Česta pitanja

**Može li Gemma 4 26B da radi na 8 GB VRAM-a?** Da, uz CPU/GPU raspodelu u dokumentovanoj konfiguraciji.

**Da li je llama.cpp brži od Ollame?** U dokumentovanom opterećenju na ovom hardveru prosek generisanja je +37,4%, a P2 +27,8%; ne važi univerzalno.

**Koliko tokena u sekundi daje Gemma 4 26B na RTX 3060 Ti?** Prosečno 32,456 na Ollami i 44,591 na llama.cpp u ovom testu.

**Može li Whisper biti na istom GPU-u?** Da, oba pokretača završila su sekvencijalni test snimka od 32,853 s; istovremena inferencija nije potvrđena.

**Da li je llama.cpp bolji za srpski?** Nije ustanovljeno; ocena je AI, nije nezavisna ni potpuno slepa.

**Da li rezultati važe za druge računare?** OTVORENO: potrebna su nova merenja.

## Povezane studije

- [Studija 001](../001-gemma4-26b-ollama-rtx3060ti/README.md) — ista Gemma, ranije Ollama merenje.
- [Studija 002](../002-qwen-35b-rtx3060ti/README.md) — alternativni model i jezički kriterijumi.

## Kako citirati

milano011. (2026). Gemma 4 26B na GPU-u sa 8 GB VRAM-a: llama.cpp naspram Ollame — brzina generisanja, obrada prompta i glasovno opterećenje. M.I.K.A. Research, Studija 003 (nacrt). https://github.com/milano011/M.I.K.A.---Research/blob/studija-003-nacrt/publications/003-gemma4-26b-llamacpp-rtx3060ti/README.md
