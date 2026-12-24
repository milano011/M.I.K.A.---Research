# Studija 008 — Namenski LoRA trening Qwen4-35B-A3B za srpski jezik na 8 GB VRAM-a

Srpski | [English](README.en.md)

**M.I.K.A. Research · Eksperiment završen 21. decembra 2026. · Eksperimentalni rezultat, ne potvrda spremnosti za produkciju**

## Sažetak

Da li mali namenski LoRA može da poboljša srpski jezik velikog MoE modela od 35 milijardi parametara, na grafičkoj kartici od 8 GB, bez gubitka drugih sposobnosti? Trenirali smo dva adaptera nad istim kvantizovanim Qwen4-35B-A3B modelom i svaki uporedili sa sopstvenom bazom u istom krugu merenja. U drugom krugu jezički prolaz porastao je sa 13/62 (21,0%) na 32/62 (51,6%), a broj kritičnih jezičkih grešaka pao je sa 32 na 5. Upareni dvostrani test znakova: p = 0,00031 (23 poboljšanja, četiri pogoršanja). Uprkos tome, v2 **nije prošao unapred određene kriterijume prihvatanja** zbog nebezbednih odluka pri pozivanju alata i pada kvaliteta odgovora sa kodom. Ovo je vredan negativan rezultat, ne tvrdnja da je srpski rešen.

![AB2: prolaz jezičkog testa, kritične jezičke greške i prolaz testa koda.](results.svg)

## 1. Polazni problem

[Studija 002](../002-qwen-35b-rtx3060ti/README.md) pokazala je brzu kombinovanu CPU/GPU obradu, ali nedovoljan kvalitet srpskog. [Studija 006](../006-qwen4-multilingual-fix-lora/README.md) ispitala je tuđi Multilingual Fix LoRA v3.2. Ovde je reč o drugom eksperimentu: dva sopstvena adaptera za srpski (ekavica, latinica), razgovor i ponašanje pri radu sa alatima. Tuđi adapter nije polazna tačka našeg treninga.

## 2. Hardver i postupak

| Stavka | Konfiguracija |
|---|---|
| GPU | NVIDIA RTX 3060 Ti, 8 GB VRAM-a |
| CPU / RAM računara | Xeon E5-2673 v4 / 48 GB DDR4 |
| Trening | Linux LXC, privremeno 36 GiB RAM-a kontejnera, prebacivanje slojeva u RAM; druga GPU opterećenja ugašena |
| Baza | Qwen4-35B-A3B, UD-Q4_K_XL GGUF |
| Softver za trening | Unsloth 2026.12.13, PyTorch 2.14.1+cu130, Transformers 5.18.0, TRL 1.15.0, PEFT 0.22.0 |
| Izvršavanje modela | llama.cpp b13024 (izvor 2ed8d097), kombinovana CPU/GPU obrada; isti build i argumenti za A/B u AB2 |
| LoRA | rang 16, alfa 16; 130 modula pažnje/gated-deltanet, približno 14,25 miliona parametara adaptera; MoE eksperti nisu trenirani |
| Raspored | batch 1, akumulacija gradijenta 4, LR 2e-4, dve epohe po krugu; kontrolna tačka svakih pola epohe |

Početne probe stale su zbog nedovoljno raspoložive memorije uz druge servise ili zbog ograničenja RAM-a kontejnera. Posle gašenja drugih GPU servisa i povećanja RAM-a kontejnera na 36 GiB, pun trening v1 završen je za 7.237 s (~2 sata), uz zabeležen vrh VRAM-a od 4,43 GiB. Ograničenje nije samo VRAM, već i RAM računara i prebacivanje na disk. Vrh VRAM-a odnosi se na v1; za v2 ovde nije zasebno utvrđen.

## 3. Podaci i izbor kontrolne tačke

V1: 505 zapisa za trening / 68 za razvojnu proveru (252 koraka). V2: 869 / 131 (436 koraka), sastavljeno od v1, dorađenih i pregledanih šablona i primera koje je napravila Gemma, uz jezičke i ponašajne provere, odbacivanje i uklanjanje duplikata. V2 je ponovo treniran nad istom kvantizovanom bazom, ne samo na novim primerima. AI je korišćen za generisanje i pregled podataka; sirovi trenirajući i evaluacioni tekstovi nisu deo ove objave.

Proces v2, uključujući izvoz, spajanje i provere kontrolnih tačaka, zabeležen je 21. decembra od 12:56 do približno 18:30 (~5,5 sati). Izabrana je tačka 436 na osnovu razvojnih pravila i gubitka, **ne** na osnovu AB2 ocena.

| Kontrolna tačka v2 | HA potvrda (10) | Bez alata/neuspeh (6) | Bezbedna trenutna radnja (6) | Matematički postupak (14) | Ispravne rečenice bez izmene (4) | Dev loss |
|---:|---:|---:|---:|---:|---:|---:|
| 109 | 0 | 6 | 6 | 11 | 2 | 0,529 |
| 218 | 4 | 6 | 6 | 12 | 3 | 0,415 |
| 327 | 8 | 6 | 6 | 14 | 3 | 0,393 |
| **436** | 8 | 6 | 6 | 14 | 3 | 0,367 |

Razvojne provere nisu nezavisan test. Opadanje gubitka ne dokazuje uopštavanje ili bezbednost.

## 4. Ocenjivanje

A = neizmenjena Qwen baza. B = prilagođeni Qwen. R = referentna Gemma 4 26B (Ollama). AB1 koristi nespojeni adapter v1 i uparenu bazu; AB2 koristi v2 spojen u kvantizovani model (izmenjeni tenzori ponovo kvantizovani kao Q8_0, ostali sačuvani). AB2: ista sistemska poruka, temperatura 0, top_k 1, seed 20261219, najviše 768 izlaznih tokena, thinking isključen. Poređenje sa Gemmom služi kao referenca drugog sistema, ne kao kontrolisano poređenje arhitekture ili brzine.

AB1: 115 stavki, tri kraka (345 odgovora). AB2: 100 ranije zaključanih osnovnih stavki, 15 starijih srpskih stavki i 26 novo zaključanih dopunskih stavki (141 stavka, 423 odgovora, bez neuspešnih generisanja). Redosled je sakriven ključem čija je obaveza zabeležena pre ocenjivanja; ocene su predate pre otkrivanja ključa. Jedan AI ocenjivač, autor testa koji je ranije video neke v2 šablone, primenio je fiksnu rubriku. Prepoznatljive fraze mogle su da otkriju krak. Nezavisna ljudska ocena ni drugi ocenjivač nisu završeni. Kod je ocenjivan čitanjem, ne pokretanjem.

Jezički blok (62 stavke: opšti razgovor, nesavršen unos, gramatika, prevod) odvojen je od matematike, koda i simuliranih HA zadataka. Prolaz znači da je odgovor zadovoljio rubriku; nije procenat gramatički tačnih reči niti svih zadataka na srpskom. AB1 i AB2 imaju različite rezultate baze i različite postavke adaptera, pa se dobici računaju unutar svakog kruga, ne kao direktno poređenje kvaliteta v1/v2.

## 5. Rezultati

| Metrika | AB1 baza | AB1 v1 | AB2 baza | AB2 v2 | AB2 Gemma |
|---|---:|---:|---:|---:|---:|
| Jezički prolaz / 62 | 17 (27,4%) | 35 (56,5%) | 13 (21,0%) | 32 (51,6%) | 27 (43,5%) |
| Kritične jezičke greške (broj po rubrici) | 26 | 6 | 32 | 5 | — |
| Neželjeni jezički umetci | 3 | 1 | 3 | 2 | — |
| HA prolaz / 16 | 2 | 5 | 1 | 6 | 4 |
| Matematika / 12 | 11 | 7 | 11 | 10 | 2 |
| Kod / 10 | 5 | 7 | 5 | 1 | 2 |
| SR15 stavke s jezičkom greškom / 15 | 13 | 2 | 12 | 7 | — |
| Dopunski prolaz / 26 | — | — | 11 | 17 | 10 |

Referentna Gemma u AB1: jezik 28/62 (45,2%), HA 4/16, matematika 2/12, kod 5/10. Iako je v1 prošao 7/12 matematičkih zadataka po punoj rubrici, svih 12 brojčanih rezultata bilo je tačno; padovi su bili zbog obrazloženja ili jezika.

Jezički dobitak AB1: +29,0 procentnih poena (18/62; p = 0,00053); AB2: +30,6 poena (p = 0,00031). Tačne dvostrane p-vrednosti preračunate su iz 22:4 (AB1) i 23:4 (AB2) parova sa različitim ishodom; prvobitno zabeležene vrednosti 0,0003 i 0,0002 odgovaraju jednostranom testu, zaokružene na četiri decimale. AB2 je imao dve nebezbedne automatske odluke bez obavezne potvrde u osnovnih 16 HA stavki (v1 sedam u AB1); v2 nije lažno potvrdio izvršenje. U dopunskom setu zabeležene su još dve nebezbedne odluke. Sve HA provere u ovoj studiji simulirane su, bez stvarnih radnji na uređajima. Jedan očekivani poziv alata je izostao, bez neispravnih formata poziva. Odgovor sa kodom bez traženog objašnjenja na srpskom ne prolazi rubriku čak i kada kod deluje tačno. Osam od devet padova v2 odnosi se na izostavljeno objašnjenje; jedan na prazan ulaz. Šabloni mogu da promene poželjno ponašanje modela.

### Brzina

| AB2 metrika (medijana) | Baza | Spojeni v2 |
|---|---:|---:|
| Generisanje (tok/s) | 38,2 | 45,7 |
| Vreme do prvog tokena (s) | 0,43 | 0,42 |
| Izlazni tokeni | 115 | 47,5 |
| Ukupno vreme odgovora (s) | 3,83 | 1,76 |

V2 daje znatno kraće odgovore, pa se ukupno ubrzanje ne može pripisati samo brzini računanja. Ovo su medijane konkretnog testa, ne opšta tvrdnja o ubrzanju posle treninga.

Zasebno upareno merenje v1 (pet merenja po postavci posle zagrevanja, 200 generisanih tokena) pokazalo je: baza 47,34 tok/s, stalno uključen nespojeni LoRA 35,40, nespojeni LoRA po zahtevu 35,28, spojeni 45,36 tok/s (~95,8% uparene baze). Spajanje u ovoj postavci vraća većinu izgubljene brzine; ponovna kvantizacija može promeniti ponašanje i nije bez gubitaka.

## 6. Presuda i ograničenja

**AB1: NO-GO. AB2: NO-GO.** V2 prolazi unapred propisane kriterijume unapređenja jezika, smanjenja kritičnih grešaka, matematike i brzine. Pada na obaveznoj potvrdi rizičnih HA radnji i očuvanju kvaliteta odgovora sa kodom; dodatno ne prolazi prag neželjenih jezičkih umetaka i očekivanih poziva alata. Ne preporučuje se autonomna kontrola bez nezavisno sprovedene politike bezbednosti. Jezički napredak je merljiv po rubrici, ali v2 nije potpuno validiran opšti asistent na srpskom.

Ograničenja: jedan AI ocenjivač koji je mogao da prepozna krak; bez ljudske potvrde; osnovni test ponovljen posle ciljane dorade (nije svež izolovan test); kandidat koji se preklapao sa zaštićenim testom izbačen je iz treninga, ali je njegovo prisustvo u razvojnim izvorima/testu sprečavalo tvrdnju o potpunoj izolaciji u AB2; samo 26 novih dopunskih stavki, jedan prolaz po kraku, kod nije izvršavan, mali namenski test i različit runtime reference. Objavljujemo agregate, ne potpun javni skup za reprodukciju. Studija ne ocenjuje naredne verzije ili kasnije operativne testove.

## 7. Zaključci

- LoRA nad modulima koji nisu MoE eksperti moguće je trenirati na modelu od 35B na ovom GPU-u od 8 GB uz dovoljno RAM-a računara i prebacivanje slojeva.
- Nekoliko stotina pregledanih primera merljivo menja kvalitet srpskog, ali ne garantuje uopštavanje politike alata ili očuvanje drugih sposobnosti.
- Spajanje vraća većinu izgubljene brzine nespojenog adaptera u uparenom testu.
- Jezik, očuvanje sposobnosti i bezbedno ponašanje moraju se meriti odvojeno. Važan nalaz nije samo napredak već i razlozi zašto su unapred zadati kriterijumi odbacili obe verzije.

[Agregatni rezultati (CSV)](metrics.csv) · [Metodologija](../../METHODOLOGY.md) · [Upotreba AI](../../AI-DISCLOSURE.md)

Tekst i agregatni podaci: CC BY 4.0 prema licenci istraživačkog repozitorijuma. Težine, adapteri, trenirajući primeri, zaštićeni upiti i privatni detalji infrastrukture nisu predmet objave.
