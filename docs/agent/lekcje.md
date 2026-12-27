# Lekcje – czytać PRZED każdą rolką (decyzja Michała 11.11: „wyciągaj wnioski, ucz się, dąż do perfekcji”)

Po każdej dostawie dopisz 1–3 linijki: co poszło źle/dobrze i jaka reguła z tego wynika. Reguły stosuj od następnej rolki.

## STANDARD KAŻDEJ ROLKI (decyzja Michała 11.11 – „dynamiczna animacja, kolory, kontrowersyjna treść”)
Każda rolka (9:00, 18:00, także karuzele w miarę możliwości) MUSI mieć wszystkie punkty:
1. **Kontrowersja w haczyku** – stwierdzenie, które budzi sprzeciw albo „to niesprawiedliwe” (porównanie niesprawiedliwości, ukryta stawka, nagłówek straszy – treść nie); zawsze prawdziwe, 2 źródła, w granicach zakazów.
2. **Dynamiczna animacja na pełnej mocy** – `"moc": "mocna"` (kadr nigdy nie stoi, puls na bicie), `"ton"` z presetem przejść, `fx`, liczby z `"count": true`, plansza `dokument` z markerem, `myth` TWIST ze stop-klatką na zwrocie, choreografia wejść (co prowadzi, co dołącza na uderzeniu – skill `choreograph`).
3. **Kolory na pełnej palecie marki** – żółty #FFC727 na liczbie/kluczowym słowie, czerwony #E53935 na stawce/karze/TWIST, niebieskie smugi #2F6BFF w ruchu; kontrast tła i tekstu ≥ 4,5:1; nigdy szare, płaskie plansze.
4. **Ruch w 1. sekundzie** – tło wideo (klip AI z etykietą, `tlo3d`) albo obraz-bohater na okładce + pieczątka.
5. **Muzyka i efekty** zsynchronizowane z cięciami (`--muzyka`, −14 LUFS), uderzenie na zwrocie i na logo.
6. **Min. 1 nowość** względem poprzedniej rolki (inny preset, mapa, foto, wycinek, nowy efekt) – zapisz w dzienniku, jaka.
7. **Kontrola przed wysyłką** – `kontrola.py` + obejrzenie arkusza klatek; plansza czytelna (0,3 s/słowo), maks. ok. 12–15 słów.

## FORMAT I RÓŻNORODNOŚĆ (Brand Growth Director, 13.11)
Przed specem: otwórz `BRAND_GROWTH/CONTENT/CONTENT_CALENDAR.md` → format z planu rotacji (nie ten sam co 2 ostatnie) → przepis z `FORMAT_LIBRARY.md` → karta rolki → ocena różnorodności ≥ 7. Po wysyłce dopisz wiersz w „Wpisy bieżące”. Test kontrowersji dotyczy filarów 2–4; filar 1 „szkoła kłamała” przechodzi testem „mitu powszechnego”.

## KONTROWERSJA PRZEDE WSZYSTKIM (decyzja Michała 11.11 wieczorem: „Nastaw się na kontrowersje w treści. To jest najbardziej chwytliwe”)
Temat wybieramy po sile sporu, nie po „ciekawości”. Rolka bez sporu nie wchodzi do slotów 9:00 i 18:00 (może być karuzelą 13:00).
**Test kontrowersji – temat musi spełnić min. 2 z 4:**
1. *Niesprawiedliwość:* dwie podobne sytuacje, różne traktowanie (krajówka vs autostrada, wiatrówka vs broń czarnoprochowa).
2. *Pieniądze widza:* państwo/urząd/firma zabiera, dolicza albo „daruje” z haczykiem – konkretna kwota.
3. *Władza nad zwykłym człowiekiem:* co wolno policji, urzędowi, ochronie, pracodawcy – i gdzie jest granica.
4. *Dwie strony:* połowa widzów powie „słusznie”, połowa „skandal” – pytanie końcowe dzieli salę („Słusznie czy za surowo?”).
**Jak pisać:** haczyk nazywa spór wprost („Za to samo: tu kara, tam nic.”); zwrot akcji pokazuje lukę albo podwójny standard; ostatnia plansza pyta o OCENĘ zasady (nie o fakt) – widz ma mieć zdanie od razu.
**Granice bez zmian (CLAUDE.md):** tylko prawda z dokumentu + 2 źródła; fakt zamiast oceny („przepis mówi…”, nie „to skandal”); bez ataku na osoby, bez partii, bez wojen, religii, szczepionek, płci, migracji, spisków, tragedii i drastycznych opisów; stanowisko drugiej strony w opisie. Kontrowersja = prawdziwy podwójny standard, nie przesada w nagłówku.
**Źródła tematów:** raporty NIK i RPO, wyroki, taryfikatory i ich luki, nowe ustawy (ukryta stawka), różnice „dla jednych tak, dla drugich nie” (ulgi, przywileje grup zawodowych, kary).

## GORĄCE TEMATY + ŚLEDZTWO (decyzja Michała 11.11)
Każda rolka 9:00 i 18:00: najpierw `python3 VIRAL_REELS_FACTORY/narzedzia/sledczy.py --godziny 48 --top 15` → 3 kandydaci z pierwszych stron → test kontrowersji → dokument pierwotny + 2. źródło (maks. 20 min na kandydata) → rolka dodaje to, czego nie ma w nagłówku. Brak kandydata = temat z kalendarza. Procedura: skill `szkola-klamala-sledczy`, sekcja 1.
Uwaga na nagłówki-straszaki („najniebezpieczniejsza w UE”, „bezwzględna zasada”) – sprawdź w dokumencie, często teza jest słabsza; wtedy rolka „nagłówek straszy, dokument mówi…”.

## HACZYK – wzór z danych (analiza 11.11, `docs/analiza-wynikow-2026-11-11.md`)
- ≤ 7 słów; zaczyna się od podmiotu znanego każdemu (ZUS, policja, mandat, szkoła, bank); jedna liczba albo jedno zaprzeczenie; kończy się otwartą pętlą („Jest haczyk.”, „Połowa – bezprawnie.”, „Szkoła kłamała.”).
- NIE: znak „+”, skróty, żargon („krajówka”), pytanie w 1. linii, zdanie do policzenia. Przykład zły: „+51 km/h na krajówce i 3 miesiące pieszo” (97% pominięć). Lepiej: „Policja zabierze prawo jazdy za miastem. Jest wyjątek.”
- Cytat w `dokument` ≤ 18 słów, plansza ≤ 12 słów, rolka 20–26 s, zwrot (`myth`) najpóźniej na 3. planszy.
- Silnik od 11.11 sam: okładka żółta/ciemna na zmianę (gdy brak `tlo3d` i `uklad`), tekst rośnie do wypełnienia kadru, TWIST czerwony, outro z żółtym przyciskiem „Wyślij komuś” (pole `sub` zaczynaj od „Wyślij komuś, kto…”).

## Zasada dostawy (11.11)
- **Rolka u Michała ok. 1 h przed publikacją:** 9:00 → wysłane ok. 8:00, 18:00 → ok. 17:00, 13:00 → ok. 12:00. Start pracy min. 1,5 h przed wysyłką (render 4K 15–25 min, poprawki).
- **Wszystkie narzędzia, które realnie podnoszą jakość:** pełny Dynamic Visual Engine (ton, moc mocna, `dokument`, `myth` TWIST, liczby `count`), tło wideo z niewykorzystanego zasobu AI (`zrodla/ai_higgsfield/*/INFO.md`) z etykietą, okładka z obrazem i pieczątką, zasady ruchu (choreograph – Emil Kowalski), kontrola `kontrola.py` + obejrzenie arkusza klatek. Płatne kredyty (Higgsfield, Adobe Firefly) tylko za zgodą Michała.
- **Pliki wysyłać pojedynczo** (5 osobnych wysyłek) – paczka 5 plików naraz nie dała się zapisać (11.11).
- Gdy o T–20 min render nie jest gotowy: wyślij, co jest, i powiedz uczciwie.

## Lekcje
- 11.11 – stary spec z kalendarza (Policja #6, 7.11) miał nieaktualny zwrot: nowela Dz.U. 2025 poz. 1676 od 3.03.2026 objęła drogi jednojezdniowe poza miastem. **Reguła:** przed użyciem specu starszego niż 2 dni sprawdź `zrodla/prawo/policja/zmiany/` i wyszukaj „<temat> 2026 nowe przepisy”.
- 11.11 – w planszy `myth` pola to `myth`/`fact` (nie `title`/`accent`) – render padł z `KeyError: 'myth'`. **Reguła:** wzoruj się na działającym specu z ostatnich dni.
- 11.11 – restart procesu zjadł ~1 h i rolka przyszła 18:30. **Reguła:** zaczynaj wcześniej (zasada dostawy wyżej); render uruchamiaj `setsid` w tle i loguj do pliku.
- 11.11 – rolka 39 s, bo silnik wydłużył planszę z długim przepisem. **Reguła:** cytat w `dokument` ≤ 18 słów; reszta przepisu w opisie.
- 11.11 – Michał pytał, czy wygląd go zaskoczy; uczciwa odpowiedź: standard. **Reguła:** każda rolka ma min. 1 element nowy względem poprzedniej (tło wideo, mapa, foto, wycinek, nowy preset przejść) – zapisz w dzienniku, który.
- 11.11 – start zadania cyklicznego 16:23 padł: USAGE_LIMIT_REACHED (limit użycia konta), stąd brak rolki 18:00. Starty przesunięte na 6:23/10:23/15:23. **Reguła:** sesja główna pilnuje slotów, gdy limit jest blisko.
- 12.11 – na planszy `myth` w wideo podświetlone słowa były żółte na żółtym (animacja `kHi` kończy na żółtym kolorze tekstu; w podglądzie statycznym tego nie widać). Poprawione w silniku (`!important`). **Reguła:** arkusz klatek z gotowego WIDEO oglądać zawsze – sam podgląd plansz nie wystarcza; każdą zmianę CSS sprawdzać w obu wariantach animacji.
- 12.11 – render 4K z tłem wideo: ok. 13 min obraz + 3 min muzyka i paczka; drugi render po poprawce zmieścił się, bo start był 6:30. Start 1,5 h przed wysyłką zostaje.
- 12.11 – skaner: cennik skupu (prosięta, drób) dostaje wysokie punkty za słowo „ceny” – do odfiltrowania (rolnicze portale branżowe).
- 12.11 (18:00) – automat zrobił i wysłał rolkę o 16:11, ale w SWOJEJ sesji (osobna rozmowa + powiadomienie push); Michał czeka na pliki w rozmowie głównej i ich nie widział. Do tego push z automatu = 403, więc spec i opis nie trafiły do repo (odtworzone z zapisu sesji). **Reguła:** rolki 9:00 i 18:00 robi i wysyła sesja główna (przypomnienia jednorazowe 6:30 i 15:30); w kalendarzu „ROBI SESJA GŁÓWNA”, automat wtedy pomija rolkę i robi tylko karuzelę 13:00.
- 13.11 – brak pasującego obrazu okładki → dorobiony `gwiazdki` w `obrazy.py` (15 min). W podglądzie statycznym elementy z `ob-drop` i dużym opóźnieniem wyglądają na rozrzucone – opóźnienia ≤ 0,05 s na element. **Reguła:** gdy temat nie ma obrazu, dorób prosty SVG zamiast brać niepasujący.
- 13.11 – render 4K bez tła wideo trwał ok. 20 min + 3 min paczka (wolniejsza maszyna niż 12.11); start 6:30 dał wysyłkę 6:57. Zapas zostaje.
- 13.11 – Graphify: przed zmianą silnika uruchom `bash scripts/graphify.sh affected "<funkcja>"`, a przy szukaniu „gdzie to jest” najpierw `query`; po zmianach `update .` i commit `graphify-out/`.
- 13.11 (18:00) – sesja stała 3 h 20 min przez limit użycia konta (13:33–16:53); rolka filmowa powstała w 37 min dzięki gotowej procedurze. **Reguła:** rolkę na 18:00 zaczynać przed południem, gdy jest zlecona rano – nie zostawiać na ostatnie okno limitu.
- 13.11 – rolka filmowa: napisy na środku zasłaniały ujęcie → nowa opcja posta `"tresc": "dol"` (napisy u dołu, gradient, bez powiększania tekstu). Długie słowo w nagłówku („nanokryształy”) łamie się w połowie – w nagłówkach słowa ≤ 10 liter. Tło z kilku klipów: `ffmpeg concat` segmentów o długości plansz (z próbnego renderu `--draft`).
- 13.11 – Kling 3.0 tekst→wideo daje dobre ujęcia zwierząt na ciemnym tle w ok. 2 min; koszt 10 kr. za klip (z dźwiękiem) – wyłączyć dźwięk przy kolejnym zleceniu. Haczyk naukowy formułować zgodnie ze źródłem („głównie po to, żeby…”), nie absolutnie.
- 14.11 – render 4K padł („Target crashed”), bo dysk był pełny (16 GB starych podglądów w scratchpadzie). **Reguła:** przed renderem `df -h /` – poniżej 5 GB wolnego usuń stare foldery `VIRAL_REELS_FACTORY/VIDEOS/dostawa_*` (pliki dostaw zostają w DOSTAWA) i scratchpad.
- 14.11 – rolka POV wyszła 41 s, po wycięciu planszy 34 s – nadal za długo. Plansza `dokument` z cytatem 15 słów trwa ok. 9 s. **Reguła:** w rolce z tłem wideo maks. 4 plansze treści + outro; cytat ≤ 12 słów; sprawdzaj sumę długości z renderu `--draft` PRZED zamówieniem tła.
- 14.11 – Michał prosił o logo Policji: odmowa (znak instytucji – wygląda na materiał policji/jej poparcie). Zamiast tego prawdziwe zdjęcie radiowozu CC0 (Wikimedia Commons) z rozmytymi tablicami i autami w tle.
- 15.11 – plansza `quiz` z `countdown` w rolce stoi na jednej cyfrze (odliczanie wymaga kilku plansz quiz z kolejnymi cyframi) – bez tego pola. Pieczątka z długim tekstem zasłania obraz – na okładce krótkie słowo (MIT, KARA).
- 15.11 – przy danych statystycznych zawsze szukaj najnowszego komunikatu (najpierw znalazły się dane za 2024, a był już komunikat za 2025). Schemat 4 plansz z tłem wideo (cover → bars/dokument → twist → outro) dał 26 s – trzymać.

## 15.11 – decyzja Michała: policja znów 3× w tygodniu
- Seria „Co może policja” wraca na **pon., śr., pt. 18:00**; „Twoje prawa” poza policją (sklep, urząd, praca) – **sob. 18:00**.
- Powód (raport `BRAND_GROWTH/REPORTS/RAPORT_2026-11-15.md`): na TikToku policja daje najwięcej (Policja #1 – 7775), na IG Policja #8 (71) i #6 (56) w czwórce tygodnia.
- Każda rolka policyjna: teza ≤ 7 słów od klatki 0 (najlepiej ze zdjęciem radiowozu CC0), zakończenie „jak się bronić”, pytanie o zasadę.
- 16.11 – rolka SVR z tłem AI „ziemia” z magazynu (0 kredytów): start 6:31, wysyłka 7:05. Silnik wydłużył outro z 4,6 do 6,4 s (18 słów z źródłem) → rolka 30 s. **Reguła:** w outro źródło krótkie (≤ 5 słów), pełne w opisie.
- 16.11 (18:00) – na planszy `text` silnik powiększa nagłówek do wypełnienia kadru i łamie długie słowa w połowie („PROKUR-ATORA”, potem „ZAŻA-LENIE”). Dwa zbędne rendery (ok. 40 min). **Reguła:** w `title`/`accent` planszy `text` słowa ≤ 8 liter; długie słowo daj do `body`. Sprawdzaj arkusz z `--draft` także pod kątem łamania słów, zanim puścisz render 4K.
- 16.11 – `durations` w specu to minimum: silnik i tak wydłuża plansze do czasu czytania (0,3 s/słowo). Długość rolki skracasz tylko mniejszą liczbą słów lub plansz.
- 16.11 (18:00) – przyczyna łamania słów w WIDEO: animacja dzieli słowa na litery (`.ch` w `.w` inline-block) i litery mogły zawijać się wewnątrz słowa; podgląd `--draft` tego nie pokazuje. Naprawione: `.w{white-space:nowrap}` w `ruch.py` + kontrola słów w `FIT_AND_QA` (render.py). Rolka wysłana 16:45 zamiast ok. 16:00 – 4 rendery. **Reguła:** przy nowej poprawce silnika sprawdź arkusz z WIDEO, nie z podglądu.
- 17.11 – rolka 9:00 zaczęta dopiero 7:19, bo 15.11 ustawiłem przypomnienia tylko na poniedziałek (Michał: „to codzienna rutyna!”). **Reguła:** przypomnienia `send_later` (6:30 i 14:30) zawsze na cały tydzień naprzód; ostatnie przypomnienie tygodnia (sob. 14:30) ustawia kolejny tydzień; każde poranne sprawdza, czy są przypomnienia na następne dni.
- 17.11 – długa etykieta serii na okładce („PRAWO, KTÓREGO NIE ZNASZ · MOTORYZACJA”) rozpchała kadr i silnik zmniejszył tytuł do ułamka. **Reguła:** `series` ≤ 14 znaków.
- 17.11 – zadanie cykliczne (trig_01SeXEiKGkqsPEVp6gZ8TnTi) o 6:23 padło na limicie użycia konta i serwer je WYŁĄCZYŁ – karuzela 13:00 nie powstała, Michał zapytał o 13:03. Zrobiona od ręki w 15 min. **Reguła:** wszystkie 3 sloty (9:00, 13:00, 18:00) robi sesja główna z przypomnień `send_later` (6:30, 10:30, 14:30); stan zadania cyklicznego sprawdzaj `get_trigger` w porannym przypomnieniu.
- 18.11 – nieruchomy obraz AI z magazynu → ruchome tło: `ffmpeg -loop 1 … zoompan` do mp4, potem `wideo_tlo.py`. 0 kredytów, ruch w 1. sekundzie, efekt filmowy. Start 6:31, wysyłka 6:45 – rolka FAST (2 liczby) renderuje się w ok. 8 min.
- 18.11 – rolka o piorunie już była (Michał: „Nie kontrolujesz niczego”). Repo i IG jej nie miały – sprawdzałem tylko `docs/opublikowane.md`. **Reguła:** przed każdym tematem: (1) `INSTAGRAM_GET_IG_USER_MEDIA` (limit 100) i grep pierwszych linii opisów, (2) `docs/opublikowane.md`, (3) kalendarz i `publikacje/`. Gdy temat to klasyczny mit (pioruny, strusie, złote rybki itp.), w wiadomości z plikami dopisz jedno zdanie „temat sprawdzony w IG i repo – jeśli był na TikToku, daj znać”.
- 18.11 (18:00) – pierwsza rolka na stałej zgodzie Higgsfield: 3 klipy (cela, sala sądowa, zegar) wygenerowane w ok. 3 min, sklejone segmentami pod plansze → tło zmienia się razem z treścią (więzienie → sąd → czas). Start 14:31, wysyłka 14:52. Wzór: 1 ujęcie na „akt” rolki.
- 19.11 – w treści planszy kwota „40 000 zł” rozbiła się na dwie linie („40 / 000 zł”). Silnik miał twardą spację tylko przed jednostką. Naprawione w `nbsp()` (render.py): cyfra + spacja + 3 cyfry = twarda spacja. Wymagało drugiego renderu (+10 min).
- 19.11 – Higgsfield: prompt „no readable text, no numbers” nie wystarczył przy kalendarzu – model narysował cyfry i postać. **Reguła:** nie zamawiać ujęć przedmiotów, które z natury mają napisy (kalendarz, gazeta, szyld, dokument); każdy klip obejrzeć na klatce przed użyciem.
- 19.11 – gorący temat (UOKiK: 55 mln zł kary dla Allegro za greenwashing) odłożony na pt. 9:00, bo trzecia z rzędu rolka o urzędach i przepisach łamie zasadę różnorodności.

## OBOWIĄZEK 19.11 – wszystkie narzędzia przy każdej rolce (Michał: „obrazy, grafiki, animacje mają być perfekcyjne”)
Lista kontrolna przed renderem 4K: [ ] Higgsfield – nowe ujęcia (1 na akt) – GŁÓWNIE W WEEKENDY (decyzja 19.11), w tygodniu Canva + magazyn · [ ] Canva generate-image – tło/okładka 9:16 · [ ] magazyn/CC, gdy pasuje · [ ] silnik: moc mocna, dokument z markerem, TWIST, licznik liczby · [ ] okładka z obrazem-bohaterem · [ ] arkusz z WIDEO bez błędów (łamanie słów, liczby, zasłonięcia) · [ ] w wiadomości: co użyte, kredyty Higgsfield.
- 19.11 – test Canva `generate-image` (sadzonka w kartonie, 9:16): działa, wynik ładny, ale narzędzie zwraca tylko miniaturę 112×198 + media id (MAHbZfOYPYg). **Do pełnej rozdzielczości:** wstawić media do projektu 9:16 (`create-design` / `edit-design`) i `export-design` do PNG, potem pobrać – sprawdzić przy rolce 20.11 9:00.
- 20.11 – Canva w pełnej rozdzielczości: `create-design` (format „Instagram Story”, obraz z generate-image jako referencja) → `export-design` PNG 1080×1920 → działa w ok. 1 min. Obraz-bohater + zoompan dał tło równie dobre jak klip Higgsfield, za 0 kredytów.
- 20.11 – Canva: `create-design` (potrzebny do eksportu pełnej rozdzielczości) ma dzienny limit kredytów AI – trzeci projekt dnia: `quota_exceeded`. `generate-image` dalej działał. **Reguła:** max 2 obrazy z Canvy dziennie w pełnej rozdzielczości (1 na rolkę); drugie tło – magazyn Higgsfield/CC.
- 21.11 – rolka z 5 planszami (cover + dokument + myth + text + outro) i tłem wideo wyszła 39 s, po skróceniu tekstów 36 s. Silnik wydłuża plansze z tłem wideo i animacją wejścia bardziej, niż wynika z draftu (draft 19–25 s → wideo ok. 30–39 s). **Reguła:** przy tle wideo maks. 4 plansze treści łącznie z outro albo łącznie ≤ 40 słów na całą rolkę; draft z tłem wideo nie może przekraczać 20 s.
- 22.11 – 4 plansze (cover + number + myth + outro), ≤ 30 słów łącznie, tło z obrazu (zoompan) → 20,9 s z logo, idealnie w normie. Wzór długości do powtarzania.

## 22.11 – format „pętla 7 s” (prośba Michała)
- 7 s, bez dźwięku (dźwięk dodaje Michał), cały tekst od klatki 0, ok. 110 słów – celowo za dużo na jedno obejrzenie, żeby widz obejrzał drugi raz (powtórki = sygnał dla algorytmu).
- Tło: klip 3,5 s + odwrócony 3,5 s = pętla bez szwu; rozmycie gblur ~10 (czytelność + ukrywa cyfry z AI); warstwa cienia 25–70%, cień liter – przy 80%+ tło znika i nie ma ruchu.
- Canva: limit kredytów blokuje create-design → bez pełnej rozdzielczości obrazu; przy formacie pętli sprawdzić limit przed generowaniem.
- Do porównania po 7 dniach: pominięcia i średni czas (> 7 s = powtórki) vs zwykłe rolki policyjne.

## 22.11 wieczór – PĘTLA 7 S = NOWA RUTYNA (decyzja Michała, zapis w CLAUDE.md)
- **Wynik:** pętla „Policja przeszuka Ci mieszkanie bez sądu. Legalnie.” (statyczna plansza na tle Higgsfield, 7 s, bez dźwięku, ~110 słów) – **ponad 5 tys. wyświetleń w 2 h na TikToku**, 11 komentarzy w 1. godzinie, dyskusja pod spodem. Rekord konta.
- **Wniosek:** gęsty tekst + kontrowersyjny haczyk + krótka pętla = powtórki i komentarze. Od 23.11 każda rolka 9:00 i 18:00 w tym formacie, z animacją (Michał: „animacja, grafika, video muszą przyciągać widza”).
- **Narzędzie:** `VIRAL_REELS_FACTORY/narzedzia/petla7.py spec.json --data … --pora … --opis … --relacja "…|…"` – kinetyczne napisy (światła koguta czerwony/niebieski, licznik „zdążysz?” 7,0→0,0 s, żółte podświetlenie szybsze niż czytanie, pulsująca riposta z markerem, pasek PILNE, drganie haczyka, błysk tylko na końcu pętli – klatka 0 czysta), tło wideo tam i z powrotem lub obraz z zoomem. Render ok. 4 min.
- **Kontrola:** arkusz `<ID>_klatki.jpg` – haczyk czytelny na klatce 0, żadnego tekstu pod tłem markera, cyfry/napisy z ujęć AI rozmyte lub zasłonięte (numer drzwi „125” przebijał na telefonie przy sigma 10 – dać ≥ 14 albo kadr bez napisów).
- **Komentarze:** odpowiadać ripostą + faktem z przepisu + pytaniem do wszystkich; polityka partyjna w komentarzach – nie podsycać (bez stawania po stronie partii).

## 23.11 – pętla 7 s: mniej tekstu w rolce, więcej w opisie (decyzja Michała)
- „Nie za dużo tekstu. Więcej tekstu w opisie, a w rolce sprytne zaznaczenie tematu – zahaczenie w sposób redaktorski, nagłówek budzący kontrowersję.”
- Wzór: „Odpolitycznili spółki. *Swoimi.* 219 nazwisk.” + 1 akapit z liczbami + „Sprawdź sam: … Szczegóły w opisie.” (ok. 30 słów). Opis IG = pełny reportaż: obietnica (cytat), dane, rozbicie, uczciwe zastrzeżenie, co może obywatel, pytanie, źródła.
- Nagłówek: gra słów / ironia redakcyjna, ale fakt z 2 źródeł; riposta do decyzji i liczb, nie do osób.

## 25.11 – karuzele 13:00 z kontrowersji (decyzja Michała)
- „Karuzele twórz z kontrowersji, jakie zdobędziesz skanując stacje TV i radiowe.” Od 26.11 temat karuzeli = najmocniejszy kandydat z `pilne.py`/`sledczy.py`, którego nie wzięła rolka 9:00/18:00.

## 25.11 – pasek w pętli 7 s był nieczytelny (Michał)
- Pasek przesuwał się ok. 700 px/s (2 długie powtórzenia na 7 s). Teraz: maks. 40 znaków, 1 przejście na 7 s (ok. 130 px/s), pętla nadal bez szwu; `petla7.py` przerywa render przy dłuższym pasku.

## 26.11 – koszyk TikTok w pętli 7 s
- `petla7.py` nie ma opcji `--reklama`; etykietę „Reklama – <marka>” nakładamy na plik TikTok ffmpeg drawtext (InterDisplay-Bold, 30 px, prawy górny róg, y=150). Do zrobienia: opcja `--reklama` w silniku.

## 27.11 – tlo_start skraca pętlę
- `"tlo_start": 2` przy 5-sekundowym klipie dał plik 6,07 s zamiast 7 s (ostatnie klatki czarne). Przy klipach 5 s nie ustawiać `tlo_start`; po renderze sprawdzić `ffprobe` – czas musi wynosić 7,0 s.

## 28.11 – haczyk-stwierdzenie > haczyk-pytanie (dane zespołu 26–28.11)
- „Zmowa na gazomierzach.” 67% pominięć vs „Kupiłeś mieszkanie?” 78% i „Nie wykonałeś polecenia?” 73%. Od następnej rolki: haczyk = stwierdzenie ze znanym podmiotem (pytanie tylko w ripoście/opisie).

## 29.11 – nowa sesja główna: ograniczenia sieci
- Plików z Higgsfield (cloudfront) nie da się pobrać w tej sesji (403) – **nie generować, dopóki nie ma drogi pobrania** (zmarnowane 10 kr.). Tło: magazyn w repo, Canva (sprawdzić eksport) albo prośba do Michała o włączenie domeny w ustawieniach sieci.
- RSS z powłoki zablokowany (URLError) – zwiad przez WebSearch; WebFetch wymaga zgody Michała, więc dokument pierwotny bywa nieosiągalny – wtedy min. 4 redakcje powołujące się na komunikat i uczciwa adnotacja.
- Fact-check osobnym agentem złapał 2 nieścisłości w opisie (podział „badawczy/gospodarczy”, „ok.” zamiast „ponad” 920 tys.) i datę zatrzymań – zostaje w każdej dostawie.

## 30.11 – „Od dziś obowiązuje” = sprawdź, co naprawdę nowe
- Fact-check rozp. 1431: z 3 przesłanek odwołania karetki 1 (pilniejsze zdarzenie) obowiązuje od 2019. Haczyk „od dziś mogą odwołać” byłby mylący. Przy serii „Od dziś” zawsze porównać z poprzednim brzmieniem (było → jest) i w rolce nazwać nowość wprost („od dziś – gdy inna jest bliżej”).
- dziennikustaw.gov.pl i api.sejm.gov.pl zablokowane (403) – tekst z projektu MZ + media zgodne co do słowa; zaznaczyć w opisie.

## 30.11 – PILNE z samych tytułów = ryzyko paniki
- Agent PILNE zbudował rolkę „Nadal go szuka … dzwoń 112 … do 8 lat” z tytułów; treść komunikatów (widoczna w wynikach WebSearch) mówiła: granatnik nieuzbrojony, zamknięty poligon, zguba z października, MON – brak zagrożenia. Przed wysyłką PILNE sesja główna zawsze robi własny WebSearch z treścią komunikatu; temat bezpieczeństwa – ton bez paniki, „PILNE” tylko dla zdarzeń z ostatnich godzin (tu: NEWS).

## 1–2.12 – limit tygodniowy sesji
- Sesja stanęła ok. 10:30 1.12 (limit tygodniowy, reset 2.12 12:00) – przepadły 4 dostawy i skany. Oszczędzać: fact-check i zwiad krótsze, mniej równoległych agentów; zespół (promocja, konkurencja) tylko gdy dostawy dnia są już wysłane.

## 3.12 – AUDYT VIRALOWY (26 rolek IG 16.11–3.12, `docs/zespol/petla/2026-12-03_audyt_viral.md`) – REGUŁY OBOWIĄZUJĄ OD 4.12
Pętla 7 s działa lepiej niż 20+ s (pominięcia 71,8% vs 85,7%, śr. czas 4,3 s vs 2,9 s), ale mediana widza nie kończy 1 obrotu (0,62 pętli). TOP: Broń w domu / Policja przeszuka mieszkanie bez sądu / Policja Cię nagrywa. BOTTOM: abonament prosumentów (93% pominięć), odpolitycznione spółki, niedziele handlowe.
1. Haczyk: 2 linie, ≤ 7 słów, 1. linia ≤ 4 słowa; stwierdzenie; pierwsze słowo = znany podmiot (Policja, Sąd, MON, Państwo…) albo „Ty/Cię/Twój”.
2. 2. linia = osobista stawka widza, BEZ liczb (liczby → akapit i pasek). Haczyk z liczbą: 78% pominięć vs 70% bez.
3. Tło zawsze wideo w ruchu od klatki 0 (statyczne zdjęcie: 84% pominięć). Tematy wąskie (prosumenci, branże) → karuzela 13:00, nie rolka.
4. Koniec pętli: ostatni element (Co robisz / Sprawdź sam) kończy się pytaniem lub urwanym zdaniem, na które odpowiada haczyk z klatki 0 – cel ≥ 1 pętla.
5. 18:00 = policja / władza wobec obywatela; 9:00 = „od dziś” albo PILNE ze stawką dla widza. Bez NEWS-ów bez stawki dla widza.
Przykład złamanej reguły 2: „Apteka bez celebryty. / Kara: do 1 mln zł.” i „Gwiazda Polarna nie świeci najjaśniej. / Jest dopiero ok. 48.” (3.12) – od 4.12 nie powtarzać.

## 3.12 – PODRĘCZNIK ZASIĘGÓW obowiązuje od 4.12
- Każda rolka i karuzela wg `BRAND_GROWTH/STRATEGY/PODRECZNIK_ZASIEGOW.md` (10 zasad: pętla przez treść, plansza „pokaż to komuś” z „Po ludzku”, numer rubryki od klatki 0 + „Poprzedni: #N” w opisie, wysłanie do konkretnej osoby, miara nr 1 = (udostępnienia+zapisy)/zasięg). Haczyki na 4–6.12: `BRAND_GROWTH/CONTENT/haczyki_2026-12-04_06.md` (fakty do weryfikacji w dostawie).

## 6.12 – Poznań działa, „Twój rabat” nie (IG, 48 h)
- „Ogrody w SPP” (Poznań, konkretna ulica/dzielnica) – 135 wyśw. po 11 h, najlepsza z tygodnia (1,66× mediany). „Twój rabat może kłamać” – 89,5% pominięć: haczyk bez znanego podmiotu i bez miejsca. Od następnej rolki: przy temacie ogólnym dawać w 1. linii konkretny podmiot lub miejsce („Sklep…”, „Poznań…”, „TSUE…”), nie samo „Twój”. Miara nr 1 (udostępnienia+zapisy) nadal 0 – w zakończeniu konkretny adresat „wyślij…”.

## 9.12 – przestój sesji 8–9.12
- Przypomnienia z 8.12 6:30 i kolejne nie wywołały pracy – dotarły dopiero 9.12 ok. 14:30 hurtem. Przepadło 5 dostaw. Po powrocie: najpierw komunikat do Michała (co przepadło), przywrócenie łańcucha PILNE, potem najbliższa dostawa; zaległych nie odrabiać (nieaktualne), chyba że Michał poprosi.

## 12.12 – haczyk-pytanie znowu przegrywa
- KROPiK („Twój pies bez czipa?”) 77,8% pominięć, POLICJA #21 („Zatrzymał Cię policjant?”) 100% pominięć, śr. 1,5 s. Obie zaczynały się od pytania – wbrew regule „haczyk-stwierdzenie”.
- Reguła od następnej rolki: pierwsza linia haczyka NIGDY nie kończy się znakiem zapytania. Pytanie tylko na końcu (pytanie o ocenę). Przykład poprawki: „Policjant Cię zatrzymał. / Sąd może Cię wypuścić od ręki.”

## 13.12 – lekcja tygodnia 7–13.12
- Haczyk-stwierdzenie: śr. 64,6% pominięć; haczyk-pytanie: 78,9% (#20 vs #21 w tej samej serii: 63,1% vs 77,8%). Reguła z 12.12 zostaje: pierwsza linia bez „?”.
- 0 z 5 rolek NEWS/PILNE pojawiło się na IG (oraz Choczewo i prohibicja). Rolka, która nie wychodzi na IG, nie buduje zasięgu – do decyzji Michała, czy NEWS/PILNE robić tylko z gwarancją publikacji.
- Mit z lekcji: 0 w tygodniu (wymóg 3). Od 14.12 pilnować filaru „szkoła kłamała” w slotach 9:00/18:00.

## 14.12 – tło z magazynu: sprawdzić klatki pod kątem ludzi
- `2026-11-10/wideo/tablica.mp4` pokazuje dłoń przy tablicy (w arkuszu klatek widoczna) – narusza „bez ludzi”. Do tematów szkolnych używać obrazu `2026-11-10/obrazy/klasa_tablica.jpg` (pusta klasa, zoom). Przed renderem zawsze obejrzeć 2 klatki tła.

## 16.12 – drugi przestój sesji (14.12 ~15:30 → 16.12 14:30)
- Przepadło 7 dostaw (POLICJA #22 z pon., cały wtorek, śr. 9:00 i 13:00) i łańcuch skanów PILNE. Postępowanie jak 9.12: najpierw krótka wiadomość do Michała, potem odtworzenie łańcucha PILNE i bieżąca dostawa; zaległych nie odrabiamy bez prośby.

## 17.12 – Facebook to główna widownia (Michał, zrzut siatki profilu 17.12 9:29)
- Liczby na siatce profilu IG = IG + crosspost FB. Composio/API IG pokazuje tylko IG, więc zaniża wynik kilkadziesiąt razy (POLICJA #22: API 144, siatka 9 573). Konto: 336,7 tys. wyświetleń w 30 dni.
- Michał: na FB jest starsza publiczność, zainteresowana państwem, policją i prawem; IG to młodzież bez zainteresowania tymi tematami. Wniosek audytu 16.12 „niski zasięg” dotyczył tylko IG – nieaktualny.
- Siatka 17.12: przypięte (art. 246, korek za torami, przeszukanie) 83–97 tys.; izba wytrzeźwień 9 573; stan wojenny 4 218; NFZ/DPS 2 644; Żabka/Dino 2 121; Konstytucja (mit z lekcji) 1 307.
- Reguła: ocena rolek = liczba z siatki profilu (zrzut od Michała), nie API IG. Tematy, haczyki i ton piszemy pod widza FB (dorosły, pamięta szkołę i PRL, interesuje się państwem). Mit z lekcji najsłabszy także z FB – częstotliwość do decyzji Michała.
- **Cofnięcie reguły „pierwsza linia bez ?” (17.12):** pominięcia 78,9% vs 64,6% (wpis 12.12) liczono z API IG, czyli z młodej widowni IG. Na FB rolka „Zatrzymał Cię policjant?…” (art. 246) ma 83–97 tys. Od 17.12: pytanie o konkretną sytuację widza w pierwszej linii (haczyk lub pierwsza linia opisu) JEST dozwolone („Zatrzymał Cię policjant?”, „Strażnik chce zajrzeć Ci do torby?”). Zakazane zostają puste pytania („…? Sprawdźmy.”, „Wiesz, że…?”). Format hitów: konkretna sytuacja z życia widza + przepis dosłownie + „Co robisz”.

## 17.12 wieczór – DECYZJA MICHAŁA: hook w 3 krokach (obowiązuje od 18.12, każda rolka, karuzela, PILNE)
Michał: „Pierwsza linijka hooka musi dać kontekst, następnie wciągnięcie… a krok trzeci to zwrot pod prąd. Ta potrójna kombinacja to przepis na hook, który działa za każdym razem.”
1. **KONTEKST** (pierwsza linia, biała): widz od razu wie, o jakiej sytuacji mowa i że dotyczy jego (kto/co/gdzie). Może to być pytanie o jego sytuację („Zatrzymał cię policjant?”).
2. **WCIĄGNIĘCIE** (druga linia, żółta): obietnica, że za tym jest coś, czego widz nie wie – ma chcieć doczytać („Sąd może cię wypuścić od ręki.”).
3. **ZWROT POD PRĄD** (riposta, czerwona): szarpnięcie na inną ścieżkę – zaprzecza temu, czego widz się spodziewał („I powiadomić jego przełożonego.”).
- Mapowanie w specu petla7: haczyk[0] = kontekst, haczyk[1] = wciągnięcie, riposta = zwrot. Karuzela: cover title = kontekst, accent = wciągnięcie, slajd 3 (twist) = zwrot (zapowiedziany już na coverze w „sub”).
- Limit słów: kontekst + wciągnięcie ≤ 10 słów, zwrot ≤ 6 słów (zastępuje „haczyk ≤ 7 słów”; hity 83–97 tys. miały 10–14 słów w trzech częściach).
- Kontrola przed renderem: każda z 3 części nazwana w karcie rolki; jeśli zwrot tylko powtarza wciągnięcie albo nie zmienia kierunku – przepisać. Zwrot zawsze prawdziwy i ze źródłem (granice bez zmian).

## 18.12 – błąd w POLICJI #19 (7.12): przeoczony wyrok SN
- Rolka podała „prawomocnie uniewinnia” i „może trafić do SN” jako stan bieżący, a SN uchylił uniewinnienie najpóźniej 28.11 (Onet 28.11, Głos Wlkp. 18.12, TVP3). Skan 7.12 widział kasację tylko w 1 redakcji.
- Reguła: przy sprawie sądowej sprzed > 1 miesiąca przed renderem zawsze wyszukaj „<sprawa> Sąd Najwyższy / kasacja / apelacja” z ostatnich 60 dni i podaj stan na dzień publikacji. Błąd po publikacji → sprostowanie w przypiętym komentarzu i w opisie, od razu.

## 19.12 – agenci blokowani zgodą na WebFetch
- 3 razy w 2 dni (karuzela 18.12, rolka 9:00 19.12, skan 8:30 19.12) agent czekał na zgodę Michała na otwarcie strony i dostawa się spóźniła.
- Reguła: przy dostawie z terminem uruchamiam agenta z poleceniem „bez WebFetch na nowe domeny – tylko WebSearch”; jeśli o T−60 min nie ma plików, przerywam agenta i kończę sam (wzór: dostawy 18.12 13:00 i 19.12 9:00/13:00).

## 20.12 – nauka od najlepszych (playbook `docs/agent/playbook_najlepsi.md`, obowiązuje od 21.12)
Wzór TOP 4 z siatki (art. 246, korek za torami, przeszukanie bez sądu, izba wytrzeźwień): Ty wobec władzy + utrata lub odzyskanie ochrony, zwrot 1-5 słów, pętla 7 s, tło wideo, artykuł na klatce 0. Wzorce twórców: Ugo Lord i Audit the Audit (prawdziwa sytuacja + werdykt prawa, odpowiedzi filmem na komentarze), Stop Cham (numerowana seria), Shorts „3 prawa, które musisz znać”.
1. Temat slotu: Ty wobec władzy + „bez sądu / legalnie / od ręki”; mit z lekcji tylko z kątem „co to znaczy dla Ciebie dziś”.
2. Zwrot 1-3 słowa (cel); kontekst + wciągnięcie 4-10 słów.
3. Raz w tygodniu „sprawa + werdykt przepisu”: plansza `wycinek` + „Czy mógł? Przepis mówi…” + „Co robisz” (bez cudzego wideo i nazwisk, domniemanie niewinności).
4. Dwa razy w tygodniu pętla-odpowiedź na pytanie z komentarza (TT: „Odpowiedz filmem”; IG/FB: anonimowo).
5. Raz w tygodniu format „3 rzeczy” z już zweryfikowanych faktów hitów.
6. W paczce dostawy: przypięty komentarz z pytaniem o ocenę + 3 szkice odpowiedzi na 1. godzinę.
7. 1. linia opisu = hook + fraza wyszukiwania (≤ 125 znaków), ta sama fraza na planszy lub w pasku, ≤ 5 hashtagów.
8. Jedno CTA wysłania z konkretnym adresatem z życia widza FB.
9. Pętla 7 s z otwartym końcem do klatki 0; na IG/FB tylko nasz plik bez znaku wodnego TikToka.
10. Ocena tylko z siatki profilu: zrzut co niedzielę + 24 h po rolce policyjnej; API IG jako uzupełnienie.
Do decyzji Michała: YouTube Shorts (E1), Collab z 1 partnerem (E6), test karuzeli IG/FB (E5).

## 23.12 – przerwa w dostawach 21–23.12
- Tygodniowy limit użycia konta wyczerpany 20.12 wieczorem (reset 23.12 12:00). Przez ten czas sesja i agenci nie działali, przypomnienia czekały w kolejce. Lekcja: oszczędzać zużycie – skany PILNE i analizy agentami tylko gdy potrzebne; przy zbliżaniu się do limitu ograniczyć agentów i priorytet dać dostawom 18:00.

## 24.12 – przypomnienia mogą mieć nieaktualne fakty
- Przypomnienie Wigilii podało „sklepy 24.12 do 14:00” – stan sprzed 2025 (od 1.02.2025 Wigilia jest dniem wolnym, także w handlu). Fakty z treści przypomnień zawsze weryfikować jak każde inne.

## 27.12 – raport tygodnia 21–27.12 (wdrożone od 28.12)
- Hook 3-krokowy 10/10, ale limit K + W ≤ 10 słów złamany 2× (Wigilia, darowizna – po 11). Kontrola słów w karcie rolki przed renderem – obowiązkowo.
- Wnioski z API IG przy n = 1 zapisujemy jako hipotezę, nie regułę (przegląd 27.12 „stwierdzenie bije pytanie” był sprzeczny z danymi – nasza reklamacja też zaczynała się pytaniem). Reguła 17.12 bez zmian.
- Różnorodność 4/10: 5 formatów, 0× filar 1, 6/10 rolek o policji/służbach, 10/10 teł z magazynu listopadowego. Od 28.12: TOP i QUESTION w tygodniu, karta rolki wpisywana w `BRAND_GROWTH/CONTENT/CONTENT_CALENDAR.md` przy każdej dostawie; nowe tła tylko z darmowych narzędzi (decyzja 23.12).
- Zwycięzcy do promowania brak (IG 137 = 1,17× mediany, próg 587,5; siatki brak od 17.12).
