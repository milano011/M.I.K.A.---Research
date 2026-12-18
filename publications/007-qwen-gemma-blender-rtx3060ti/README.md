# Studija 007 — Qwen4-35B-A3B i Gemma 4 26B: autonomno 3D modelovanje u Blenderu na RTX 3060 Ti 8 GB

Srpski | [English](README.en.md)

**M.I.K.A. Research · 18.12.2026. · v1.0 · Objavljen pilot osnovnog poređenja**

## Sažetak

Dva lokalna jezička modela dobila su isti zadatak da samostalno modeluju kuhinjski element, izvezu ga za KeyShot i renderuju. Od tri osnovna pokušaja po modelu, Qwen je proizveo BLEND i FBX u sva tri, Gemma u jednom. Vlasnik projekta ocenio je dva Qwenova rezultata kao isporučiva za dalji rad u KeyShotu, treći kao rezultat kome treba jedna konstrukcijska ispravka. Jedini Gemmin model nije bio upotrebljiv. Ovo je mali praktični pilot: porede se dve radne konfiguracije, ne izolovane sposobnosti modela. Potpuni numerički izveštaji geometrije i ukupna vremena svakog pokušaja nisu dostupni.

![Tri osnovna pokušaja po modelu: Qwen 2 isporučiva, 1 za ispravku; Gemma 0 isporučivih, 1 neupotrebljiv, 2 nezavršena.](outcomes.sr.svg)

## 1. Cilj i zadatak

Proveriti da li lokalni LLM sa pristupom terminalu i Blender Python API-ju može da prevede specifikaciju na srpskom u odvojen, organizovan i izmenljiv 3D model, pripremljen za KeyShot, bez ručnog modelovanja tokom početnog pokušaja.

Referentni element: samostojeći donji kuhinjski element, 60 × 60 × 90 cm bez ručki, sa soklom od 10 cm, pločama i frontovima od 18 mm, razmakom između frontova od 2 mm, radnom pločom od hrasta debljine 38 mm, fiokom pune širine, dvoja vrata, unutrašnjom pregradom i policom. Tri metalne ručke; bela mat površina korpusa i frontova; antracit sokla. Zadatak predviđa 19 imenovanih delova, odvojenu studijsku scenu, pregledni i konačni render, Python skriptu i BLEND/FBX izvoz.

Za svaki model planirana su tri nezavisna osnovna pokušaja (A) u novim razgovorima i praznim projektnim direktorijumima, uz isti zajednički prompt i pravila rada; dozvoljeno najviše 30 minuta po pokušaju, bez intervenisanja tokom A. Posle prvog pokušaja izveden je i pokušaj izmene B u istom razgovoru: širina 80 cm, sokla 12 cm, ukupna visina ostaje 90 cm. A je arhiviran pre B. Raniji razvojni Q06 pilot ne ulazi u ovih šest pokušaja.

## 2. Okruženje i metod

| Stavka | Qwen | Gemma |
|---|---|---|
| Model | Qwen4-35B-A3B, UD-Q4_K_XL GGUF | Gemma 4 26B-A4B MoE, Q4_K_M |
| Pokretač | llama.cpp, vizuelni režim sa BF16 projektorom | Ollama, V3 testna konfiguracija |
| Kontekst | 32.768 | 32.768 (potvrđen load) |
| GPU | RTX 3060 Ti 8 GB | RTX 3060 Ti 8 GB |
| Dodatno | MoE cache 1024 MiB, CPU share 0,96 | Efektivna detaljna raspodela težina nije potvrđena |
| Blender | bpy 4.5.18 LTS | bpy 4.5.18 LTS |

Referentni host: Xeon E5-2673 v4, 48 GB RAM. Oba modela koristila su isti Blender worker, terminalski alat i zajednička pravila za generisanje skripte, pregled, korekciju, izvoz i prikaz rezultata; LLM-ovi nisu pokretani istovremeno. Generisani kod izvršavan je lokalno. Zajednička eksport skripta predviđa izvoz samo geometrije modela, pečenje proceduralnih materijala i ponovni uvoz radi kontrole izvoza. Na probnom sintetičkom modelu pre poređenja potvrđen je KeyShot import i prikaz teksture. To ne garantuje ispravnost svih kasnijih izvezenih modela.

Sva šest A foldera arhivirana su uz prijavljenu uspešnu proveru SHA-256 manifesta; vlasnik je zatim pregledao četiri rezultata sa BLEND/FBX pod neutralnim oznakama bez imena modela. Posle ocenjivanja potvrđeno je povezivanje oznaka sa izvornim pokušajima. Kriterijumi: konstrukcija, raspored delova, vizuelni pregled, praktična upotrebljivost u KeyShotu; tri kategorije: isporučivo, jedna ispravka ili neupotrebljivo. Zasebno evidentiramo pokušaje koji nisu proizveli model. „Isporučivo” je ocena vlasnika za dalji rad, ne sertifikat geometrijske usaglašenosti.

## 3. Rezultati svih osnovnih pokušaja

| Pokušaj | BLEND + FBX | Direktorijum tekstura | Ocena vlasnika / ishod | Zapažanje |
|---|---|---|---|---|
| Q-A01 | Da | Da | Jedna ispravka | Pregrada se proteže kroz prostor fioke. |
| Q-A02 | Da | Da | Isporučivo | Dobra geometrija, izgled drveta zahteva doradu. |
| Q-A03 | Da | Da | Isporučivo | Dobra geometrija, izgled drveta zahteva doradu. |
| G-A01 | Da | Ne | Neupotrebljivo | Uska fioka, nepotpuna pregrada i bez vidljive teksture. |
| G-A02 | Ne | Ne | Nezavršen | Nevalidan JSON argument alata; prazne SPEC i build datoteke. |
| G-A03 | Ne | Ne | Nezavršen | Pokušaj pozivanja nedostupnog Blender CLI-ja umesto raspoloživog bpy; bez BLEND/FBX. |

Direktorijum tekstura označava prisustvo direktorijuma u arhivi, ne proveru tačnosti ili kompletnosti tekstura.

| Metrika | Qwen (n=3) | Gemma (n=3) |
|---|---:|---:|
| Generisani BLEND i FBX | 3/3 | 1/3 |
| Isporučivo prema vlasniku | 2/3 | 0/3 |
| Jedna ispravka | 1/3 | 0/3 |
| Generisano, ali neupotrebljivo | 0/3 | 1/3 |
| Bez BLEND/FBX | 0/3 | 2/3 |

Neutralna veza potvrđena ispisom vlasnika 18.12.2026: MODEL-1 → Q-A02, MODEL-2 → G-A01, MODEL-3 → Q-A03, MODEL-4 → Q-A01. Ocenjivač je vlasnik projekta i korisnik KeyShota; nije nezavisna recenzija. Model je biran na osnovu praktične upotrebljivosti, ne samo prisustva fajlova.

## 4. Naknadna izmena B

Qwen: zahtev za izmenu odbijen je zbog 32.849 tokena naspram limita od 32.768, pre nastavka modelovanja. Gemma: sačuvani su izmenjeni BLEND, FBX i renderi; model je prijavio 80 cm širinu, 12 cm soklu i 90 cm visinu, ali stvarne mere nisu potvrđene. Vlasnik je vizuelno ocenio izmenu kao lošu; prikaz rendera modelom nije potvrđen. Nijedna konfiguracija nije dokazano završila prihvatljivu izmenu B. To ne umanjuje broj osnovnih A pokušaja, koji su zasebni.

## 5. Ograničenja

- Jedan predmet, tri početna pokušaja po modelu i jedan pokušaj izmene po modelu; nisu reprezentativni za sve 3D zadatke.
- Porede se cele konfiguracije modela, pokretača i integracije sa alatima. Nema izolovanog testa sposobnosti samih težina.
- Pojedinačni numerički izveštaji pomoćnog geometrijskog merača R3 za ove modele, kompletne mere, kompletni izvozi razgovora, efektivni sampling i ukupna vremena svih pokušaja nisu dostupni u materijalu za objavu. Nema uporedivog vremena do upotrebljivog modela ili kompletnog VRAM maksimuma. Ne izvodimo procente ubrzanja ni konačne numeričke geometrijske skorove.
- Ocene su vizuelno-praktične, sa jednim korisnikom; slepljenje je primenjeno preko neutralnih oznaka, ne nezavisnim stručnim panelom.
- Potpune skripte, modeli, promptovi, renderi i sirovi privatni logovi nisu javno distribuirani; [CSV](attempts.csv) daje numerički i kategorijski pregled svih šest pokušaja, ne potpuni reproduktivni paket.
- Planirani testovi optimizacije razmišljanja i složeniji stvarni predmeti nisu obuhvaćeni ovim pilotom.

## 6. Zaključak

U osnovnom pilotu Qwen je ubedljivo uspešnija konfiguracija za autonomno modelovanje datog elementa: dva od tri rezultata ocenjena su kao isporučiva, treći zahteva jednu ispravku. Gemma nije proizvela nijedan upotrebljiv rezultat u ovom skupu. Oba sistema imaju problem sa naknadnim izmenama; teksture i geometrija zahtevaju dalje provere za profesionalni rad.

Qwen je preferirani kandidat za naredne 3D eksperimente, ali ovaj nalaz ne znači da je bolji za sve zadatke, posebno ne za prirodan srpski govor (videti [Studiju 006](../006-qwen4-multilingual-fix-lora/README.md)).

## 7. Transparentnost

Vlasnik je odredio zadatak, upravljao eksperimentima, ocenio modele i odobrio objavu. Claude je učestvovao u izradi protokola i zajedničkog izvoznog postupka; ChatGPT je pomogao u planiranju, pripremi, analizi, kontroli dokumentacije i prevodu. Codex je tehnički pregledao ranije kandidate validatora, ne sam završni nalaz ove studije. Dodatni Claudeov pregled završne publikacije nije obavljen zbog nedostupnosti; nema nezavisne stručne recenzije.

[Podaci: svih šest A pokušaja](attempts.csv) · [Metodologija](../../METHODOLOGY.md) · [Privatnost](../../PRIVACY.md) · [CC BY 4.0](../../LICENSE).
