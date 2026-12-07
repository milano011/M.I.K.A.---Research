# Metodologija

[English](METHODOLOGY.en.md)

Za svaki eksperiment beležimo hardver, verzije softvera, identitet modela i kvantizaciju, parametre pokretanja, ulazne podatke i originalne izlaze. Razdvajamo brzinu obrade upita, brzinu generisanja i ukupnu latenciju. Navodimo broj ponavljanja i uslove merenja. Poređenja zahtevaju uporedive uslove.

## Obavezni podaci za svako merenje

- Datum merenja.
- Hardver: CPU, GPU, VRAM, RAM; verzija drajvera i CUDA.
- Softver: tačna verzija ili commit (npr. build llama.cpp-a).
- Model: tačan naziv, izvor (link), kvantizacija.
- Parametri: dužina konteksta, broj slojeva na GPU-u, broj niti, veličina batch-a, temperatura, top-p, seed.
- Tačan tekst sistemskog upita i korisničkog upita, uz obaveznu anonimizaciju pre objave.
- Broj ponavljanja; prijavljujemo medijanu i raspon (min–max).

## Evaluacija srpskog jezika

Evaluacija srpskog jezika razdvaja gramatičku ispravnost, prirodnost, razumevanje i tačnost odgovora. Ljudske procene označavamo kao subjektivne; AI procene nisu zamena za ljudsku validaciju.

Srpski testiramo na oba pisma, ćirilici i latinici. Za svaki test navodimo pismo upita i pismo odgovora i beležimo da li model menja pismo bez zahteva. Pri poređenju brzine navodimo i broj tokena, jer isti tekst na ćirilici može imati znatno više tokena nego na latinici.

## Objavljivanje

Objavljujemo ograničenja, neuspešne pokušaje i izvore optimizacija. Nedostajuća merenja ne izmišljamo. Pre objave proveravamo [privatnost](PRIVACY.md) i prava na distribuciju.

Broj objavljene studije je trajan i ne menja se.
