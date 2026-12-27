# Raport tygodniowy marki – 21–27.12.2026 (łącznie z „/zespol tydzien” i `zm-reklama-platna`)

Przygotował: Brand Growth Director (subagent sesji głównej), niedz. 27.12.2026. Bez WebFetch; 3 WebSearch (tylko do listy kandydatów na tydzień 28.12–3.01).

**Skąd dane:**
- Dostawy: `docs/agent/kalendarz.md`, `docs/opublikowane.md` (wpisy 23–27.12), spece `publikacje/2026-12-23…27/*/spec.json`.
- Instagram (tylko IG, Composio, odczyt): `docs/zespol/petla/2026-12-27_wyniki.md` (jedyny przegląd tygodnia; okno 14 dni 13–26.12, n = 18). Przeglądów 20–26.12 w repo nie ma.
- Siatka profilu (IG + FB): **BRAK** – ostatni zrzut 17.12. Facebook, TikTok, YouTube Shorts: **BRAK danych**.
- Liczby (słowa w hookach, krotności mediany, rozkład formatów) policzone w kodzie (Python).

## 1. Co wyszło w tygodniu

### Sloty i dostawy

| | Plan | Dostarczone | Przepadło |
|---|---|---|---|
| Rolki 9:00/18:00 | 14 | **9** | 21.12 9:00 i 18:00, 22.12 9:00 i 18:00, 23.12 9:00 – limit użycia konta (reset 23.12 12:00) |
| NEWS poza slotami | – | **1** | – |
| Karuzele 13:00 | 0 | 0 | zgodnie z decyzją Michała 23.12 (bez karuzel) |

### Rolki (10 materiałów; format przypisany wstecz – kart rolki przed renderem znów nie było)

| Data | Etykieta | Hook: kontekst / wciągnięcie / ZWROT | Słowa K+W / Z | Filar | Format |
|---|---|---|---|---|---|
| śr. 23.12 ok. 16:30 | NEWS · SŁUŻBY | Ukradli Ci auto? Dzwonisz na policję. / CBA zatrzymało 5 policjantów. / Gang aut w tle. | 10 / 4 | 2 | NEWS |
| śr. 23.12 18:00 | POLICJA #24 | Rano po Wigilii za kierownicą? / Alkomat coś pokazał. / Żądaj krwi. | 8 / 2 | 3 | POV |
| czw. 24.12 9:00 | TWOJE PRAWA | Kazali Ci dziś pracować w sklepie? / Wigilia jest wolna od 2025. / Szef ryzykuje 100 tys. | **11** / 4 | 3 | BA |
| czw. 24.12 18:00 | TWOJE PRAWA | Petardy już huczą przed Sylwestrem? / Dla prawa to wybryk. / Do 5 tys. zł. | 9 / 4 | 3 | MYTH |
| pt. 25.12 9:00 | PIENIĄDZE | Gotówka od rodziców pod choinką? / Ponad 36 120 zł w kopercie. / Fiskus może wziąć 20%. | **11** / 4 | 4 | EXPLAINER |
| pt. 25.12 18:00 | POLICJA #25 | Awantura domowa w święta? / Dzwonisz po policję. / Sprawca wychodzi. Nie Ty. | 7 / 4 | 3 | POV |
| sob. 26.12 9:00 | NEWS · POLICJA | Trafiasz do policyjnej celi? / Pilnuje Cię policjant. / Ten trafił do aresztu. | 7 / 4 | 2 | NEWS |
| sob. 26.12 18:00 | TWOJE PRAWA | Prezent zepsuł się po świętach? / Sklep odsyła do gwarancji. / Odpowiada sklep. 2 lata. | 9 / 4 | 3 | MYTH |
| nd. 27.12 9:00 | NEWS · POZNAŃ | Policjant skazany za łapówkę? / Sąd potem go uniewinnił. / SN: nie tak szybko. | 8 / 4 | 2 | NEWS |
| nd. 27.12 18:00 | TWOJE PRAWA · POLICJA | Policja chce Twój telefon? / Oddajesz go „dobrowolnie”. / Tracisz bezpiecznik. | 7 / 2 | 3 | POV |

### Jakość redakcyjna
- **Hook w 3 krokach: 10 z 10.** Limit K+W ≤ 10 słów – złamany 2× (Wigilia, darowizna – po 11). Zwrot ≤ 6 słów – 10 z 10.
- **Sprostowanie POLICJI #19 zrobione** – w opisie rolki SN z 27.12 (pytanie 3 z raportu 20.12 zamknięte w części „opis”; przypiętego komentarza na IG/FB nie widzę w repo).
- Tematy pod dzień publikacji (Wigilia, petardy, prezent, darowizna) – trafione w kalendarz widza. Plan z raportu 20.12 (wariant B „Święta bez ściemy”) zrealizowany w praktyce mimo braku formalnej decyzji.
- **Obraz: 10 z 10 teł z magazynu Higgsfield z listopada**, `noc_niebieskie_swiatla` dwa razy (#24 i telefon). Zero nowych ujęć – zgodne z decyzją 23.12 (tylko darmowe modele), ale kadr się powtarza.

## 2. Co działało, co nie – wyniki

**Uwaga metodyczna (bez zmian od 17.12):** API IG pokazuje 0,1–5% prawdziwego wyniku (siatka 17.12). Poniżej są **tylko liczby IG** – nie wolno z nich wyciągać ocen tematów pod widza FB.

| Rolka (publikacja IG) | Wyśw. IG | × mediana 117,5 | Śr. czas | Pominięcia |
|---|---|---|---|---|
| Reklamacja prezentu (26.12 18:41) | 137 | 1,17 | 4,6 s | 70,3% |
| Darowizna w gotówce (26.12 11:35) | 117 | 1,00 | 2,3 s | 79,2% |
| „Nietrafiony prezent? Nawet paragon…” (24.12 13:12 – **nie z naszych dostaw**, temat z `docs/zespol/promocja/2026-12-19_akcje.md`, pkt 6) | 15 | 0,13 | – | 85,7% |

**Działało (sygnał słaby, n = 1, tylko IG):**
- Reklamacja prezentu: sytuacja widza „po świętach” + błędne przekonanie („sklep odsyła do gwarancji”) + zwrot z liczbą. Najlepsza w oknie 48 h, retencja lekko powyżej mediany okna (4,0 s, 71,3%).
- Seria policyjna dowieziona w święta (#24, #25) bez przerwy – ciągłość serii zachowana.

**Nie działało:**
- Darowizna: kwota „36 120 zł” w pierwszej klatce nie zatrzymała (2,3 s – połowa mediany czasu). Finanse kolejny raz na progu.
- 0 udostępnień i 0 zapisów na IG – kolejny przegląd z rzędu (miara nr 1 z FB nieznana).
- **Kolejność publikacji nie zgadza się z dostawami:** darowizna dostarczona na 25.12 9:00, na IG 26.12 11:35; 25.12 – brak rolek na IG. Rolek z 23–24.12 i 27.12 przegląd nie obejmuje – nie wiemy, czy i kiedy wyszły.

**Korekta wniosku z przeglądu 27.12:** zdanie „stwierdzenie bije pytanie” (reklamacja vs „Nietrafiony prezent?…”) nie jest poparte danymi – **nasza reklamacja też zaczyna się od pytania** („Prezent zepsuł się po świętach?”). Różnica dotyczy treści (inny kąt, emoji, publikacja w Wigilię o 13:12), n = 1, tylko IG. Reguła 17.12 (pytanie o sytuację widza dozwolone) zostaje bez zmian.

## 3. Różnorodność formatów i filarów – ocena 4/10

| Zasada | Stan tygodnia | Wynik |
|---|---|---|
| Min. 6 formatów tygodniowo | **5** (NEWS 3, POV 3, MYTH 2, BA 1, EXPLAINER 1) | NIE (20.12: 3 – poprawa) |
| Żaden format > 2 razy z rzędu | maks. 1 z rzędu | TAK (pierwszy raz od 6.12) |
| Filar 1 „szkoła kłamała” min. 3× | **0×** | NIE |
| Maks. 2 rolki z rzędu z filarów 2+3 | 10 z 10 rolek z filarów 2–4, z czego 9 z filarów 2+3 | NIE |
| Policja pon./śr./pt. 18:00 | śr. #24, pt. #25; pon. przepadł (limit) | 2 z 3 |
| Karta rolki + ocena ≥ 7 w `CONTENT_CALENDAR.md` | brak (6. tydzień) – uzupełniłem wstecz | NIE |
| Rotacja układów pętli | jeden układ `petla7` w 10 z 10 | NIE (czeka od 29.11) |

Tematycznie policja/służby: **6 z 10** rolek (Żary, #24, #25, Kępno, SN, telefon), w tym 3 NEWS o policjantach z zarzutami/wyrokami w 4 dni. To zgodne z widzem FB, ale grozi odbiorem „konto przeciw policji” – kąt musi zostać przy przepisie i prawach obywatela (tak jest w specach).

**Ocena składowa:** temat 5, kompozycja 3, schemat narracji 4, hook 6, nowość 2, doświadczenie 3 → **3,83 ≈ 4/10** (20.12: 4/10).

## 4. Trzy decyzje na tydzień 28.12–3.01

**D1. Nowa kompozycja zamiast nowego tematu – 2 formaty, których w grudniu nie było: TOP i QUESTION.** Pon. 28.12 18:00 POLICJA #26 jako TOP („3 rzeczy, które policjant musi zrobić przy kontroli” – tylko fakty już zweryfikowane w #20–#25, przed renderem sprawdzić aktualność przepisów). Jedna rolka QUESTION (spór o zasadę, dwie strony). Cel: ≥ 6 formatów, przy tematach, które działają na FB. Karta rolki + ocena przed renderem – wpis w `CONTENT_CALENDAR.md` przy każdej dostawie (wzór: tydzień 21–27.12 w tym pliku).

**D2. Pomiar przed wnioskami.** Bez zrzutu siatki (IG + FB) i bez danych z TikTok Studio i YouTube Studio (Shorts publikujemy od decyzji 23.12) nie wskazujemy zwycięzcy i nie zmieniamy reguł hooka. Prośba do Michała – pkt 7. Reguły z przeglądów API IG przy n = 1 opisujemy jako hipotezę, nie lekcję.

**D3. Sylwester i Nowy Rok – tematy praktyczne, bez fajerwerków (były 24.12).** Kandydaci z przeglądu tytułów (3 WebSearch, 27.12) – **nic nie jest zweryfikowane**, pełna procedura (dokument pierwotny + 2 źródła, fact-check osobnym agentem):

| Slot | Temat | Filar | Format | Hook (hipoteza) | Do sprawdzenia |
|---|---|---|---|---|---|
| śr. 30.12 9:00 | „Cisza nocna 22–6” – mit z życia | 1 | SVR | „Cisza nocna od 22? / Ustawa nie zna tych godzin. / Liczy się, czy zakłócasz.” | art. 51 k.w. (użyty 24.12 – inny kąt: godziny, nie petardy), regulaminy wspólnot; tylko z wyrokiem/komentarzem + 2 redakcje |
| czw. 31.12 18:00 | Szampan o północy na rynku | 3 | QUESTION | „Sylwester na rynku w Poznaniu? / Toast szampanem o północy. / Dla prawa – wykroczenie.” + pytanie „Powinien być wyjątek na tę jedną noc?” | art. 14 ust. 2a i 2b ustawy o wychowaniu w trzeźwości (gmina może wyznaczyć miejsca), art. 43¹ k.w. – wysokość kary; uchwała Rady Miasta Poznania / komunikat SM Poznań o imprezie sylwestrowej |
| pt. 1.01 18:00 | OD 1 STYCZNIA – jedna zmiana dla kierowcy albo pracownika | 4 | BA | „Od dziś … / Wczoraj było X. / Dziś Y.” | wybrać jedną zmianę z Dz.U./ISAP z datą wejścia 1.01.2027 (płaca minimalna 2027, ewentualne zmiany dla kierowców); taryfikator 2027 w tytułach to **projekt** – nie używać jako obowiązującego |
| sob. 2.01 9:00 | Mit z lekcji z kątem „co to znaczy dziś” | 1 | MYTH | do wyboru z `docs/pomysly-tematow.md` | – |

Filar 1 w tym tygodniu: cel 2× (30.12, 2.01) – realnie, przy widzu FB, który mit czysto szkolny ocenia najsłabiej (siatka 17.12). Policja: pon. 28.12 (TOP), śr. 30.12, pt. 1.01 – jeśli Michał w Nowy Rok woli przerwę, pt. 1.01 18:00 = OD 1 STYCZNIA zamiast policji (do decyzji, pkt 7).

## 5. Zespół – tydzień (wg `docs/zespol/HARMONOGRAM.md`)

| Zadanie | Stan | Uwagi |
|---|---|---|
| `zm-analityk-postow` (codz.) | **1 z 7** (27.12) | 21–23.12 limit; 24–26.12 brak przeglądów w repo |
| Community, pytania dyskusji | pytania w opisach rolek | komentarzy z FB nie widzimy |
| Research / promocja | plan akcji z 19.12 wykorzystany (Wigilia, petardy, prezent) | – |
| Karuzele 13:00 | wstrzymane decyzją 23.12 | `HARMONOGRAM.md` i CLAUDE.md nadal opisują karuzelę 13:00 – do aktualizacji przez sesję główną |
| `/zespol tydzien` + `zm-reklama-platna` | ten raport | – |
| Wyzwalacz REKORD | nieoceniony (brak siatki) | – |

## 6. Reklama płatna (`zm-reklama-platna`)

- Próg zwycięzcy: ≥ 5× mediany z 14 dni. IG: mediana 117,5 → próg **587,5**; najlepsza rolka tygodnia 137 (**1,17×**). Siatki IG + FB brak od 17.12.
- **Wniosek: brak zwycięzcy.** Nic nie proponuję do promowania w tym tygodniu; budżet 0 zł do decyzji Michała.
- Kandydat z raportu 20.12 (POLICJA #22) – promocja z tamtego szkicu musiałaby skończyć się do 31.12 (opłata 469,90 zł z obwieszczenia na 2026). Od 1.01 – tylko po sprawdzeniu obwieszczenia na 2027. W praktyce: odpuścić.
- Gdy zrzut siatki pokaże rolkę ≥ 5× mediany siatki: szkic jak 20.12 (Promuj w IG z emisją na FB, cel – obserwujący, 30+, Polska/Wielkopolska, test orientacyjny 60–90 zł, stop po 1. dniu bez obserwujących). Uruchamia i płaci wyłącznie Michał.

## 7. Pytania do Michała

1. **Zrzuty:** siatka profilu IG (IG + FB) dziś/jutro + jeśli możesz – YouTube Studio (Shorts, 7 dni) i TikTok Studio (7 dni). Bez tego trzeci tydzień bez oceny zwycięzcy.
2. **Które rolki z 23–27.12 wyszły i gdzie?** (API widzi tylko darowiznę i reklamację z 26.12 oraz „Nietrafiony prezent” z 24.12 – czy to Twój materiał?).
3. **Nowy Rok (pt. 1.01):** zwykłe sloty, tylko 18:00 („OD 1 STYCZNIA”) czy przerwa?
