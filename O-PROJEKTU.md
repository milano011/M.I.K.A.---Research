![M.I.K.A. Research](banner.jpg)

# Šta sam naučio praveći kućnog asistenta na srpskom

Srpski | [Sve studije](README.md)

M.I.K.A. (Moj Inteligentni Kućni Asistent), ili narodski receno - Mika, je kućni asistent koji govori srpski i radi potpuno lokalno: na kućnom serveru, bez interneta i bez pretplate, na običnoj grafičkoj kartici od 8 GB. Vodi računa šta imamo u frižideru i zamrzivaču, pravi spisak za kupovinu koji stiže na telefone i podseća na obaveze. A usput malo i popricamo o svemu i svacemu.

Nisam programer, po struci sam art direktor. Kod pišu AI alati, moje su ideje ali i da odlučim kako nešto treba da radi i kada nije dovoljno dobro. Sve što pri tome testiram objavljujem ovde, sa tačnim podešavanjima i podacima, da drugi ne bi morali da nagađaju.

Ovo je kratak pregled, bez tabela. Detalji su u studijama.

## 1. Ne treba skupa oprema

Veliki jezički modeli zvuče kao nešto za šta treba kartica od nekoliko hiljada evra. Ne mora. Današnji savremeni modeli koriste samo mali deo sebe za svaku reč, pa veći deo može da stoji u običnoj memoriji računara, a grafička kartica od 8 GB radi ostalo. Mika piše brže nego što čovek čita.

## 2. Za srpski je model važniji od brzine

Isprobao sam više modela. Jedan od najbržih je na srpskom ubacivao ijekavicu, grešio u rodu i povremeno izmišljao reči, čak i uz jasno uputstvo. Ispostavilo se da isti problem prijavljuju i za nemački i druge jezike. Drugi model (Gemma 4) piše čist srpski, ekavicu i latinicu. Izabrao sam njega, iako je malo sporiji.

## 3. Isti model, isti računar, a duplo drugačija brzina

Program koji pokreće model i njegova podešavanja menjaju mnogo. Isti model na istoj kartici, istog dana, radio je oko 32 ili oko 47 „reči" u sekundi, samo u zavisnosti od programa i podešavanja. Sama nadogradnja programa na noviju verziju gotovo ništa nije promenila. Razliku je napravilo tek podešavanje.

## 4. Sitnice koje kvare utisak

Asistent kome za prvi odgovor posle restarta treba dva minuta deluje pokvareno, iako nije. Uzrok je bio to što kartica svaki put iznova priprema isti kod. Kad sam to sačuvao trajno, prvi odgovor je stigao za par sekundi.

Isto važi i za glas: srpski glas koji naglašava „devetnAest" ili decimale čita kao „zapeta" odmah zvuči strano.

## 5. AI razume, kod upisuje

Najgora greška asistenta nije kad ne zna. Najgora je kad ne razume, a kaže „U redu". Zato kod Mike model samo razume rečenicu, a šta se stvarno upisalo i šta se stvarno desilo, odlučuje i proverava običan kod. Brisanje i izmene traže potvrdu. Ako nije razumeo, pita drugačije.

Na forumima vidim da ljudi koji prave slične asistente udaraju u isti zid, i da do istog zaključka dolaze posle mnogo pokušaja. Drago mi je da sam svojom idejom i resenjem to predupredio, pa sam izbegao mnogo ponavljanja i testiranja.

## Kako radim

- Svaka brojka u studijama je izmerena na mom serveru, istog dana i pod istim uslovima, najčešće tri puta.
- Pišem i šta nije uspelo i šta nisam mogao da proverim.
- AI alati mi pomažu da pokrenem testove, pregledam rezultate i pišem na engleskom. Merenja su stvarna, a podaci su javni.

## Studije

1. [Gemma 4 na Ollami: brzina na kartici od 8 GB](publications/001-gemma4-26b-ollama-rtx3060ti/README.md)
2. [Qwen na llama.cpp: brz, ali slab srpski](publications/002-qwen-35b-rtx3060ti/README.md)
3. [Gemma 4 na llama.cpp](publications/003-gemma4-26b-llamacpp-rtx3060ti/README.md)
4. [Stara Ollama, nova Ollama i llama.cpp, isti dan](publications/004-gemma4-26b-runtime-selection/README.md)
5. [Kako podesiti novu Ollamu](publications/005-gemma4-26b-ollama-optimization/README.md)
