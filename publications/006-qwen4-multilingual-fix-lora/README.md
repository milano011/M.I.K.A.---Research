# Studija 006 — Qwen4-35B-A3B pre i posle Multilingual Fix LoRA v3.2

Srpski | [English](README.en.md)

**M.I.K.A. Research · 18.12.2026. · v1.0 · Objavljen pilot test (nije recenziran nezavisno)**

## Sažetak

U 15 uparenih upita na srpskom jeziku bez i sa postojećim Multilingual Fix LoRA v3.2 adapterom, svih 30 odgovora završilo se oznakom `stop`. Dva jasna neželjena engleska umetanja u osnovnom modelu nisu se pojavila u odgovarajućim odgovorima sa adapterom. Ipak, gramatičke, leksičke i druge greške ostale su česte, a ukupno trajanje API zahteva poraslo je sa **105,666 na 155,980 s (+47,62%)**. B je bio sporiji u 14 od 15 parova. Zaključak: adapter nije dokazano rešenje za prirodan standardni srpski jezik u lokalnom glasovnom asistentu. Ovo je mali pilot, bez nezavisne ljudske jezičke validacije.

![Ukupno trajanje 15 zahteva: A 105,666 s; B 155,980 s; +47,62%.](timing.sr.svg)

## 1. Cilj i metod

[Studija 002](../002-qwen-35b-rtx3060ti/README.md) dokumentovala je 45,56 tok/s u drugom benchmarku Qwena, ali srpski nije zadovoljio kriterijume projekta. Ovaj pilot ispituje da li gotov adapter popravlja izlaz na istih 15 pitanja (pomoć u svakodnevnim zadacima, prevod, gramatika, objašnjenja i tehnički saveti), sa istim sistemskim promptom V1. Nije rađen sopstveni trening adaptera.

Prema [model card-u autora](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA), adapter LPFchan Global v3.2 (GGUF F16, rank 37, oko 17,67 MiB) primenjuje prigušivanje neželjenih izlaznih tokena. Srpski je naveden u ćiriličnoj grupi, ne posebno u latiničnoj; izmene verzije 3.2 odnose se na tradicionalno kinesko pismo. Nije namenski gramatički adapter za srpski. Licenca prema izvoru: Apache-2.0. Precizna revizija i hash korišćenog adaptera nisu dostupni.

| Stavka | Podatak |
|---|---|
| Datum testa | 18.12.2026. |
| Model | Qwen4-35B-A3B, Unsloth UD-Q4_K_XL GGUF |
| Pokretač | llama.cpp, kontekst 16.384; tačan build/digest nije zabeležen u dostupnom izvodu |
| GPU | RTX 3060 Ti 8 GB |
| Referentni inventar | Xeon E5-2673 v4, 48 GB RAM, LXC 32 GiB + 2 GiB swap; drajver 580.178.04, prijavljena CUDA 13.0 (raniji inventar) |
| A | Bez LoRA |
| B | Sa Multilingual Fix LoRA v3.2 |
| Dizajn | 15 istih upita, jedan odgovor po upitu po uslovu, izolovan test bez Strate |
| Izvor | Dostavljeni terminalski ispis sa pojedinačnim odgovorima, trajanjem API zahteva i oznakama završetka |

Sva 30 odgovora i pojedinačna vremena provereni su iz izdvojenog zapisa. Javno objavljujemo izvedene numeričke podatke u [paired-metrics.csv](paired-metrics.csv) i odabrane kratke jezičke primere. Puni sistemski prompt, upiti i celoviti odgovori nisu objavljeni. Zbog toga je provera zbirnih metrika ponovljiva iz CSV-a, ali potpuna nezavisna reprodukcija jezičke evaluacije nije moguća iz javnog paketa.

## 2. Performanse

| Metrika | A — bez LoRA | B — sa LoRA | Razlika / napomena |
|---|---:|---:|---|
| Završetak `stop` | 15/15 | 15/15 | Svih 30 |
| Zbir trajanja API zahteva (s) | 105,666 | 155,980 | **+50,314 s (+47,62%)** |
| Prosek (s) | 7,0444 | 10,3987 | +3,3543 s |
| Medijana (s) | 7,931 | 10,800 | +36,17% u odnosu medijana |
| Raspon (s) | 2,583–11,500 | 2,824–19,533 | 15 upita po uslovu |
| Medijana uparenih razlika B−A (s) | — | — | +3,043 |
| B sporiji od A | — | 14/15 | SR13 jedini brži u B |
| Jedinice odvojene belinama | 1575 | 1724 | +9,46%; nisu model-tokeni |
| Minimum uzorkovanog slobodnog VRAM-a (MiB) | 1408 | 1398 | −10 MiB |
| TTFT, PP, TG tok/s, broj model-tokena | N/D | N/D | Nisu dostupni |

Zbir pojedinačnih vremena u A je 105,666 s; završni serverski pregled prikazao je 105,66 s (razlika 0,006 s). Koristimo zbir pojedinačnih vremena. Zbir B se poklapa. B odgovori su ukupno duži po broju jedinica odvojenih belinama. Rast ukupnog trajanja **nije** merenje gubitka brzine generisanja tokena niti dokaz da ga je izazvao isključivo adapter. Minimumi VRAM-a su uzorkovane vrednosti, ne mera alokacije adaptera.

## 3. Jezički nalazi

U svih 15 A i B odgovora pregledom nisu otkriveni ćirilični ili Han znakovi. U A su nađena dva jasna neželjena umetanja engleskih reči u srpsku prozu (SR02 i SR04); u B nema označenih primera te uske kategorije. Namerni citati engleskih reči i tehnički termini nisu brojani. Ovo ne znači da B ne sadrži leksičke deformacije ili da je rešen problem prebacivanja jezika uopšte.

Retrospektivni, neslepi pregled jednog AI alata označio je bar jednu jasnu gramatičku, ortografsku ili leksičku nepravilnost u **11/15 A i 10/15 B odgovora**. U oba uslova označeno je osam parova; samo A tri, samo B dva, nijedan dva. Oznake nisu ljudski validirane, kategorije nisu unapred zaključane; odsustvo oznake ne znači potpuno ispravan odgovor niti semantički PASS. Rezultat nije zbirni skor kvaliteta.

| Par | A (bez LoRA) | B (sa LoRA) | Zapažanje |
|---|---|---|---|
| SR02 | „possible je“ | „kapice vode“ | Englesko umetanje nestaje; leksička greška ostaje. |
| SR04 | „six-sided zvezdice“ | „u oblacima koje“ | Englesko umetanje nestaje; ostaje greška u slaganju. |
| SR05 | „Trebale bi mi merdevine“ | „Treba mi za sitna popravka“ | Nova padežna greška posle predloga. |
| SR07 | „radni glagolski imenice“ | „radni glagolski pridež“ | Termin je ispravljen; oba menjaju „poneo“ u „doneo“, što menja značenje. |
| SR09 | „tvornik“ | „instrumentalu“ | Termin je ispravljen; B ipak dodaje neutemeljeno objašnjenje. |
| SR13 | „lakim putom“ | „Bez truda i rada nema znanja i veštine.“ | Prirodnija formulacija u ovom paru. |
| SR14 | „forenicu ladice“ | „Svaka alata“ | Oba imaju leksičke ili gramatičke greške. |
| SR15 | „ne reaguješ preterano“ | „želi da ti kažeš“ | B uvodi nepravilnu konstrukciju. |

Izdvojeni fragmenti su doslovni delovi generisanih odgovora; nisu preporučene formulacije. SR07 posebno pokazuje zašto površna leksička korekcija ne garantuje očuvanje značenja.

## 4. Ograničenja i sledeći koraci

- Samo 15 pitanja na jednom modelu i hardveru, jedna realizacija uslova; nema ponavljanja, zaključanog holdout-a ni slepe nezavisne ljudske ocene.
- Nema datiranog manifesta argumenta pokretača oba uslova, punih sampling parametara, hash-eva modela/prompta, preciznog adapter hasha, kontrolisanog redosleda ili dokaza identičnog cache stanja i opterećenja.
- Javni CSV omogućava ponovni obračun metrika, ne samostalnu jezičku anotaciju punog korpusa.
- Nije testiran učinak na ćirilične zadatke, glasovni režim, Home Assistant, Blender ili druge jezike.
- Sledeći korak: ponavljanja sa dokumentovanim parametrima i token-level merenjima, slepa ljudska evaluacija ekavice i latinice, odvojeni skup ćiriličnih pitanja i zaključani holdout. Posebno uporediti namenski jezički trening sa token-maskiranjem.

**Operativni zaključak:** NO-GO za zamenu Gemme ovom LoRA konfiguracijom u glasovnom režimu, na osnovu ovog pilota. Qwen ostaje kandidat za istraživanje drugih zadataka i ciljane jezičke dorade. Eksperiment i analiza dostupnog zapisa su završeni; potvrđivanje jezičkog efekta ostaje otvoreno.

## 5. Podaci i transparentnost

- [CSV: 15 uparenih merenja](paired-metrics.csv) · [Opis kolona](DATA.md) · [Metodologija projekta](../../METHODOLOGY.md)
- Vlasnik projekta inicirao je eksperiment i odobrio javnu objavu. ChatGPT je obradio zapis, proverio račun, izvršio retrospektivnu AI jezičku procenu i pripremio dokumentaciju i prevod. Dodatna revizija Claudeom nije obavljena zbog nedostupnosti; nezavisna ljudska recenzija nije sprovedena.
- [Osnovni GGUF model](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) · [Multilingual Fix LoRA](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA)
- Tekst i izvedeni podaci: [CC BY 4.0](../../LICENSE). Materijali i modeli trećih strana zadržavaju svoje licence.

## Nastavak istraživanja

[Studija 008 — namenski LoRA trening za srpski](../008-qwen-serbian-lora-v2/README.md) dokumentuje dva sopstvena adaptera trenirana nad istom kvantizovanom Qwen bazom, odvojeno od ovog eksperimenta sa tuđim adapterom.
