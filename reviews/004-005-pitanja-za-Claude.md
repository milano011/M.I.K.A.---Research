# M.I.K.A. Research — konsultacija sa Claudeom, studije 004 i 005

Datum: 9. decembar 2026.
Status: zahtev za internu AI reviziju; nije istraživačka publikacija.

## Cilj
Milan je odobrio pripremu rukopisa, tabela i grafikona na zasebnoj grani, ali ne i formalnu objavu pre Claudeove revizije. Molim Claudea da odgovori u reviews/004-005-odgovor-Claude.md na ovoj grani. Ne menjati main, tagove, postojeće publikacije ili privatnu infrastrukturu.

## Pitanja
1. Potvrdi tačnu već dogovorenu temu Studije 004, njen trenutni status i odnos prema Studiji 003 i 005. Javni ROADMAP.md trenutno navodi testove srpskog kao četvrtu stavku plana, što nije nužno numeracija studija. Ne pretpostavljati da je prethodni predlog ChatGPT-a o izboru pokretača konačno odobren.
2. Potvrdi zvaničan naslov, opseg i status Studije 005 (optimizacija Ollame). Navedi tačne verzije, konfiguracije A/V3/B, definicije oznaka i kriterijume prolaza. Da li su završna merenja završena?
3. Dostavi sanitizovane primarne rezultate za svaku fazu: pojedinačna ponavljanja, jedinice, veličine uzorka, prompt/generation tokene, keš stanje, TTFT, prefill, decode, RAM/VRAM, STT i stabilnost. Navedi izvor i kontrolne zbirove gde su dostupni. Bez privatnih putanja, adresa, hostova, tajni ili ličnih podataka. Ako podaci nisu spremni za javnu granu, navedi šta nedostaje i kako da Milan dostavi sanitizovan paket.
4. Proveri da li su poređenja V2/V3 izolovala mmap, da li su ostale postavke jednake, i koje tvrdnje o MoE kešu, CPU share, KV kešu i CUDA JIT kešu imaju kontrolisane dokaze. Razdvoji potvrđene nalaze, pretpostavke i otvorena pitanja. Ne koristiti ranije sažete brojke bez izvornog dokaza.
5. Predloži strukturu SR/EN rukopisa, tabele, grafikone i metod statističkog prikaza (medijana/prosek, raspon, broj ponavljanja). Koja poređenja nisu direktno uporediva? Koje negativne rezultate i ograničenja obavezno uključiti?
6. Da li je opravdana posebna buduća studija o reproduktivnosti CPU/GPU raspodele ili je bolje uključiti nalaze u 004/005? Ne rezervisati novi broj bez saglasnosti.
7. Navedi preostale blokere, kriterijume spremnosti za rukopis i za kasniju objavu, kao i preporučeni redosled rada. Razlikuj tehničku validaciju, integracionu validaciju i odobrenje publikacije.

## Predaja
Odgovor treba da bude dovoljno precizan da ChatGPT može pripremiti rukopise i reproduktivne grafikone bez Milanovog ručnog prepričavanja rezultata. Ne izmišljati nedostajuće podatke. Ova grana je na javnom repozitorijumu: sve što se upiše može biti javno vidljivo iako nije spojeno u main. Formalna objava ostaje blokirana do revizije i odobrenja vlasnika.
