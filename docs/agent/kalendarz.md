# Kalendarz dostaw (Europe/Warsaw)

**Od 6.11 (decyzja Michała 5.11): 3 dostawy dziennie – 9:00 rolka (IG + TikTok), 13:00 post tylko na TikTok (karuzela zdjęć 9:16, 4 slajdy), 18:00 rolka (IG + TikTok). Każda dostawa = 1 materiał + opis. Nic więcej** (bez wariantów B, bez wersji z lektorem, bez paczek zbiorczych). Procedura: skill `szkola-klamala-agent`, sekcja „Dostawa”.

Agent czyta ten plik na starcie. Kolumna „Źródło”:
- **spec: plik#post_id** – scenariusz gotowy, tylko render (`dostawa.py`) i opis z podanego pliku;
- **NOWA** – agent sam wybiera temat (fabryka: research → weryfikacja w 2 źródłach → scenariusz C), dopisuje tu spec i opis.

**Od 9.11 (decyzja Michała 8.11):** każda rolka w stylu Dynamic Visual Engine (skill `szkola-klamala-dynamic-visual`) i według zasady dziennikarstwa śledczego (skill `szkola-klamala-redakcja`, sekcja 7a).

**Uwaga 7.11:** po zamachu w Krakowie (7.11) przez kilka dni bez rolek o broni i bez zaczepnych rolek o policji; nigdy treści wykorzystujących to wydarzenie.

Po wysłaniu agent zmienia status na **wysłane**. **Decyzja Michała 8.11: „Masz kontynuować do odwołania”** – gdy brakuje dni, agent sam je dopisuje i robi materiał jako NOWA (pełna weryfikacja). Reguła: 9:00 – prawo/finanse/motoryzacja/medycyna/ciekawostka; 13:00 – karuzela 9:16 z wiedzy ogólnej (kosmos, ciało, mózg, rekordy; szablon B, **nie policja**, temat inny niż rolki tego dnia); 18:00 w pon., śr., pt. – „Co może policja”, w pozostałe dni (wt., czw., sob., nd.) – **NEWS: rolka z bieżących informacji** (skill `szkola-klamala-sledczy`, decyzja Michała 10.11: agent jak dziennikarz śledczy). Link od Michała ma pierwszeństwo przed kalendarzem.

> **Od 12.11:** każda rolka 9:00 i 18:00 najpierw z gorących tematów (sledczy.py + test kontrowersji); wpis w tabeli jest rezerwą, gdy żaden news nie przejdzie weryfikacji.

| Data | Pora | Rolka | Źródło (spec) | Opis | Status |
|---|---|---|---|---|---|
| czw. 5.11 | 9:00 | IKE – 28 260 zł przepada 31.12 | `specs/tydzien_4-8.11_r2-9.json#finanse_ike_limit` | `docs/agent/opisy/tydzien_4-8.11.md` (czw. 5.11, IKE) | wysłane (5.11 rano) |
| czw. 5.11 | 18:00 | Co może policja #4 – kontrola osobista | `specs/tydzien_4-8.11_r2-9.json#prawo_policja4_kontrola` | j.w. (Co może policja #4) | wysłane (5.11 wieczór) |
| pt. 6.11 | 9:00 | Punkty karne znikają rok po zapłacie | `specs/tydzien_4-8.11_r2-9.json#moto_punkty_rok` | j.w. (Motoryzacja: punkty karne) | do wysłania |
| pt. 6.11 | 13:00 | NOWA – karuzela 9:16 (TikTok) | NOWA | NOWA | do zrobienia |
| pt. 6.11 | 18:00 | Broń palną możesz mieć bez pozwolenia (czarnoprochowa) – decyzja Michała 6.11 | `publikacje/2026-11-06/spec_prawo_bron_czarnoprochowa.json#prawo_bron_czarnoprochowa` | `publikacje/2026-11-06/1800_opis.md` | wysłane (6.11, sesja główna) |
| sob. 7.11 | 9:00 | Ruletka – 2,7% | `specs/tydzien_4-8.11_r2-9.json#mat_ruletka` | j.w. (Matematyka: ruletka) | do wysłania |
| sob. 7.11 | 13:00 | NOWA – karuzela 9:16 (TikTok) | NOWA | NOWA | do zrobienia |
| sob. 7.11 | 18:00 | Saturn pływałby w wodzie (TikTok Shop: ROBOTIME globus 3D) – zamiast policji #6 po zamachu w Krakowie | `specs/tydzien_4-8.11_r2-9.json#kosmos_saturn_woda` | `publikacje/2026-11-07/1800_opis.md` | wysłane (7.11, sesja główna) |
| nd 8.11 | 9:00 | NOWA – temat neutralny (ciało, mózg, rekord), bez broni, policji i przemocy (dzień po zamachu w Krakowie) | NOWA | NOWA | do zrobienia |
| nd 8.11 | 13:00 | NOWA – karuzela 9:16 (TikTok) | NOWA | NOWA | do zrobienia |
| nd 8.11 | 18:00 | Co może policja #7 – milczenie | `specs/tydzien_4-8.11_r2-9.json#prawo_policja7_milczenie` | j.w. (Co może policja #7) | wysłane (8.11, sesja główna) |
| pon. 9.11 | 9:00 | ZUS daruje 315 mln zł. Jest haczyk. (nowy styl: plansza `dokument` z art. 6 druku 3010) | `publikacje/2026-11-09/spec_zus_umorzenie.json#zus_umorzenie` | `publikacje/2026-11-09/0900_opis.md` | wysłane (8.11 wieczorem, sesja główna) |
| pon. 9.11 | 13:00 | Największa pustynia świata jest z lodu (Antarktyda 14,2 mln km² vs Sahara 9,2 mln km²) | `publikacje/2026-11-09/spec_pustynia_antarktyda.json#pustynia_antarktyda` | `publikacje/2026-11-09/1300_opis.md` | wysłane (9.11 12:15, sesja główna – wersja z sesji zadania nie dotarła) |
| pon. 9.11 | 18:00 | Co może policja #5 – „Mandat? Możesz powiedzieć »nie«” (art. 97 § 2–3, art. 99 KPSW) | `publikacje/2026-11-09/spec_policja5_mandat.json#policja5_mandat` | `publikacje/2026-11-09/1800_opis.md` | wysłane (9.11 ok. 18:40, sesja główna – sesja zadania nie pobrała repozytorium) |
| wt. 10.11 | 9:00 | Pieniądze bez ściemy: „500 zł miesięcznie przez 30 lat to nie 180 tys. zł” (F3, przesunięte z 12.11) | `publikacje/2026-11-10/spec_finanse_500zl.json#finanse_500zl` | `publikacje/2026-11-10/0900_opis.md` | wysłane (sesja główna, 10.11 rano) – NIE ROBIĆ |
| wt. 10.11 | 13:00 | NOWA – karuzela 9:16 (TikTok) | NOWA | NOWA | do zrobienia |
| wt. 10.11 | 18:00 | „Pilny komunikat skarbówki” to nie kara – PIT telefonem od 5.11 (temat od Michała, RMF FM) | `publikacje/2026-11-10/spec_pit_telefon.json#pit_telefon` | `publikacje/2026-11-10/1800_opis.md` | wysłane (sesja główna, 10.11 rano) – NIE ROBIĆ |
| śr. 11.11 | 9:00 | Mit tygodnia: „Wielkiego Muru nie widać z Księżyca” (tło: klip AI „tablica” z Higgsfield, etykieta „Ilustracja AI”) | `publikacje/2026-11-11/spec_mur_ksiezyc.json#mur_ksiezyc` | `publikacje/2026-11-11/0900_opis.md` | wysłane (11.11 7:41, sesja główna – zaplanowana wysyłka) |
| śr. 11.11 | 13:00 | NOWA – karuzela 9:16 (TikTok) | NOWA | NOWA | do zrobienia |
| śr. 11.11 | 18:00 | Co może policja #6 – „+51 km/h na krajówce i 3 miesiące pieszo” – zwrot: autostrada (dwie jezdnie) poza przepisem; stary scenariusz „poza miastem prawko zostaje” NIEAKTUALNY od 3.03.2026 (Dz.U. 2025 poz. 1676, art. 4 pkt 25) | `publikacje/2026-11-11/spec_policja6_autostrada.json#policja6_autostrada` | `publikacje/2026-11-11/1800_opis.md` | wysłane (11.11 18:30, spóźnione – restart sesji) |

| czw. 12.11 | 9:00 | Śledztwo: „Pożyczasz 6000 zł. Oddajesz 13 000.” – pożyczka z obowiązkowym kursem (NEWS: „Pożyczka za kurs. Zarzuty dla spółek…”, UOKiK, 10.11.2026; TVN24, 300Gospodarka); tło: klip AI „waga” | `publikacje/2026-11-12/spec_pozyczka_kurs.json#pozyczka_kurs` | `publikacje/2026-11-12/0900_opis.md` | wysłane (12.11 7:08, sesja główna) |
| czw. 12.11 | 13:00 | NOWA – karuzela 9:16 (kosmos/ciało/rekord) | NOWA | NOWA | do zrobienia |
| czw. 12.11 | 18:00 | Śledztwo: „Mandat za letnie opony: 0 zł. Jest haczyk.” – OC płaci zawsze, AC może odmówić (art. 827 § 1 KC; NEWS: Elektromobilni.pl, Forsal.pl, 11.11); tło: klip AI „lupa” | `publikacje/2026-11-12/spec_zimowki_ac.json#zimowki_ac` | `publikacje/2026-11-12/1800_opis.md` | wysłane (automat 16:11 w swojej sesji – Michał nie widział; ponownie z sesji głównej 19:40) |
| pt. 13.11 | 9:00 | Śledztwo: „Opinie w Google sprzedawano pakietami. Jest kara.” – kary UOKiK 222 tys. zł za fałszywe opinie (NEWS: komunikat UOKiK 5.11.2026; Gazeta Prawna, Bankier); okładka żółta, nowy obraz „gwiazdki” | `publikacje/2026-11-13/spec_falszywe_opinie.json#falszywe_opinie` | `publikacje/2026-11-13/0900_opis.md` | wysłane (13.11 6:57, sesja główna) |
| pt. 13.11 | 13:00 | NOWA – karuzela 9:16 | NOWA | NOWA | do zrobienia |
| pt. 13.11 | 18:00 | Szkoła kłamała (rolka filmowa, 4 ujęcia AI Higgsfield – prośba Michała 13.11): „Kameleon zmienia kolor, żeby go widziano.” – PLoS Biology 2008, Nature Communications 2015; format CINEMATIC, napisy u dołu (`"tresc": "dol"`) | `publikacje/2026-11-13/spec_kameleon.json#kameleon` | `publikacje/2026-11-13/1800_opis.md` | wysłane (13.11 17:30, sesja główna; policja POV przeniesiona na sob. 14.11 18:00) |
| sob. 14.11 | 9:00 | Mit tygodnia: „Największa pustynia świata jest z lodu” – rolka IG (tło: klip AI „antarktyda”) | `publikacje/2026-11-14/spec_antarktyda_pustynia.json#antarktyda_pustynia` | `publikacje/2026-11-14/0900_opis.md` | wysłane (14.11 7:44, zaplanowana wysyłka) |
| sob. 14.11 | 13:00 | NOWA – karuzela 9:16 | NOWA | NOWA | do zrobienia |
| sob. 14.11 | 18:00 | Co może policja #8 (POV): „Legitymuje Cię policjant. Najpierw on się przedstawia.” – § 2 ust. 1 i 4 rozp. RM, Dz.U. 2023 poz. 2535; 4 ujęcia Higgsfield (prośba Michała 14.11) + zdjęcie radiowozu CC0 | `publikacje/2026-11-14/spec_policja8_nazwisko.json#policja8_nazwisko` | `publikacje/2026-11-14/1800_opis.md` | wysłane (14.11 9:03, sesja główna) |
| nd 15.11 | 9:00 | NOWA – kosmos/rekord (szablon B) | NOWA | NOWA | do zrobienia |
| nd 15.11 | 13:00 | NOWA – karuzela 9:16 | NOWA | NOWA | do zrobienia |
| nd 15.11 | 18:00 | NEWS – rolka z bieżących informacji (skill `szkola-klamala-sledczy`: `sledczy.py` → wybór → dokument pierwotny + 2. źródło); bez broni, przemocy i tragedii | NEWS | NOWA | do zrobienia |
| pon. 16.11 | 9:00 | Szkoła kłamała (SVR „W szkole / Naprawdę”): „Kolumb nie udowodnił, że Ziemia jest okrągła.” – NASA Stargazers; J.B. Russell 1991; tło AI „ziemia” (magazyn, 0 kr.) | `publikacje/2026-11-16/spec_kolumb.json#kolumb` | `publikacje/2026-11-16/0900_opis.md` | wysłane (16.11 7:05, sesja główna) |
| pon. 16.11 | 13:00 | NOWA – karuzela 9:16 | NOWA | NOWA | do zrobienia |
| pon. 16.11 | 18:00 | Co może policja #9 – „Policjant w cywilu? Możesz przepisać jego legitymację.” (art. 61 ust. 1 u.o.P.; § 2 ust. 2 i 4 Dz.U. 2023 poz. 2535) | `publikacje/2026-11-16/spec_policja9_cywil.json#policja9_cywil` | `publikacje/2026-11-16/1800_opis.md` | wysłane (16.11 16:45, sesja główna) |
| wt. 17.11 | 9:00 | Mit kierowców: „Łańcuchy na kołach? Możesz dostać mandat.” – art. 60 ust. 3 PoRD (100 zł), znak C-18 (200 zł), taryfikator zm. Dz.U. 2021 poz. 2484 | `publikacje/2026-11-17/spec_lancuchy.json#lancuchy` | `publikacje/2026-11-17/0900_opis.md` | wysłane (17.11 7:45, sesja główna) |
| wt. 17.11 | 13:00 | Karuzela TikTok: „Banan to jagoda. Truskawka – nie.” – Live Science; McGill OSS | `publikacje/2026-11-17/spec_banan.json#banan_jagoda` | `publikacje/2026-11-17/1300_opis.md` | wysłane (17.11 13:05, sesja główna – zadanie cykliczne wyłączone przez limit) |
| wt. 17.11 | 18:00 | Śledztwo (NEWS): „Woda dla dzieci? UOKiK: to sok.” – zarzuty dla Grupy Maspex za reklamy Kubuś Waterrr (UOKiK 16.11.2026; Portal Spożywczy, Wiadomości Handlowe, Press.pl 17.11) | `publikacje/2026-11-17/spec_kubus.json#kubus_woda` | `publikacje/2026-11-17/1800_opis.md` | wysłane (17.11 15:05, sesja główna) |
| śr. 18.11 | 9:00 | Szkoła kłamała (FAST, E6 1/2): „Struś nie chowa głowy w piasek.” – BBC Wildlife (70 km/h), Wonderopolis. (Piorun wycofany – temat już był) | `publikacje/2026-11-18/spec_strus.json#strus_fast` | `publikacje/2026-11-18/0900_opis.md` | wysłane (18.11 8:42, sesja główna) |
| śr. 18.11 | 13:00 | Karuzela TikTok: „W garbie wielbłąda nie ma wody.” – Library of Congress; San Diego Zoo; Britannica | `publikacje/2026-11-18/spec_wielblad.json#wielblad_garb` | `publikacje/2026-11-18/1300_opis.md` | wysłane (18.11 10:40, sesja główna) |
| śr. 18.11 | 18:00 | Co może policja #10 – „Zatrzymali Cię bezprawnie? Sąd Cię wypuści.” (art. 246 § 1–3, art. 460 KPK; pouczenie Policji); 3 ujęcia Higgsfield (30 kr.) | `publikacje/2026-11-18/spec_policja10_zazalenie.json#policja10_zazalenie` | `publikacje/2026-11-18/1800_opis.md` | wysłane (18.11 14:52, sesja główna) |
| czw. 19.11 | 9:00 | Black Friday: „Było 999 zł”? To może być fikcja. – art. 4 ust. 2 i art. 6 ustawy o informowaniu o cenach (Dz.U. 2023 poz. 168); UOKiK (kody rabatowe); 2 ujęcia Higgsfield (20 kr.) | `publikacje/2026-11-19/spec_black_friday.json#black_friday` | `publikacje/2026-11-19/0900_opis.md` | wysłane (19.11 7:10, sesja główna) |
| czw. 19.11 | 13:00 | Karuzela TikTok: „Byka nie złości czerwony kolor.” – Live Science; Wonderopolis | `publikacje/2026-11-19/spec_byk.json#byk_czerwony` | `publikacje/2026-11-19/1300_opis.md` | wysłane (19.11 10:38, sesja główna) |
| czw. 19.11 | 18:00 | CINEMATIC (PRL): „1976. Cukier tylko na kartki. Przez 13 lat.” – IPN; dzieje.pl; ZPE; Higgsfield 3 ujęcia (1 odrzucone, 30 kr.) | `publikacje/2026-11-19/spec_kartki.json#kartki_cukier` | `publikacje/2026-11-19/1800_opis.md` | wysłane (19.11 14:55, sesja główna) |
| pt. 20.11 | 9:00 | Śledztwo (NEWS): „10 paczek = 1 drzewo? UOKiK: 55 mln zł kary.” – UOKiK 18.11.2026 (54 728 000 zł, Allegro, greenwashing); PRoto.pl, Cashless.pl, MamBiznes.pl; tło Canva (sadzonka) | `publikacje/2026-11-20/spec_allegro_drzewa.json#allegro_drzewa` | `publikacje/2026-11-20/0900_opis.md` | wysłane (20.11 6:52, sesja główna) |
| pt. 20.11 | 13:00 | Karuzela TikTok: „Ślepy jak nietoperz”? Nietoperze widzą. – USGS; Live Science; Britannica | `publikacje/2026-11-20/spec_nietoperz.json#nietoperz_slepy` | `publikacje/2026-11-20/1300_opis.md` | wysłane (20.11 10:36, sesja główna) |
| pt. 20.11 | 18:00 | Co może policja #11 – „Zatrzymali Cię? Żądaj adwokata.” (art. 245 § 1 i 3, art. 261 KPK; pouczenie Policji); tło Canva (telefon) + magazyn (cela) | `publikacje/2026-11-20/spec_policja11_adwokat.json#policja11_adwokat` | `publikacje/2026-11-20/1800_opis.md` | wysłane (20.11 14:50, sesja główna) |
| sob. 21.11 | 9:00 | Szkoła kłamała (SVR/MYTH): „Twoja krew nie jest niebieska. Nawet w żyłach.” – Live Science; ASU Ask a Biologist; NPR; 2 ujęcia Higgsfield (20 kr.) | `publikacje/2026-11-21/spec_krew.json#krew_niebieska` | `publikacje/2026-11-21/0900_opis.md` | wysłane (21.11 6:54, sesja główna) |
| sob. 21.11 | 13:00 | Karuzela TikTok: „Wikingowie nie nosili hełmów z rogami.” – History.com; Snopes; Discover Magazine | `publikacje/2026-11-21/spec_wikingowie.json#wikingowie_rogi` | `publikacje/2026-11-21/1300_opis.md` | wysłane (21.11 10:40, sesja główna) |
| sob. 21.11 | 18:00 | Twoje prawa (praca): „Pracujesz 10 godzin? Masz 2 płatne przerwy.” – art. 134 i 141 KP (t.j. Dz.U. 2026 poz. 1245); Zielona Linia; infor; 2 ujęcia Higgsfield (20 kr.) | `publikacje/2026-11-21/spec_przerwy.json#przerwy_praca` | `publikacje/2026-11-21/1800_opis.md` | wysłane (21.11 15:08, sesja główna; 36 s) |
| nd. 22.11 | 9:00 | Kosmos: „Księżyc ucieka od Ziemi. 3,8 cm rocznie.” – NASA Goddard; NASA JPL; obliczenie 57 × 3,8 cm; tło: magazyn (ksiezyc_ziemia.jpg) | `publikacje/2026-11-22/spec_ksiezyc.json#ksiezyc_ucieka` | `publikacje/2026-11-22/0900_opis.md` | wysłane (22.11 6:47, sesja główna; 20,9 s) |
| nd. 22.11 | 13:00 | Karuzela TikTok: „Na biegunie północnym nie ma pingwinów.” – PBS Nature; WWF; Guinness; Discover Wildlife | `publikacje/2026-11-22/spec_pingwiny.json#pingwiny_biegun` | `publikacje/2026-11-22/1300_opis.md` | wysłane (22.11 10:36, sesja główna) |
| nd. 22.11 | 18:00 | Twoje prawa (sklep): „Półka 9,99. Kasa 12,99? Płacisz mniej.” – art. 5 ustawy o informowaniu o cenach (Dz.U. 2023 poz. 168), kara do 20 000 zł (art. 6); UOKiK; 1 ujęcie Higgsfield (10 kr.) | `publikacje/2026-11-22/spec_cena_kasa.json#cena_kasa` | `publikacje/2026-11-22/1800_opis.md` | wysłane (22.11 14:53, sesja główna; 26,2 s) |

Wcześniej (4.11, ręcznie): Co może policja #3 – 48 h – wysłane.
| nd. 15.11 | 9:00 | Szkoła kłamała (quiz): „Złota rybka nie zapomina po 3 sekundach.” – BBC Wildlife, przegląd badań (Plymouth 1994) | `publikacje/2026-11-15/spec_rybka_quiz.json#rybka_quiz` | `publikacje/2026-11-15/0900_opis.md` | wysłane (15.11 7:05, sesja główna) |
| nd. 15.11 | 18:00 | Pieniądze bez ściemy (TOP, viral po analizie konkurencji): „Polak pracuje dłużej niż Niemiec. Co tydzień.” – Eurostat 27.05.2026 (dane 2025); 4 ujęcia Higgsfield | `publikacje/2026-11-15/spec_czas_pracy.json#czas_pracy` | `publikacje/2026-11-15/1800_opis.md` | wysłane (15.11 14:55, sesja główna) |

## pon. 23.11
- 9:00 – GOTOWE: pętla 7 s NEWS „Korek za torami? Tracisz prawko.” (KOREK_TORY), tło magazyn szlaban.mp4, wysłane ok. 7:10.
- 13:00 – GOTOWE: karuzela TikTok „Wilki nie wyją do Księżyca” (Smithsonian National Zoo; Discovery; Wonderopolis; ScienceABC), wysłana ok. 10:40.
- 18:00 – GOTOWE: pętla 7 s „Policja Cię nagrywa. Ty ją też możesz.” (Co może policja #12; art. 15 ust. 1 pkt 5a–5b uoP, art. 65a k.w., RPO), wysłane ok. 12:50.

## wt. 24.11
- PILNE (ok. 7:10): pętla 7 s „Zgoda na strzał. Nie strzelili.” – rosyjski dron, DORSZ (rp.pl, Polsat, WP), wysłane.
- 9:00 – GOTOWE: NEWS „Dyplom za łapówkę? Najpierw zgoda Sejmu.” – immunitety, Collegium Humanum (Prokuratura Krajowa za Interią, rp.pl, TVP Info, TVN24; Konstytucja art. 105), wysłane ok. 7:15.
- 13:00 – GOTOWE: karuzela TikTok „Napoleon nie był niski” (History.com; Britannica; przeliczenie w kodzie: 5 st. 2 cale FR ≈ 167,8 cm), wysłana ok. 10:45.
- 18:00 – GOTOWE: NEWS „Szlaban prawie w górze. Prawko zabrane.” (28-latka, pierwsze zatrzymanie wg nowych przepisów; Policja Mazowiecka + Polsat, o2, Interia; art. 102 ust. 1 pkt 10), wysłane ok. 14:50.

## śr. 25.11
- 9:00 – GOTOWE: NEWS „Broń w domu. Badanie raz w życiu.” (ustawa o broni i amunicji art. 10, 15 ust. 4–5; Rz 24.11; druk 1931), wysłane ok. 7:25.
- 13:00 – GOTOWE: karuzela TikTok „Einstein nie oblał matematyki” (TIME; Britannica; Ripley's), wysłana ok. 10:45.
- 18:00 – GOTOWE: Co może policja #13 „Zatrzymał zamachowca. Dostał donos.” (zawiadomienia na 2 policjantów po zamachu w Krakowie; rp.pl, WP, Interia, TVN24, Polsat; k.p.k. 305, 307; k.k. 238), wysłane ok. 14:55.

## czw. 26.11
- 9:00 – GOTOWE: NEWS „Zmowa na gazomierzach. Mogłeś dopłacać.” (UOKiK 25.11, 44,5 mln zł, nieprawomocna; TVN24, Bankier, ISBnews, zero.pl), wysłane ok. 7:15.
- 13:00 – GOTOWE: karuzela „Ponad 3 mln ton soli rocznie – do rzek” (raport NIK 24.11; ekologia.pl, CEO, Dziennik Zachodni, portalsamorzadowy.pl), wysłana ok. 10:50.
- 18:00 – GOTOWE: NEWS „1 km/h za szybko? Mandat.” (taryfikator poz. 367, punkty E 10, RPO; rp.pl, portalsamorzadowy.pl); koszyk TikTok: Laayee (etykieta Reklama), wysłane ok. 15:00.

## pt. 27.11
- 9:00 – GOTOWE: NEWS „Kupiłeś mieszkanie? Dopłać 30%.” (UOKiK – 3 deweloperzy, >10 mln zł, nieprawomocne; TVN24, money.pl, wnp.pl, portalsamorzadowy.pl), wysłane ok. 7:10.
- 13:00 – GOTOWE: karuzela „Polska na 2. stopniu alarmowym. Do lutego.” (zarządzenia PRM 63–66 z 26.11; RCB za Polsat, TVN24, Interia), wysłana ok. 10:45.
- 18:00 – GOTOWE: Co może policja #14 „Nie wykonałeś polecenia? Paralizatora nie wolno.” (ustawa o ŚPB art. 6, 11, 25), wysłane ok. 14:55.

## sob. 28.11
- 9:00 – GOTOWE: NEWS „Były szef policji. Zarzut za Pegasusa.” (Prokuratura Krajowa za Interią, WP, Polsat, rp.pl, TVN24, RMF24; bez nazwiska; domniemanie niewinności), tło Higgsfield telefon_sygnal (10 kr., stan 710), wysłane ok. 7:20.
- 13:00 – GOTOWE: karuzela „12,4 mln cichych kontroli skarbówki” (raport MDDP/Lewiatan za Infor, Filary Biznesu, AMOLA), wysłana ok. 10:45.
- 18:00 – GOTOWE: Twoje prawa „3 niedziele handlowe. Pracujesz najwyżej w 2.” (art. 7 ust. 1b, Dz.U. 2024 poz. 1965; Infor, Forsal), wysłane ok. 15:15. Przypomnienia 29.11–5.12 ustawione (21 szt., ostatnie 5.12 14:30 ustawia 6–12.12).

## nd. 29.11
- 9:00 – GOTOWE: NEWS „Projekty były fikcyjne. 19 mln zł – nie.” (CBŚP + PK Gdańsk, komunikat 23.11; Polsat News, WP, Radio PiK, TVP Info, Dziennik Bałtycki, GazetaPrawna; bez nazwisk; domniemanie niewinności), tło magazyn biurko_pieczatka, wysłane ok. 7:00. Fact-check: osobny agent.
- 13:00 – GOTOWE: karuzela TikTok „50 lat razem. Medalu brak.” (medale za długoletnie pożycie; liczby przypisane premierowi, stanowisko KPRP; RMF24, GazetaPrawna, Wprost, TVN24, naTemat, Głos Wielkopolski), wysłane ok. 11:00.
- 18:00 – GOTOWE: „Masz fotowoltaikę? Abonament +50- 18:00 – GOTOWE: „Panele na dachu. Abonament o 50% wyższy.” (haczyk poprawiony przed publikacją – lekcja: stwierdzenie, nie pytanie) (decyzje URE 17.11; Polsat News, GazetaPrawna, WNP, DD TVN; fact-check: usunięte niepotwierdzone nr biuletynów i stare widełki), tło magazyn licznik_prad, wysłane ok. 15:00.

## pon. 30.11
- 13:00 – GOTOWE: karuzela TikTok „Etat już płacony. Do tego umowa – od siebie.” (CBA nr 5356 – Ogród Botaniczny PAN, art. 296 k.k., ponad 500 tys. zł wg prokuratury; TVN24, Interia, Zero.pl, Przegląd Piaseczyński; bez nazwisk; domniemanie niewinności; fact-check osobnym agentem), wysłana ok. 10:50.
- 9:00 – GOTOWE: Od dziś obowiązuje #1 „Karetka już jedzie. Mogą ją zawrócić.” (rozp. MZ Dz.U. 2026 poz. 1431, zm. Dz.U. 2019 poz. 1703; WP, News4Media, Rynek Zdrowia, TVP; fact-check osobnym agentem: przesłanka „pilniejsze zdarzenie” od 2019 – nowe tylko 2 z 3, rama poprawiona), tło magazyn noc_niebieskie_swiatla, wysłane ok. 7:00.
- 18:00 – GOTOWE: Co może policja #15 „Policjant oskarżony. Zawieszenie z ustawy: 3 miesiące.” (art. 39 uoP; Kłodzko – PO Świdnica 24.08.2026 za TVN24, RMF24/PAP, o2, tvklodzka; bez nazwiska; domniemanie niewinności; „wrócił do służby” tylko w opisie, przypisane KWP/TVN24 – 1 źródło), tło magazyn sala_sadowa, wysłane ok. 15:00.
- NEWS (ok. 22:00): „Wojsko zgubiło granatnik. W październiku.” (komunikaty MON i ŻW 30.11 za rp.pl/RMF FM, WP, Interią, ESKA, SE; wersja agenta „PILNE / Nadal go szuka / do 8 lat” poprawiona w sesji głównej: granatnik nieuzbrojony, zamknięty poligon, zguba z początku października – bez paniki), tło magazyn lupa, wysłane ok. 22:00.

## wt. 1.12
- 9:00 – GOTOWE: mit z lekcji „Kopernik nie był pierwszy. Grek – 1800 lat wcześniej.” (Arystarch z Samos; skreślenie w rękopisie – Britannica, Linda Hall Library, DSB/MacTutor; bez wątku Kościoła), tło magazyn ziemia, wysłane ok. 7:15.
- 1.12 13:00 i 18:00 – NIE DOSTARCZONE (wyczerpany tygodniowy limit sesji od ok. 10:30 1.12 do 12:00 2.12). KOWR – odrzucony (brak dokumentu, mechanizm „ziemia za długi”, nie darowizna).

## śr. 2.12
- 9:00 i 13:00 – NIE DOSTARCZONE (limit sesji).
- 18:00 – GOTOWE: Co może policja #16 „Nie dmuchniesz – pobiorą krew. Bez Twojej zgody.” (PoRD art. 129 ust. 2 pkt 3, 129i ust. 2–3, 129k ust. 3 – tekst t.j. Dz.U. 2024 poz. 1251; KSP, Auto Świat, Otomoto), tło magazyn szyba_deszcz, wysłane ok. 15:00. Rozp. MS 1508 (koszty karne) wstrzymane – 1 źródło, data wejścia niepotwierdzona (ISAP zablokowany).

## czw. 3.12
- 9:00 – GOTOWE: Od dziś obowiązuje #2 „Apteka bez celebryty. Kara: do 1 mln zł.” (Dz.U. 2026 poz. 1518; GazetaPrawna, MedExpress, NIA, prawodlabiznesu), tło magazyn metka_kolysze, wysłane ok. 6:50.
- 13:00 – GOTOWE: karuzela TikTok „Ułaskawienie za 90 tys. zł. Jako zaliczka.” (komunikat PK 30.11 za TVN24, TVP3 Kraków, WP, Interia, LoveKraków; bez nazwisk, bez wątku „znajomy b. prezydenta”, bez wymiaru kary), wysłana ok. 10:40.
- 18:00 – GOTOWE: mit z lekcji „Gwiazda Polarna nie świeci najjaśniej. Jest dopiero ok. 48.” (NASA, EarthSky, Constellation Guide, Space Daily, KVNF), tło magazyn saturn, wysłane ok. 14:45.

## pt. 4.12
- 9:00 – GOTOWE: mit z lekcji „Szkoła: prąd z węgla. Pół roku – już nie.” (Forum Energii za WNP, WysokieNapiecie, Interia, Globenergia, elektro.info; pierwsza rolka wg podręcznika zasięgów – haczyk bez liczby, pętla przez treść), tło magazyn biurowiec_noc, wysłane ok. 7:05.
- 18:00 – GOTOWE (wysłane rano ok. 7:30): POLICJA #17 „Policja może Cię prześwietlić. Bez Twojej zgody.” (Dz.U. 2026 poz. 1517, art. 26l–26n, w mocy od 3.12; Prawo.pl, rp.pl, infosecurity24, cyberdefence24/UODO), pełne reguły podręcznika zasięgów, tło magazyn drzwi_noc.
- 13:00 – GOTOWE: karuzela TikTok „Tarcza miała ratować firmy. Kilkadziesiąt spółek. Ojciec i syn.” (komunikat CBA nr 5358 + Interia, PulsHR, Portal Samorządowy; bez nazwisk, domniemanie niewinności), wysłana ok. 10:45.

## sob. 5.12
- 13:00 – GOTOWE: karuzela TikTok „Prokurator po alkoholu. Zarzut? Najpierw zgoda sądu.” (rzecznik PO Kielce dla PAP; WP, RMF24, Dziennik.pl, TVP3 Kielce, zero.pl; art. 135 Prawa o prokuraturze; bez nazwiska, domniemanie niewinności; adwersaryjnie: PO Kielce nie podaje promili także zwykłym kierowcom – kąt przesunięty na immunitet), wysłana ok. 10:50.
- 18:00 – GOTOWE: Twoje prawa (Poznań) „Twoje miejsce pod domem. Teraz płacisz za nie.” – SPP Ogrody od 1.12 (uchwała RM Poznania, Dz. Urz. Woj. Wlkp. 26.05.2026 poz. 4213; ZDM; Moto Poznań/Codzienny Poznań, zwielkopolski24, Auto Świat, Interia), tło magazyn szyba_deszcz, wysłane ok. 14:40. Nie użyto „40 min bez opłaty” (projekt ZDM i rozstrzygnięcie nadzorcze wojewody 17.06 – do wyjaśnienia). Przypomnienia 6–12.12 ustawione (21 szt.).
- 9:00 – GOTOWE: Twoje prawa „Twój rabat może kłamać. Sprawdź metkę przy kasie.” (art. 4 ust. 2 i art. 6 ust. 1 ustawy o informowaniu o cenach; TSUE C-330/23, komunikat 152/24; decyzje Prezesa UOKiK 2024; Money.pl/DGP, Bezprawnik, Super Biznes), tło magazyn wozek_alejka, wysłane ok. 6:45. Temat z planu 18:00 przesunięty na 9:00 (stawka dla widza w sezonie zakupów).

## nd. 6.12
- 13:00 – GOTOWE: karuzela TikTok „Rozbiórka kina Olimpia. Pracownik nie wrócił do domu.” (rzecznik PO Poznań dla RMF24 2.12; WP, Codzienny Poznań 3.12; art. 210 KP; bez nazwisk i firmy, domniemanie niewinności), wysłana ok. 10:45.
- 18:00 – GOTOWE: POLICJA #18 „Policja: syn zaginiony. Szpital: pacjent NN.” (Warszawa, 27 dni; ESKA 30.11, WP 6.12, SE, o2, Miejski Reporter; ITAKA/PAP – brak przepisu o 24 h; bez nazwisk; wątek odmowy przyjęcia zgłoszenia pominięty – 1 redakcja), tło magazyn zegar_korytarz, wysłane ok. 14:45. Uwaga: uniewinniony policjant z Poznania przechodzi na pn. 7.12 jako POLICJA #19.
- 9:00 – GOTOWE: mit z lekcji (Mikołajki) „Twój renifer z rogami to raczej samica.” (FDA, Smithsonian’s National Zoo, Penn State, Britannica, UAF Reindeer Research Program za Snopes; zastrzeżenie: kastrowane samce), tło magazyn kalendarz_kartki, wysłane ok. 6:45.

## pn. 7.12
- 13:00 – GOTOWE: karuzela TikTok „Stacja Starlink pod Grójcem spłonęła.” (bezpieczeństwo PL; PK za TVN24 – śledztwo: dywersja, obcy wywiad, „uzasadnione podejrzenie” rosyjskich służb; WP, RMF24, Polsat News, Echo Dnia; bez narodowości i nazwisk, domniemanie niewinności, 112), wysłana ok. 10:40. Po komunikacie PK o zarzutach – zaktualizować opis.
- 18:00 – GOTOWE: POLICJA #19 „Sąd: niewinny. Policja: i tak zwolniony.” (art. 41 ust. 2 pkt 5, art. 42 ust. 7 ustawy o Policji – t.j. Dz.U. 2025 poz. 636 z repo; NSZZP 3.08 i 26.11.2026, petycja BKSP-153-X-1352/26; infosecurity24, Interia, Rz; bez imienia; kasacja do SN tylko „wg mediów”), tło sala_sadowa, wysłane ok. 14:45.
- 9:00 – GOTOWE: Twoje pieniądze „Rząd zmienił zasady budowy. Panele? Jeszcze nie musisz.” (WT 2026, Dz.U. 2026 poz. 1579 od 1.12; obowiązek solarny: niemieszkalne > 250 m² od 31.12.2026, mieszkalne od 31.12.2029; stare WT do 20.03.2028; Rzeczpospolita, GLOBEnergia, Gramwzielone, Muratordom, Money.pl), tło magazyn biurko_pieczatka, wysłane ok. 6:50.

## wt. 8.12 – BRAK DOSTAW (sesja stała od 8.12 rano do 9.12 ok. 14:30; przypomnienia doszły hurtem)
- 9:00, 13:00, 18:00 – nie wysłane. Skany PILNE 8.12 – nie wykonane.

## śr. 9.12
- 9:00, 13:00 – nie wysłane (j.w.).
- NEWS (poza slotami, ok. 17:00) – GOTOWE: „Spalili stację Starlink. Grozi dożywocie.” (zarzuty PK 8.12 – dywersja na rzecz wywiadu FR; RMF24, Polsat News, WP, Interia, TVP Info; ABW 16.10; bez nazwisk i narodowości, domniemanie niewinności, 112), tło magazyn ziemia, `publikacje/2026-12-09/pilne_starlink/`.
- 18:00 – GOTOWE: POLICJA #20 „Policjant po cywilnemu musi pokazać legitymację.” (rozp. RM z 8.11.2023, Dz.U. 2023 poz. 2535, § 2 ust. 1, 2, 4 – tekst z repo, „zmiany po t.j.: brak”), tło noc_niebieskie_swiatla, wysłane ok. 14:45.

## czw. 10.12
- 13:00 – GOTOWE: karuzela TikTok „Koncesja na handel bronią. Ale nie na magazyn.” (Laszki, CBŚP za rzeszow-news 8.12; rp.pl, TVN24 Rzeszów, RMF24; bez nazwisk i nazwy spółki, domniemanie niewinności), wysłana ok. 10:40.
- 9:00 – GOTOWE: OD DZIŚ „Ustawa weszła dziś. Asystenta dostaniesz później.” (ustawa o asystencji osobistej, Dz.U. 2026 poz. 1556 od 10.12; wnioski ≥ 90 pkt od 1.12.2027, asystencja od 1.04.2028; 478 dni – kod; Prawnik.cc, TVP Info, GP, gov.pl), tło budzik_swit, wysłane ok. 6:45.
- NEWS (poza slotami, ok. 8:50) – GOTOWE: „Dron z plaży w Krynicy? Polski. Z testów firmy.” (ŻW: skrzydło drona ćwiczebnego prywatnej polskiej firmy zbrojeniowej, bez uzbrojenia; WP, Radio Gdańsk 10.12), `publikacje/2026-12-10/pilne_dron_krynica/`, render `VIRAL_REELS_FACTORY/DOSTAWA/2026-12-10_pilne_0830/`, tło noc_niebieskie_swiatla (magazyn).
- czw. 10.12 18:00 – gotowe: WŁADZA A TY – „Straż Miejska w Kłodzku: komendant z zarzutami.” (PO Świdnica, 20 zarzutów, nagrania z interwencji; sprawa w toku). Źródła: RMF24, Gazeta Wrocławska (19.11). Pliki: publikacje/2026-12-10/klodzko_sm/.
- pt. 11.12 9:00 – gotowe: OD DZIŚ OBOWIĄZUJE #6 – „Twój pies bez czipa? Ustawa weszła. Kara – jeszcze nie.” (KROPiK, Dz.U. 2026 poz. 755; obowiązek od 11.06.2028). Pliki: publikacje/2026-12-11/kropik/.
- pt. 11.12 13:00 – gotowe: karuzela TikTok „Policjant strzela do zamachowca. W kamizelce za swoje pieniądze.” (Kraków + Wielkopolska 8565/5756). Pliki: publikacje/2026-12-11/spec_kamizelki.json, 1300_opis.md.
- pt. 11.12 18:00 – gotowe: POLICJA #21 – „Zatrzymał Cię policjant? Sąd może Cię wypuścić od ręki.” (art. 246 k.p.k., t.j. Dz.U. 2026 poz. 490). Pliki: publikacje/2026-12-11/policja21/.
- pt. 11.12 16:30 – gotowe (NEWS, skan PILNE): „NFZ żąda milionów. Za szkolne zęby dzieci.” – dentysta z Piły, NFZ chce 4,2 mln zł, śledztwo PO Poznań bez zarzutów, zabezpieczenie SO Poznań 9.09. Pliki: publikacje/2026-12-11/pilne_dentysta_pila/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-11_pilne_1630/.
- pt. 11.12 19:00 – gotowe (PILNE, skan PILNE): „Fundusz Sprawiedliwości. Zarzut: łapówka za przetarg.” – PK: 5 osób z zarzutami, 7 umów na obsługę medialną (2020–2022) za blisko 7,5 mln zł, zarzut łapówki ponad 1 mln zł, 35 dzieł sztuki zabezpieczonych, 3 mies. aresztu; sprawa w toku. Pliki: publikacje/2026-12-11/pilne_fundusz_sprawiedliwosci/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-11_pilne_1900/.
- sob. 12.12 9:00 – gotowe: WŁADZA POD LUPĄ (NEWS) – „Choczewo, gmina atomowa. Policja w urzędzie.” – przeszukania UG Choczewo 10.12, śledztwo PO Gdańsk od 19.06.2026 (zamówienia publiczne, przekroczenie uprawnień, pośrednictwo za korzyść), zarzutów brak. Pliki: publikacje/2026-12-12/choczewo/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-12_0900/.
- sob. 12.12 13:00 – gotowe: karuzela TikTok „Odwołany prezes Ławicy wraca. Teraz nadzoruje następcę.” (Radio Poznań, wpoznaniu.pl, KRS). Pliki: publikacje/2026-12-12/spec_lawica.json, 1300_opis.md.
- sob. 12.12 18:00 – gotowe: TWOJE PRAWA – „Sklep całodobowy w nocy. Alkoholu już nie sprzeda.” (nocna prohibicja od 1.06.2027, podpisana 11.12). Pliki: publikacje/2026-12-12/prohibicja/. Przypomnienia 13–19.12 ustawione (21).
- sob. 12.12 16:30 – gotowe: NEWS (poza slotami) – „NFZ płacił za recepty. Bez badania pacjenta.” – PK/CBZC 8.12: 14 zarzutów, recepty na dane pensjonariuszy DPS, zarzuty ponad 27 mln zł, szacunek ponad 500 mln zł. Pliki: publikacje/2026-12-12/news_recepty_dps/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-12_pilne_1630/.
- nd. 13.12 9:00 – gotowe: TWOJE PRAWA (45 LAT TEMU) – „Państwo karało wstecz. Ciebie dziś nie może.” – dekrety o stanie wojennym: data 12.12.1981, wejście w życie 18.12, stosowane od 13.12; TK K 35/08 (16.03.2011) – niezgodne z Konstytucją (sesja Sejmu, art. 15 MPPOiP); dziś art. 42 + 233 ust. 1 Konstytucji. Źródła: TK, Wprost, Gazeta Prawna, BIP RPO. Pliki: publikacje/2026-12-13/stan_wojenny_wstecz/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-13_0900/. Tło magazyn sala_sadowa (AI).
- nd. 13.12 13:00 – gotowe: karuzela TikTok „Emeryci wygrali w Trybunale. ZUS nie przelicza.” – wyrok TK SK 140/20 (4.06.2024) nieopublikowany, uchwała 3 izb SN III CZP 41/26 (18.11.2026), projekt UD204: zwiększenie od 1.05.2027 bez wyrównania; MS kwestionuje skutki uchwały. Źródła: Interia, Infor, GazetaPrawna, Fakt, Business Insider, prawo.pl. Pliki: publikacje/2026-12-13/spec_emerytury_tk.json, 1300_opis.md; VIRAL_REELS_FACTORY/DOSTAWA/2026-12-13_1300/.
- nd. 13.12 18:00 – gotowe: SŁUŻBY POD LUPĄ – „Wojsko zgubiło granatnik. Ty usłyszałeś ostatni.” – komunikaty MON i ŻW 30.11 (pocz. października, zamknięty poligon, ŻW po nieudanych poszukiwaniach, bez ładunku i amunicji, PR Warszawa-Ursynów) za defence24/PAP, WP, TVN24 Warszawa, rp.pl, Fakt; Onet (jednostka, daty 10–12.10) tylko w opisie jako 1 redakcja, bez nazwy jednostki; bez zarzutów – domniemanie niewinności. Pliki: publikacje/2026-12-13/granatnik_zgloszenie/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-13_1800/. Tło magazyn klepsydra (AI).
- pon. 14.12 9:00 – gotowe: MIT Z LEKCJI (HISTORIA) – „Konstytucja majowa „pierwsza”. Szkoła pominęła Korsykę.” – konstytucja Korsyki P. Paolego 1755 (parlament, głos dla dorosłych mężczyzn), 36 lat przed 1791; ZPE (zpe.gov.pl) tytułuje lekcję „Pierwsza w Europie”. Źródła: JSTOR Daily (2018), National Geographic Polska (2022), ZPE, Infor (3.05.2026). Druga strona: spór o definicję (Korsyka nie była uznanym państwem). Temat zastępczy – skan Poznań/służby bez sprawy z komunikatem + 2 redakcjami. Pliki: publikacje/2026-12-14/konstytucja_korsyka/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-14_0900/. Tło magazyn klasa_tablica.jpg (AI; tablica.mp4 odrzucone – dłoń w kadrze).
- pon. 14.12 13:00 – gotowe: karuzela TikTok „Policja w całej Europie sprawdza trzeźwość. Od dziś do niedzieli.” (ROADPOL 14–20.12; art. 87 k.w., 178a k.k.). Pliki: publikacje/2026-12-14/spec_roadpol.json, 1300_opis.md.
- pon. 14.12 ok. 12:30 – gotowe: PILNE (poza slotami) „Żabka i Dino z zarzutami. Za promocje.” – komunikat UOKiK 14.12 (wielosztuki bez najniższej ceny z 30 dni, Dino blisko 3 lata, kara do 10% obrotu; zarzuty, nie decyzja). Źródła: Polsat News, rp.pl, RMF24, TVP Info, zero.pl, ISBnews, Wirtualnemedia, epoznan. Pliki: publikacje/2026-12-14/pilne_zabka_dino/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-14_pilne_1230/. Tło magazyn tasma_kasa.mp4 (AI). Jowita Zielińska – bez 2. niezależnej redakcji, nie na POLICJA #22.
- pon. 14.12 18:00 – śr. 16.12 13:00 – NIEODROBIONE (przestój sesji 14–16.12); zaległych nie odrabiamy (lekcja 9.12).
- śr. 16.12 18:00 – gotowe: CO MOŻE POLICJA #22 – „Policja Cię wytrzeźwi. Rachunek przyjdzie pocztą.” – doprowadzenie nietrzeźwego za „powód do zgorszenia” do izby wytrzeźwień, a gdy jej brak – do jednostki Policji, do 24 h, opłata maks. 469,90 zł (art. 40, 40¹, 42² ustawy o wychowaniu w trzeźwości, t.j. Dz.U. 2023 poz. 2151; obwieszczenie MZ, M.P. 2026 poz. 167; Radio Kraków 22.04.2026, TVP Info 14.05.2026). Temat z ustaw – skan KWP/KMP Poznań 14–16.12 bez świeżej sprawy z komunikatem + 2 redakcjami. Pliki: publikacje/2026-12-16/policja22/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-16_1800/ (7,0 s; 2. render – łamanie „24 / godzin” i „14 / dni”). Tło magazyn cela.mp4 (AI, bez ludzi).
- czw. 17.12 9:00 – gotowe (subagent dostaw, render 7,0 s): NEWS – „Urząd Marszałkowski szkolił. Kontrola: szkolenie było dodatkiem.” – wyniki kontroli w Departamencie Edukacji i Nauki UMWW przedstawione przez marszałka 15.12 (22%/78%, wyjazd > 100 tys. zł, ok. 4 tys. zł/os., nagrody bez upoważnienia, antydatowanie; zawiadomienie do prokuratury zapowiedziane, nie złożone; była dyrektor zaprzecza; bez nazwisk). Źródła: PAP (samorzad.pap.pl), Radio Poznań, Codzienny Poznań, Głos Wlkp. (15–16.12); umww.pl/bip 403 – komunikat nieodczytany. PZ1 (budżet Poznania) odrzucony: rozbicie SM/policja tylko w Głosie Wlkp., bip.poznan.pl 403. Tło: magazyn 2026-11-21/wideo/biuro_noc.mp4 (AI). Pliki: publikacje/2026-12-17/umww_szkolenia/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-17_0900/ (3 rendery: nachodzenie ramki „Co robisz” na stopkę).
- czw. 17.12 13:00 – gotowe (subagent dostaw): karuzela TikTok „Wybierałeś paczkomat, bo „eko”? UOKiK: 62,8 mln zł kar.” – decyzje Prezesa UOKiK z 16.12.2026 (nieprawomocne): InPost 29 347 000 zł, DPD 19 461 000 zł, DHL 14 007 000 zł, razem 62 815 000 zł (policzone w kodzie); InPost i DHL – odwołanie, DPD „nie podziela stanowiska” (tylko energetyka24 – w opisie). uokik.gov.pl 403 – komunikat nieodczytany; źródła: TVN24, RMF24, Business Insider, Interia Zielona, Prawo.pl, energetyka24. Pliki: publikacje/2026-12-17/spec_greenwashing.json, 1300_opis.md; VIRAL_REELS_FACTORY/DOSTAWA/2026-12-17_1300/ (4. render: limit 32 słów na slajdzie 2, twarde spacje).
- czw. 17.12 18:00 – gotowe (subagent dostaw, render 7,0 s): TWOJE PRAWA – „Straż Miejska przeszuka Ci torbę. Legalnie.” – kontrola osobista przez strażnika gminnego przy „uzasadnionym podejrzeniu” (art. 12 ust. 1 pkt 3a, 1c, 1e, 1g, 1k, 1l, 1m ustawy o strażach gminnych, t.j. Dz.U. 2021 poz. 1763): stanowisko, imię i nazwisko, protokół na żądanie, zażalenie do sądu rejonowego w 7 dni. Źródła: tekst z API Sejmu (zrodla/prawo/policja/11), arslege.pl, metryka infor.pl. Wariant 1 (budżet Poznania 2027) odrzucony – brak potwierdzenia uchwalenia 17.12. Tło magazyn 2026-11-14/wideo/noc_niebieskie_swiatla.mp4 (AI, bez ludzi). Pliki: publikacje/2026-12-17/sm_kontrola_osobista/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-17_1800/.
- czw. 17.12 ok. 21:30 – gotowe (subagent sledczy-pilne, render 7,0 s): PILNE – „Z zarzutami korupcyjnymi – może wejść do Sejmu.” – Senat 17.12 powołał I. Leszczynę do RPP (64/28/2); art. 103 Konstytucji – RPP nie do połączenia z mandatem; następny z listy KO (3821 gł.) – b. przewodniczący RM Częstochowy z 5 zarzutami PK Katowice (m.in. korzyści majątkowe), nie przyznaje się, skłania się do przyjęcia mandatu; riposta: art. 105 ust. 3 (zawieszenie procesu na żądanie Sejmu), art. 251 k.wyb. (7 dni). Bez nazwiska podejrzanego. Źródła: Interia, Naszemiasto 18:13, Fakt/Radio ZET 20:30, WP 21:11. Tło magazyn 2026-11-18/wideo/sala_sadowa.mp4 (AI). Pliki: publikacje/2026-12-17/pilne_mandat_zarzuty/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-17_pilne_2130/.
- pt. 18.12 ok. 16:30 – gotowe (subagent sledczy-pilne, render 7,0 s): NEWS – „Odpady niebezpieczne w Rudzie Śląskiej – wiceprezydent w areszcie. / Zarzut: za to, czego nie zrobił.” – CBA zatrzymało 16.12 wiceprezydenta (gospodarka komunalna) i b. prezesa ŚPPT; PR Katowice: niedopełnienie obowiązków (brak działań naprawczych XII 2024–XII 2026), bezpośrednie niebezpieczeństwo dla życia i zdrowia mieszkańców; areszt 3 mies.; bez nazwisk, domniemanie niewinności. Pliki: `VIRAL_REELS_FACTORY/DOSTAWA/2026-12-18_pilne_1630/NEWS_ODPADY_RUDA_*`.
- pt. 18.12 9:00 – gotowe (subagent dostaw, render 7,0 s): NEWS · TWOJE MIASTO – hook 3 kroki: „Mieszkasz w Poznaniu?” (kontekst) / „W budżecie 2027 brakuje miliarda.” (wciągnięcie) / „Ok. 2000 zł na głowę.” (zwrot) – budżet Poznania 2027 uchwalony 17.12: deficyt 1 072 770 096,15 zł (Głos Wlkp., wpoznaniu), wydatki 8,4 mld zł, inwestycje ponad 1,7 mld zł (epoznan, TVP3), dług ok. 2,5 mld zł wg skarbnika przy limicie ok. 3,2 mld zł (epoznan, Portal Samorządowy); na głowę = deficyt ÷ 536 818 (GUS 31.12.2024) = 1998 zł. Bezpieczeństwo 185 mln zł (tylko epoznan) – wykreślone. Tło magazyn 2026-11-10/wideo/monety.mp4 (AI). Pliki: publikacje/2026-12-18/budzet_poznan_deficyt/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-18_0900/.

- pt. 18.12 13:00 – karuzela TikTok „Jesteś radnym i masz firmę? Jedno stoisko może zabrać mandat.” (art. 24f u.s.g., art. 384 k.w.; Dolsk w opisie) – gotowe (wysłane ok. 12:45, po terminie: przestój serwera)
- pt. 18.12 18:00 – gotowe (subagent dostaw, render 7,0 s): CO MOŻE POLICJA #23 – hook 3 kroki: „Zatrzymała Cię policja?” (kontekst) / „Możesz żądać rozmowy z adwokatem.” (wciągnięcie) / „Wyjątkowo policjant może przy niej być.” (zwrot) – art. 245 § 1 k.p.k. (adwokat niezwłocznie na żądanie; obecność zatrzymującego tylko w wyjątkowych wypadkach), art. 245 § 3 + 261 (zawiadomienie bliskich na żądanie), art. 244 § 2–3 (pouczenie, odpis protokołu); t.j. Dz.U. 2026 poz. 490; 2. źródło gov.pl „Prawa i obowiązki zatrzymanego”; tło TK K 37/11 (Rzeczpospolita 12.12.2012). Tło magazyn 2026-11-28/wideo/telefon_sygnal.mp4 (AI). Pliki: publikacje/2026-12-18/policja23/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-18_1800/.

- sob. 19.12 9:00 – NEWS Tauron: możliwy wyciek danych klientów, zastrzeż PESEL (hook 3 kroki) – gotowe (wysłane ok. 8:40, spóźnienie: agent czekał na zgodę)

- sob. 19.12 13:00 – karuzela TikTok „Robisz zakupy w Dino przed świętami? Strajk 20–23.12” (MRPiPS, art. 20 u.r.s.z.) – gotowe

- sob. 19.12 18:00 – gotowe (subagent dostaw, render 7,0 s): TWOJE PRAWA – hook 3 kroki: „Paczka z prezentem nie doszła?” (kontekst) / „Nie dzwoń do kuriera.” (wciągnięcie) / „Odpowiada sklep – aż do odbioru.” (zwrot) – art. 548 § 3 k.c. (ryzyko utraty/uszkodzenia przesyłki przechodzi na konsumenta z chwilą wydania; wyjątek: przewoźnik wybrany przez kupującego). Temat z polecenia (zwrot prezentu, 14 dni online) odrzucony – powtórka z 30.10. Przepis sparafrazowany (sesja bez dostępu do treści stron) – Michał sprawdza brzmienie przed publikacją. Tło magazyn 2026-11-19/wideo/metka_kolysze.mp4 (AI). Pliki: publikacje/2026-12-19/paczka_sklep/, render VIRAL_REELS_FACTORY/DOSTAWA/2026-12-19_1800/.

- 19.12 14:30: przypomnienia dostaw 20–26.12 ustawione (21 szt.; 24–25.12 warunkowo wg decyzji Michała; 26.12 14:30 ustawia tydzień 27.12–2.01)

- nd. 20.12 9:00 – TWOJE PRAWA: odszkodowanie za niesłuszne zatrzymanie, rok od zwolnienia (art. 552 § 4, 554, 555 k.p.k.) – gotowe

- nd. 20.12 13:00 – karuzela TikTok: MZ zapłaciło 36,2 tys. zł za drugie MBA wiceminister, rezygnacja 18.12 – gotowe

- nd. 20.12 18:00 – TWOJE PRAWA: uchylenie przyjętego mandatu, 7 dni, art. 101 k.p.s.w. – gotowe

- pon. 21.12, wt. 22.12, śr. 23.12 9:00 i 13:00 – NIE DOSTARCZONE (tygodniowy limit użycia konta do 23.12 12:00)
- śr. 23.12 18:00 – POLICJA #24: badanie krwi na żądanie po alkomacie (§ 8 rozp. MZ 2018) – gotowe
- śr. 23.12 ok. 16:30 – NEWS (poza slotami): CBA zatrzymało 5 policjantów kryminalnych z Żar, śledztwo PK w Poznaniu, w tle gang złodziei aut – gotowe (publikacje/2026-12-23/news_policjanci_zary/)

- czw. 24.12 9:00 – TWOJE PRAWA: Wigilia dniem wolnym w handlu od 2025, kara 1–100 tys. zł – gotowe (brak decyzji o świętach – zwykła rolka)

- czw. 24.12 13:00 – karuzela pominięta (decyzja Michała 23.12: bez karuzel)
- czw. 24.12 18:00 – TWOJE PRAWA: petardy poza 31.12–1.01, art. 51 k.w. – gotowe

- pt. 25.12 9:00 – PIENIĄDZE BEZ ŚCIEMY: darowizna w gotówce ponad 36 120 zł, SD-Z2, 20% – gotowe

- pt. 25.12 13:00 – karuzela pominięta (decyzja Michała 23.12: bez karuzel)

- pt. 25.12 18:00 – POLICJA #25: nakaz natychmiastowego opuszczenia mieszkania (art. 15aa u.o.P.) – gotowe

- sob. 26.12 9:00 – NEWS · POLICJA: policjant z KPP Kępno aresztowany na 3 mies. (zatrzymane kobiety) – gotowe

- sob. 26.12 13:00 – karuzela pominięta (decyzja Michała 23.12: bez karuzel)

- sob. 26.12 18:00 – TWOJE PRAWA: reklamacja prezentu, 2 lata, 14 dni (art. 7a, 43c u.p.k.) – gotowe
- Przypomnienia 27.12–2.01 ustawione 26.12: 6:30 i 14:30 codziennie, bez karuzel; 2.01 14:30 ustawia tydzień 3–9.01
- nd. 27.12 9:00 – gotowe: NEWS POLICJA · POZNAŃ – „Policjant skazany za łapówkę? Sąd potem go uniewinnił. SN: nie tak szybko.” (kasacja PO Poznań, SN uchylił uniewinnienie, rozprawa SO 20.01.2027; sprostowanie POLICJI #19 w opisie). Pliki: publikacje/2026-12-27/sn_policjant/.
- nd. 27.12 18:00 – gotowe: TWOJE PRAWA · POLICJA – „Policja chce Twój telefon? Oddajesz go „dobrowolnie”. Tracisz bezpiecznik.” (art. 217 § 4, 229, 230, 236, 460 k.p.k.). Pliki: publikacje/2026-12-27/telefon_policja/.
- pon. 28.12 9:00 – gotowe: WŁADZA A TY · WIELKOPOLSKA – „Starosta z Wielkopolski? Drugi etat w gminie obok. Legalnie.” (starosta wrzesiński = sekretarz gminy Miłosław ½ etatu; oświadczenie za 2024 >350 tys. zł; art. 26 ust. 3 u.s.p.). Pliki: publikacje/2026-12-28/starosta_dwa_etaty/.
- pon. 28.12 18:00 – gotowe: POLICJA #26 – „Sylwester na rynku z szampanem? Policjant: 100 zł mandatu. Chyba że gmina pozwoli.” (art. 14 ust. 2a–2b, 43¹ u.w.t.p.a., taryfikator poz. 77). Pliki: publikacje/2026-12-28/policja26_alkohol/.
- wt. 29.12 9:00 – KANDYDAT (skan PILNE 28.12 16:30, do weryfikacji): NEWS · SŁUŻBY / WŁADZA A TY – „CBA zatrzymało wiceministra w 2018. Sąd: niewinny. Kto zapłaci?” (J. Kapica uniewinniony – TVN24 st9408312, PAP/wnp, Bankier, BI, Interia, SE, rp.pl; przed renderem: sąd, data, prawomocność, lata procesu, art. 552 k.p.k. w ISAP).

- wt. 29.12 9:00 – gotowe: NEWS SŁUŻBY – „CBA zatrzymało wiceministra w 2018. Proces: blisko 8 lat. Sąd: niewinny.” (SR Warszawa-Śródmieście 18.12.2026, nieprawomocny; art. 552 § 4, 555 k.p.k.). Pliki: publikacje/2026-12-29/kapica_uniewinniony/.
- wt. 29.12 18:00 – KANDYDAT (skan PILNE 29.12 8:30, do weryfikacji): WŁADZA A TY · WIELKOPOLSKA – „Szpital wojewódzki w Kaliszu? Osiem osób z zarzutami. Wśród nich były dyrektor.” (ikalisz 11070, kalisz24, naszemiasto 29637031, wpoznaniu, faktykaliskie 64324; przed renderem: komunikat prokuratury – jednostka, data, artykuły, kwota; domniemanie niewinności, bez nazwisk).

- wt. 29.12 18:00 – gotowe (wysłane wcześniej, ok. 12:45): NEWS WŁADZA A TY · WIELKOPOLSKA – „Szpital wojewódzki w Kaliszu? 8,7 mln zł dotacji na fotowoltaikę. Prokuratura: protokół nieprawdziwy.” (PO Ostrów Wlkp., 8 osób, art. 297 k.k.). Pliki: publikacje/2026-12-29/kalisz_szpital/.
- śr. 30.12 9:00 – KANDYDAT (skan PILNE 29.12 16:30, do weryfikacji): POLICJA · TWOJE PRAWA – „Policja puka do mieszkania. Nakazu sądu nie ma. Wolno.” (trop Wprost 12320286 – Poznań, wejście bez nakazu; przed renderem: data artykułu, 2. redakcja, art. 219–220, 224, 236 k.p.k. w ISAP; bez nazwisk). Rezerwa: os. Maltańskie – kontrola KMP. **Skan 19:00: kandydat „bez nakazu” koliduje z 22.11 (przeszukanie mieszkania) – tylko z nowym faktem lokalnym; domyślnie os. Maltańskie po odczycie oświadczenia KMP/wyniku kontroli, inaczej temat z kalendarza.**

- śr. 30.12 9:00 – gotowe: OD 1 STYCZNIA – „Najniższa krajowa od stycznia? +144 zł brutto. Na rękę: ok. 98 zł.” (Dz.U. 2026 poz. 1213: 4950 zł, 32,30 zł/h). Pliki: publikacje/2026-12-30/placa_minimalna/.
- śr. 30.12 18:00 – KANDYDAT (skan PILNE 30.12 8:30): POLICJA #27 · SYLWESTER – „Sylwester w centrum. Auto na zakazie. Płacisz – nawet gdy zdążysz.” (art. 130a ust. 1, 2, 2a, 4, 6, 6a p.r.d.; przed renderem: stawki 2027 z obwieszczenia MF i uchwały Poznania, komunikat KMP/ZDM o Sylwestrze).

- śr. 30.12 18:00 – gotowe (wysłane ok. 12:50): POLICJA #27 – „Sylwester w centrum, auto na zakazie? Wracasz, a laweta już stoi. Zdążyłeś? I tak płacisz.” (art. 130a ust. 1, 2a, 4 p.r.d.; M.P. 2026 poz. 727: 770 zł + 67 zł/doba). Pliki: publikacje/2026-12-30/policja27_laweta/.

- czw. 31.12 9:00 – gotowe (wysłane 30.12 ok. 21:45): NEWS SŁUŻBY · POZNAŃ – „Kamienica w centrum Poznania. W piwnicach magazyn baterii. Bez stref pożarowych.” (Kraszewskiego 12, akt oskarżenia PR Poznań-Grunwald 30.12.2026, do 8 lat). Pliki: publikacje/2026-12-31/kraszewskiego/.

- czw. 31.12 18:00 – gotowe (wysłane ok. 9:00): MIT Z LEKCJI · TWOJE PRAWA – „Sylwester, impreza za ścianą. Cisza nocna od 22? Nie ma jej.” (art. 51 § 1, 24 § 1 k.w., art. 144 k.c.). Pliki: publikacje/2026-12-31/cisza_nocna/.

- pt. 1.01.2027 9:00 – gotowe (wysłane 31.12 ok. 13:00): OD 1 STYCZNIA · KIEROWCA – „Auto stoi w garażu? OC już nie opłacasz? Od dziś: 9900 zł.” (kara UFG 2027: 1980/4950/9900 zł). Pliki: publikacje/2027-01-01/kara_oc/.
- pt. 1.01.2027 18:00 – KANDYDAT (skan PILNE 31.12 16:30, do weryfikacji): POLICJA – „Nowy Rok, rano za kierownicą. »Przespałem się«. Auto przepada.” (art. 44b k.k. – przepadek pojazdu; akcja noworoczna policji do 4.01 – Infor 7738029, Auto Świat, motoguru, elektromobilni; przed renderem: art. 44b dosłownie z ISAP, komunikat KGP/KWP, bilans KWP Poznań z 1.01 rano; progi 0,2/0,5‰ i krew/alkomat już były 14.12 i 23.12 – tylko tło).

- pt. 1.01.2027 18:00 – gotowe (wysłane 31.12 ok. 19:30): POLICJA #28 – „Nowy Rok, rano za kierownicą. „Przecież się przespałem.” Auto przepada.” (art. 44b § 1a, 5, 6 k.k.). Pliki: publikacje/2027-01-01/policja28_przepadek/.
- sob. 2.01.2027 9:00 – KANDYDAT (skan PILNE 1.01 12:30; 16:30: brak nowych liczb po 18.12, Onet = przedruk Codziennego Poznania – 2. niezależna redakcja nadal do znalezienia): POZNAŃ · PIENIĄDZE – Cinkciarz, śledztwo PR Poznań (ponad 217 mln zł strat, ponad 5900 pokrzywdzonych – liczby do potwierdzenia w komunikacie PR/PO Poznań + 2. redakcja); bez nazwisk, domniemanie niewinności; rezerwa: Małkinia (NEWS, po komunikacie PO Ostrołęka).
- sob. 2.01.2027 9:00 – gotowe (wysłane 2.01 ok. 7:00): NEWS · POZNAŃ · TWOJE PIENIĄDZE – „Wymieniałeś walutę w aplikacji? 5900 osób straciło ponad 217 mln zł. Prezes? W USA.” (Cinkciarz, PR Poznań za Codziennym Poznaniem 18.12 i poscigi.pl 22.12; art. 49, 54 k.p.k.). Pliki: publikacje/2027-01-02/cinkciarz/.
- sob. 2.01.2027 18:00 – gotowe (wysłane 2.01 ok. 13:00): OD 1 STYCZNIA · PRACA (Twoje prawa) – „Dwie prace, L4 w jednej? Pracowałeś w drugiej? Tracisz cały zasiłek. Od 1 stycznia: nie.” (art. 17 ust. 1d–1e, art. 9 ust. 4 ustawy zasiłkowej; Dz.U. 2026 poz. 854 i 26). Pliki: publikacje/2027-01-02/l4_dwie_prace/.
- Kandydaci 3–16.01.2027 (zm-kampanie-i-akcje, przegląd sob. 2.01 14:30; szczegóły i źródła: docs/zespol/promocja/2027-01-02_okazje.md; bez karuzel; gorący temat z pilne.py/sledczy.py ma pierwszeństwo; wszystko do weryfikacji: akt w ISAP + 2 redakcje):
- pon. 4.01 18:00 – KANDYDAT: POLICJA · WIELKOPOLSKA – bilans noworocznej akcji policji (komunikat KWP/KGP 4–5.01 – BRAK); zastępczo taryfikator (tylko z Dz.U.).
- wt. 5.01 9:00 – KANDYDAT: OD 1 STYCZNIA – abonament RTV 34,50 zł / 10,80 zł, „Abonament miał zniknąć.” (Dz.U. 2026 poz. 664 do ISAP; kara 1035 zł do sprawdzenia).
- wt. 5.01 18:00 albo czw. 7.01 9:00 – KANDYDAT: OD 1 STYCZNIA · ZUS – renta wdowia 25% bez wniosku, „Limit może to uciąć.” (Dz.U. 2024 poz. 1243; limit tylko z artykułem).
- śr. 6.01 9:00 – KANDYDAT: MIT Z LEKCJI · PRACA – święto w sobotę = dzień wolny do odbioru; 2027: 1.05 i 25.12 w sobotę (kod), 26.12 w niedzielę – nic (art. 130 § 2 k.p. do ISAP; bez wątku religijnego).
- śr. 6.01 18:00 – KANDYDAT: POLICJA · TWOJE PRAWA – dowód rejestracyjny nie trzeba wozić (art. 38 p.r.d. do ISAP + 2 redakcje).
- pt. 8.01 18:00 – KANDYDAT: POLICJA · FERIE – kontrola autokaru przed wyjazdem (komunikat KWP/KMP Poznań i termin ferii w Wielkopolsce – BRAK; gdy ferie w lutym – przesunąć).
- sob. 9.01 18:00 – KANDYDAT: TWOJE PRAWA – „przecenionych nie reklamujemy” nie wiąże (art. 43a i n. u.p.k.; wyjątek: wada znana przy zakupie).
- pon. 11.01 9:00 – KANDYDAT (słaby, tylko z aktem): OD DZIŚ · PRACA – BHP w upale od 11.01 (Infor Kadry; numer Dz.U. BRAK).
- pon. 11.01 18:00 albo śr. 13.01 18:00 – KANDYDAT: POLICJA · KIEROWCA – taryfikator 2027 (tylko z numerem Dz.U.; tabletowo = projekt).
- wt. 12.01 9:00 – KANDYDAT: OD 1 STYCZNIA · POZNAŃ – podatek od nieruchomości (M.P. 2026 poz. 741, limit 1,29 zł/m²; uchwała RMP na 2027 – BRAK).
- czw. 14.01 9:00 – KANDYDAT: MIT Z LEKCJI – „Nowy rok zawsze 1 stycznia?” (źródło historyczne – BRAK).
- pt. 15.01 18:00 – KANDYDAT (rezerwa): POLICJA · POZNAŃ – zapowiedź ponownego procesu policjanta w SO 20.01 (tylko z nowym faktem; inaczej dublowanie 27.12).
- sob. 16.01 18:00 – KANDYDAT: TWOJE PRAWA – urząd milczy, ponaglenie 0 zł (art. 35, 37 k.p.a.).
