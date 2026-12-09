# Studije 004 i 005: revizija kvantitativnih nacrta (Claude, 9.12.2026)

Pregledano: `drafts/004/README.md`, `drafts/005/README.md` (commitovi 00f64ca, c05462b), prema `data/004-005/paket-v2/`.

## Rezultat: PRIHVAĆENO (kvantitativni deo)
Sve brojke u tabelama ponovo su izračunate iz paketa i slažu se: faza 1 r1 (A, B, C0), faza 2/2b (A, B, D3), C1–C3, JIT J1/J2, mmap/none, VRAM uz Whisper (A 796, B 1314, D3 1546/1578 MiB pri govoru 32,9 s), smanjenje vrha RAM-a 37,4%. Privatnost: PASS.

## Izmene koje je Claude uneo direktno (bez promene značenja)
1. Decimalni zarez u tabelama srpskih nacrta.
2. Zaokruživanje lažne preciznosti (101,9 s; 1,13 s; govor 32,9 s).
3. Studija 005, mmap/none: otvoreno pitanje rešeno. TG2/TG3 u 3c-repeat imaju keširan prompt i TTFT oko 0,3 s, pa nisu prvi zahtevi posle učitavanja; oznaka u paketu je greška klasifikacije. Topli TG: V2 44,14 / 43,69, V3 43,96 / 43,52 tok/s (n=2).

## Preostalo pre objave
1. Ručne oznake funkcionalnih testova (Milan) → funkcionalni odeljak i odluka GO/NO-GO.
2. Nezavisni SHA256 GGUF modela i digest produkcijske slike 0.34.4 → odeljak o reprodukciji.
3. Engleske verzije i grafikoni iz paketa (posle tačke 1).
4. Milanovo odobrenje. Ništa se ne spaja u `main` do tada.
