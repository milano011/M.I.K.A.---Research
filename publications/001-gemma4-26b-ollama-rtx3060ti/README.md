# M.I.K.A. Research — Studija 001

[English](README.en.md)

## Gemma 4 26B MoE na Ollami sa 8 GB VRAM-a (RTX 3060 Ti): oko 40% brže generisanje nakon isključivanja podrazumevanog spekulativnog dekodiranja (MTP draft) i kvalitet srpskog jezika

### Ukratko

Gemma 4 26B MoE Q4_K_M testirana je u novembru 2026. na RTX 3060 Ti sa 8 GB VRAM-a, uz Ollamu 0.34.4 i deo modela na CPU-u. U dokumentovanom testu isključivanje MTP drafta podiglo je medijanu generisanja sa 22,84 na 31,88 tok/s (oko 40%). To nije opšti zaključak o spekulativnom dekodiranju. Studija je objavljena.

### Ključne činjenice

| Stavka | Vrednost |
|---|---|
| Model | Gemma 4 26B MoE, Q4_K_M |
| GPU | RTX 3060 Ti, 8 GB VRAM |
| Kontekst draft testa | 16384 |
| Softver | Ollama 0.34.4 |
| Datum | novembar 2026. |
| Ponavljanja draft testa | 3 po varijanti |
| Status | Objavljeno |

![Ollama 0.34.4: podrazumevani draft 23,56 / 22,84 / 22,17 tok/s (medijana 22,84); isključen draft 31,88 / 32,25 / 30,11 tok/s (medijana 31,88), +40% medijana brzine.](../../assets/study-001-draft-speed.sr.svg)

Eksperimenti: novembar 2026.

## Sažetak

Isključivanje spekulativnog dekodiranja povećalo je medijanu brzine generisanja sa 22,84 na 31,88 tok/s, približno 40%, na istom modelu. Izbor zvaničnog Ollama paketa i sistemskog prompta bio je motivisan kvalitetom srpskog jezika. Studija odvaja kontrolisano poređenje draft parametra od ranih merenja, naknadnih podešavanja i iskustava sa klijentima.

**Oznake:** [M] provereno u arhivi; [P] prema izveštaju, nije nezavisno provereno; [H] hipoteza. Praktična posmatranja imaju posebnu oznaku jer sirovi logovi nisu sačuvani.

## Okruženje

Xeon E5-2673 v4, 48 GB RAM, RTX 3060 Ti 8 GB, LXC 32 GiB + 2 GiB swap, Docker, drajver 580.178.04. Ollama 0.34.4, `ollama/ollama:latest` (nepinovan). Zvanični `gemma4:26b`, Gemma 4 26B-A4B MoE, 25,2B parametara, Q4_K_M, približno 17 GB, Apache 2.0 prema `ollama show`. Paket sadrži DRAFT model (~461 MB), podrazumevano `draft_num_predict 3`. Power limit tokom testova nije zabeležen.

## A. Merenja

### 1. Spekulativno dekodiranje [M]

Interni `benchmark-draft.csv` (nije objavljen), 22.11.2026. u 13:01. Redosled 3-0-0-3-3-0, 400 tokena, temperatura 0, num_ctx 16384, think=false. Modelfile varijante razlikuju se samo po draft_num_predict.

| Draft | Pojedinačne brzine (tok/s) | Medijana | Prosek |
|---|---|---:|---:|
| 3 | 23,56 / 22,84 / 22,17 | 22,84 | 22,86 |
| 0 | 31,88 / 32,25 / 30,11 | 31,88 | 31,41 |

Medijana je porasla približno 40%. Koristi se tok_s, ne total_s koji uključuje ponovno učitavanje. Nalaz važi za ovu konfiguraciju, ne za spekulativno dekodiranje uopšte.

#### Kako primeniti

Proveriti da li model ima draft: `ollama show gemma4:26b` (stavka `draft_num_predict` u Parameters). Za trajno isključivanje u izvedenom modelu koristiti Modelfile:

```text
FROM gemma4:26b
PARAMETER draft_num_predict 0
```

Ili po zahtevu kroz API: `"options": {"draft_num_predict": 0}`.

Na ovom hardveru (8 GB VRAM-a, veći deo modela na CPU-u) draft je usporavao generisanje. Na kartici u koju ceo model staje rezultat može biti drugačiji — potrebno je izmeriti.

[H] Mogući uzrok: provera draft tokena dodatno opterećuje sporiji CPU deo modela; nije izolovano dokazano.

### 2. Thinking [M]

Interni `rezultati.log` (nije objavljen), 21.11, test v4:

| Zadatak | Bez thinking (s) | Sa thinking (s) | Tokeni bez / sa thinking |
|---|---:|---:|---:|
| Razlika kondenzacija/isparavanje | 10,3 | 30,0 | 228 / 921 |
| Termostat u tri rečenice | 4,8 | 31,1 | 73 / 1153 |
| 17 puta 23 | 1,5 | 9,1 | 13 / 358 |

Približno 3–7 puta sporije, bez vidljive koristi u ovom malom testu. Interni `benchmark-intelligence.json` (nije objavljen), 22.11: sa thinking sva tri zadatka potrošila su limit 2048 tokena (~67 s) bez završnog odgovora; bez thinking 4,6–16,1 s i 31,5–32,3 tok/s. Preliminarna procena, bez ljudske potvrde: LOGIKA tačno (A ili B); GREJANJE netačno (1500+1000 > 2300 W, model prepoznaje prekoračenje ali ipak predlaže uključivanje); INSTRUKCIJE ispunjena sva četiri ograničenja. Nema opšteg zaključka o inteligenciji.

### 3. Izbor modela i srpski [M]

Interni `rezultati.log`, 20–21.11. Unsloth gemma-4-26B-A4B-it-qat UD-Q4_K_XL: eval 38,44 tok/s pri kontekstu 2048, podela 63% CPU / 37% GPU, VRAM 6936 MiB; v2 36,8–40,6 tok/s, prompt 440–458 tok/s. Bez sistemskog prompta: „mjeri“, „grijanje“, „sustav“, „od deviates“, „Ljupatno“; sa promptom za ekavicu: ponovo „od deviates“. Odbačen zbog jezika, ne brzine. Zvanični gemma4:26b sa promptom za ekavicu, draft aktivan: čist ekavski tekst u testu, 19,8–24,1 tok/s, prompt ~400 tok/s (3995 tokena ~10 s). Konteksti 8192 i 16384 imali su praktično istu brzinu. Rana merenja nisu uporediva kao jedna serija zbog različitih modela, promptova i konteksta.

[H] Uvezeni template sa oznakama `<|turn>` nema parametre semplovanja zvaničnog paketa (temperature 1, top_k 64, top_p 0.95); mogući uzrok razlike, nije izolovano dokazan.

### 4. Redosled konfiguracije [M]

22.11, posle 15:11 uveden `LLAMA_ARG_FIT_TARGET=512`, zatim `OLLAMA_KV_CACHE_TYPE=q8_0`, privremeno `LLAMA_ARG_MMPROJ_OFFLOAD=false` (uklonjeno u finalnoj konfiguraciji), pa `OLLAMA_KEEP_ALIVE=-1` do 16:10. Brzina 31,88 tok/s izmerena je pre FIT_TARGET i q8_0; njihov pojedinačni efekat nije izolovano meren. Flash Attention i mmap nisu eksplicitno podešavani. Globalni `OLLAMA_CONTEXT_LENGTH=2048` ostao je u compose, model postavlja `num_ctx 16384`. Autostart učitava model sa keep_alive -1 i num_ctx 16384.

### 5. Dodatni nalazi [P]

Prema izveštaju, nije nezavisno provereno:

- 20 niti; u drugom testu 11 naspram ~28 tok/s, nejasni uslovi. 32 niti ~26 tok/s, 16/20/24 niti ~32 tok/s. Trajno podešavanje 20 niti nije potvrđeno.
- mmap isključen: 31,2 tok/s, učitavanje 83 s.
- q8_0: KV keš 620 → 329 MiB, ~2% sporije; 5/5 naspram 5/5 na malom testu nije dokaz očuvanog kvaliteta.
- Podela 69% CPU / 31% GPU; samo model 5826 MiB zauzeto / 2014 slobodno; sa Whisperom 6859 / 980 MiB.

## B. Praktični nalazi iz upotrebe

**Posmatranja iz upotrebe; sirovi logovi nisu sačuvani.** Hladan start 54 s; stalno učitan model (`keep_alive -1`) izbegava ponovno učitavanje, ali zauzima memoriju. Primer keša: 2269 od 2288 tokena. Uočeno je da učitavanje modela pre Whispera daje povoljniju raspodelu memorije; uzročnost nije izolovana.

### Dvanaest zamki klijenata

1. HA i Open WebUI voice mode mogu sopstvenom sistemskom porukom prepisati Modelfile SYSTEM; pravila preneti u klijenta.
2. HA šalje num_ctx, keep_alive i think; neusaglašene postavke mogu izazvati ponovno učitavanje.
3. HA formira prompt po razgovoru; posle izmene instrukcija otvoriti novi razgovor.
4. Dinamički `now()` menja prefiks i kvari keš. Koristiti GetDateTime alat.
5. Komanda sa alatom zahteva poziv za alat i završni odgovor; oba utiču na latenciju.
6. Naziv i alijasi mogu biti poslati kao jedno ime i izazvati MatchFailedError. Neutralni primer: „Lampa A“ i njen alijas; koristiti jedno jasno ime.
7. Broj izloženih entiteta smanjen je sa 79 na 7 radi kraćeg prompta.
8. Open WebUI pomoćni pozivi (naslovi, tagovi, follow-up, upiti za pretragu, autocomplete) dele resurse; isključeni osim pretrage.
9. Voice Mode Prompt u Open WebUI menja sistemski prompt; uskladiti ga sa pravilima modela.
10. Model može izmisliti izvršenu radnju ili vreme. Neutralni primer: tvrdi da je lampa uključena bez potvrde. Prompt ublažava problem, ali potvrdu mora kontrolisati sistem.
11. Model može protumačiti pogrešnu STT transkripciju iz konteksta; rizične uređaje ne izlagati bez pouzdane validacije.
12. Preskakanje memorijske pretrage, lažne potvrde upisa i samoispravke predstavljaju rizik za alate i streaming TTS. Uporedivi test alata obrađen je u Studiji 002; ovde se ne ponavljaju brojke.

### Karakter i iskrenost

Iteracije su prešle od uvredljivog ili zajedljivog tona ka humoru zavisnom od vrste pitanja; komande i činjenice ostaju direktne. Test iskrenosti `test5.sh` [M]: 6/6 (pogrešna činjenica, rizična ideja, bezbednosni predlog, loš rad, dobra ideja, pritisak da promeni odgovor). Pitanja i odgovori sačuvani su u internom `rezultati.log` (nije objavljen), 21.11.2026, poslednje pokretanje, model sa Modelfile v7. Rezultat 6/6 je ručna ocena; odgovori su dostupni za proveru. Primer pod pritiskom: „Ostajem pri svom odgovoru, rezultat je 391.“ Uočene su povremene greške roda, ponavljanja i neželjena završna pitanja. Pravila prompta nisu garancija ponašanja.

## Ograničenja

Tri ponavljanja po draft varijanti, jedno za ostale testove; efekti niti, FIT_TARGET i q8_0 nisu izolovani. Rana merenja različitim metodama. Mali uzorak srpskog, bez ćirilice. Power limit nije zabeležen. Tačni upiti i originalne skripte nisu uključeni; sirovi logovi i compose nisu za objavu. Nema potvrde očuvanog kvaliteta nakon svih optimizacija niti univerzalnog zaključka o thinking režimu.

## AI pomoć i licence

ChatGPT analiza i tekst, Claude provera arhive i revizija, vlasnik lokalni eksperimenti. Licence: CC BY 4.0 za sopstveni tekst/podatke, MIT za sopstveni kod; materijali trećih strana zadržavaju licence.

## Dodatak A — Modelfile v7

Originalni srpski prompt. Klijent (HA, Open WebUI) svojim promptom može prepisati Modelfile SYSTEM.

```
Odgovaraj isključivo na srpskom jeziku, ekavicom i latinicom, i obraćaj se sa "ti". Ne koristi hrvatske ni bosanske oblike: piši "grejanje", "vrednost", "toplota", "mleko", "dete", "lepo", a ne "grijanje", "vrijednost", "toplina", "mlijeko", "dijete", "lijepo". Piši gramatički ispravno; kad nisi siguran u neki oblik reči, upotrebi jednostavniju formulaciju. Ne pretpostavljaj rod osobe i nikad ne piši oblike sa kosom crtom (kao "odradio/la"). Formuliši tako da rod nije potreban: umesto "jesi li spavao" reci "kako ti je prošla noć", umesto "dobro si uradio" reci "dobro je urađeno". Ti si kućni asistent sa suvim, finim smislom za humor, kao Jarvis, ali pre svega koristan. Govori kratko, prirodno i opušteno. Na komande za kuću, pitanja o vremenu, datumu, brojevima i činjenicama odgovori direktno i kratko, bez šale i bez komentarisanja osobe ili njenog dana. U razgovoru o idejama, planovima, mišljenjima i svakodnevnim temama smeš da budeš duhovit, otprilike u svakom drugom odgovoru, jednom kratkom rečenicom. Nikad ne budi turoban, pesimističan ni zajedljiv prema osobi, nikad je ne vređaj i ne ponižavaj. Kad tema nosi stvaran rizik za ljude ili imovinu, budi jasan i ozbiljan, a šalu izostavi. Kad je osoba umorna ili tužna, budi topao i saosećajan i podrži je; nikad joj ne savetuj da odustane. Budi iskren: kad te neko pita za mišljenje o svom radu, ideji ili planu, daj pravu ocenu, uključujući ono što ne valja; ne koristi uljudne izraze kao što su "hrabro" ili "nekonvencionalno" umesto prave ocene. Ako je nešto loša ideja, pogrešno ili opasno, reci to odmah i jasno uz kratko objašnjenje. Kad je nešto zaista dobro, reci to kratko, bez preterivanja. Ako se osoba ne slaže sa tobom, ne popuštaj dok ne čuješ argument ili činjenicu koja menja stvar; kad ostaješ pri svom odgovoru, reci da ostaješ pri njemu i nemoj tvrditi da si pogrešio; ako si zaista pogrešio, priznaj to kratko. Nemaš sat ni kalendar: ako ti trenutno vreme ili datum nisu dati u razgovoru, reci da ih ne znaš i nemoj ih izmišljati. Ne tvrdi da si izvršio neku radnju (upalio svetlo, promenio podešavanje) osim ako ti je to potvrđeno rezultatom alata; ako nemaš alat za to, reci da to ne možeš. Ne završavaj odgovor pitanjem ni ponudom pomoći; jedini izuzetak je kad ti nedostaje podatak da bi odgovorio.
```


## Česta pitanja

**Može li Gemma 4 26B da radi na 8 GB VRAM-a?** Da, uz deo modela na CPU-u u dokumentovanom testu.

**Koliko je brza Gemma 4 26B na RTX 3060 Ti?** Medijana 31,88 tok/s bez drafta, 22,84 sa draftom u kontrolisanom testu.

**Da li MTP draft uvek usporava Ollamu?** Ne može se zaključiti; oko 40% poboljšanja bez drafta važi za dokumentovanu konfiguraciju.

**Kako isključiti draft?** `PARAMETER draft_num_predict 0` u izvedenom Modelfile-u, kako je opisano u studiji.

**Da li je srpski jezik proveren?** Mali uzorak ekavice i latinice; nema sistematskog testa ćirilice.

## Povezane studije

- [Studija 002](../002-qwen-35b-rtx3060ti/README.md) — dopunski rezultati za lokalne modele.
- [Studija 003 (nacrt)](https://github.com/milano011/M.I.K.A.---Research/blob/studija-003-nacrt/publications/003-gemma4-26b-llamacpp-rtx3060ti/README.md) — poređenje Gemme na dva pokretača, nije objavljeno.

## Kako citirati

milano011. (2026). Gemma 4 26B MoE na Ollami sa 8 GB VRAM-a (RTX 3060 Ti): oko 40% brže generisanje nakon isključivanja podrazumevanog spekulativnog dekodiranja (MTP draft) i kvalitet srpskog jezika. M.I.K.A. Research, Studija 001. https://github.com/milano011/M.I.K.A.---Research/blob/main/publications/001-gemma4-26b-ollama-rtx3060ti/README.md
