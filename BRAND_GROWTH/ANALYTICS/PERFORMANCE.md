# Wyniki (skrót; pełne dane: `docs/wyniki.md`, `docs/analiza-wynikow-2026-11-09.md`, `docs/analiza-wynikow-2026-11-11.md`)

Źródło: Instagram przez Composio (tylko odczyt). **Facebook (ponad 90% wyświetleń) nie jest widoczny w API** – potrzebny cotygodniowy zrzut „Statystyki rolki” od Michała. Próbki małe: sygnał, nie dowód.

## Stan 6.12 (tydzień 30.11–6.12, pętla 7 s) – pełny raport: `REPORTS/2026-12-06_raport_tygodnia.md`
- IG: 7 rolek z opisem i odczytem – 397 wyśw., mediana 53 (tydz. 23–29.11: 1800, mediana 144). Mediana 14 dni 81,5 → próg REKORD 407,5; brak REKORDU (maks. 135 – „Ogrody w SPP”, Poznań, po 11 h).
- Pominięcia (zasięg ≥ 19): mediana 66,75% (poprzednio 73,3%); śr. czas mediana 4,05 s. Śr. czas > 7 s tylko przy zasięgu 2–9 (Policja #16, Gwiazda Polarna) – bez znaczenia.
- Najsłabsza: „Twój rabat może kłamać” – 20 wyśw., 89,5% (haczyk bez podmiotu i miejsca). Mity z lekcji: dobra retencja, słaba dystrybucja (zasięg 2–38).
- Miara nr 1: 0 / 342 zasięgu = 0%. Na IG brak Policji #15 i granatnika; 2. rolka bez opisu (3.12 12:12). FB i TikTok – brak danych.

## Stan 29.11 (tydzień 23–29.11, pętla 7 s) – pełny raport: `REPORTS/2026-11-29_raport_tygodnia.md`
- IG: 13 zmierzonych rolek, 1800 wyśw., mediana 144 (tydz. 16–22.11: 485 wyśw., mediana 21). Mediana 14 dni: 87 → próg REKORD 435; brak REKORDU (maks. 230 – „Policja Cię nagrywa”).
- Pominięcia: mediana 73,3%; haczyk-stwierdzenie 70,4% vs pytanie 75,75% (9 vs 4 rolki). Śr. czas: mediana 4,0 s, maks. 5,0 s – żadna rolka tygodnia > 7 s (wyjątek poprzedniego tygodnia: „Przeszukanie” 22.11 – 8,1 s, wersja gęsta ok. 110 słów).
- Najsłabsze: polityka partyjna/immunitety (37, 49). Rolki stają po 24–36 h.
- Zaangażowanie: 1 komentarz (hejt), 1 wysłanie, 0 zapisów. FB i TikTok – brak danych.

## Stan 11.11
| Rolka | Format | Wyśw. IG | Pominięcia 3 s | Śr. czas |
|---|---|---|---|---|
| ZUS daruje 315 mln zł. Jest haczyk. | NEWS | 109 | 66% | 3,8 s |
| Wielkiego Muru nie widać z Księżyca | MYTH + tło wideo | 5 | 67% | 7,7 s |
| „Pilny komunikat skarbówki” | NEWS | 9 | 78% | 2,9 s |
| 500 zł miesięcznie przez 30 lat | EXPLAINER | 36 | 91% | 3,4 s |
| +51 km/h na krajówce | NEWS | 38 | 97% | 1,2 s |
| Mandat? Możesz powiedzieć „nie” | MYTH | 6 | 100% | 1,2 s |
Udostępnienia i zapisy: 0 we wszystkich rolkach konta. Rekord łączny (IG+FB, zrzut): Policja #1 ok. 2 tys.; Francja i ISS po 1,1 tys.

## Co wiemy
1. Haczyk: podmiot znany każdemu + liczba/zaprzeczenie + otwarta pętla trzyma (≤ 75%); żargon, znak „+”, pytanie na początku – nie (≥ 90%).
2. Rekordy zasięgu zrobiły rolki z filaru „szkoła kłamała” (Francja, ISS) i pierwsza policyjna – nie rolki o urzędach.
3. Średni czas 1–4 s przy rolkach 26–39 s: większość widzów nie dochodzi do zwrotu akcji.

## Czego nie wiemy (luki pomiaru)
- Wyników z Facebooka per rolka, demografii, źródeł ruchu.
- Wyników TikToka (brak konektora) – do ręcznego zrzutu.
- Wpływu zmian z 11–13.11 (nowy wygląd, żółta okładka) – pierwszy pomiar 14.11.

## Następny pomiar
14.11 wieczorem: rolki 12.11 (×2) i 13.11 (×2) – ta sama tabela + kolumny Format, Okładka, Tło.

## Zrzut Facebooka (zgoda Michała 13.11)
Co niedzielę Michał przysyła zrzuty „Statystyki rolki” (IG → rolka → Statystyki) dla rolek z tygodnia. Tabela: rolka | wyśw. łącznie | z FB | śr. czas | pominięcia | udostępnienia.

## TikTok – pomiar (prośba Michała 13.11)
- **Composio → TikTok (logowanie konta): nie działa** – TikTok odrzuca aplikację pośrednika („Coś poszło nie tak… client_key”, 13.11 7:29). To błąd po stronie integracji, nie konta. Niedokończone połączenia usunięte. Ponowić próbę za kilka tygodni albo po założeniu własnej aplikacji w TikTok for Developers (wymaga weryfikacji – na razie nie).
- Publiczna strona profilu nie oddaje danych automatom; zabezpieczeń nie obchodzimy.
- **Droga obowiązująca (0 zł):** raz w tygodniu Michał pobiera w TikTok Studio na komputerze (tiktok.com/tiktokstudio → Analityka → „Pobierz dane”) plik z zakładki Treści i Przegląd (ostatnie 7 dni) i wysyła w rozmowie; agent wczytuje CSV/XLSX i dopisuje tabelę: film | wyświetlenia | polubienia | komentarze | udostępnienia | śr. czas | obejrzane do końca. Z telefonu: zrzuty „Analityka filmu” dla 3 najlepszych i 3 najgorszych.
- Opcja płatna (ok. 0,001 USD za zapytanie, publiczne liczniki bez czasu oglądania) – tylko za zgodą Michała.

### TikTok – pierwszy pomiar (zrzuty Michała, 13.11 7:32)
| Film | Publikacja | Wyśw. | Polub. | Kom. | Udost. | Zapisy | Śr. czas | Do końca | Śr. % filmu | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| „Pilny komunikat skarbówki” to nie kara. To telefon. (31,6 s) | 10.11 19:50 | 9 | 0 | 0 | 0 | 0 | 4,5 s | 0% | 14% | większość wychodzi po 0:02; krzywa: ok. 35% po 2 s, ok. 20% po 4 s, ok. 10% do 26 s; źródła ruchu niedostępne (< 100 wyśw.); wszystkie wyświetlenia 10.11, potem 0 |

Wnioski robocze (1 film – sygnał, nie dowód):
1. **9 wyświetleń w 3 dni to problem dystrybucji, nie haczyka.** TikTok zwykle pokazuje nowy film przynajmniej kilkudziesięciu–kilkuset osobom; tu po pierwszej godzinie ruch ustał. Przy 9 widzach nie da się oceniać treści.
2. Kształt krzywej jest taki sam jak na IG (ucieczka w 2 s) – pierwsza klatka nadal rozstrzyga.
3. Do sprawdzenia przez Michała: (a) lista filmów w Analityce → Treści – czy wszystkie mają jednocyfrowe wyświetlenia, czy tylko ten; (b) Ustawienia → Pomoc/Wsparcie → „Stan konta” (ograniczenia, naruszenia); (c) czy filmy są wstawiane z aplikacji TikTok (nie z przeglądarki) i z dodanym dźwiękiem z biblioteki; (d) czy przy publikacji nie włącza się „tylko znajomi”/ograniczeń wieku.

### TikTok – drugi film (zrzuty Michała, 13.11 7:33)
| Film | Publikacja | Wyśw. | Polub. | Kom. | Udost. | Zapisy | Śr. czas | Do końca | Śr. % filmu | Źródła | Nowi obs. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| „Od 1 listopada zimówki albo mandat?” (31,3 s; pełnokadrowe tło 3D – opona) | 2.11 21:03 | 1210 | 2 | 0 | 0 | 0 | 5,5 s | 2,02% | 18% | Dla Ciebie 99,5% | 1 |

Korekta wniosku z pierwszego pomiaru: **konto nie jest zablokowane** – TikTok potrafi dać filmowi ponad 1,2 tys. wyświetleń z „Dla Ciebie” w jeden dzień. Różnica 1210 vs 9 wyświetleń dotyczy więc konkretnego filmu.
Co różni te dwa filmy (hipotezy, n=2):
1. Pierwsza klatka: pełnokadrowy, „filmowy” obraz 3D (opona) kontra płaska plansza z ikoną. → zgodne z E2 (ruch/obraz na start).
2. Temat sezonowy i powszechny (opony, 1 listopada) kontra niszowy (płatność PIT telefonem).
3. Haczyk-pytanie z datą kontra zaprzeczenie w cudzysłowie.
Wspólne: widzowie wychodzą po 1–2 s, do końca 0–2%, zero komentarzy i udostępnień – nawet przy 1,2 tys. wyświetleń. Zasięg startowy da się dostać; nie umiemy go utrzymać.
Do zrobienia: lista wszystkich filmów z wyświetleniami (Analityka → Treści), szczególnie rolki 12.11 z tłem wideo – czy pełnokadrowy obraz powtarza efekt.

### TikTok – trzeci film, PROMOWANY (zrzuty Michała, 13.11 7:35)
| Film | Publikacja | Wyśw. | Polub. | Kom. | Udost. | Zapisy | Nowi obs. | Śr. czas | Do końca | Śr. % filmu | Źródła |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Policja #1 „Policjant miał wylegitymować 3 osoby. Kogokolwiek.” (32,2 s; płaska okładka z dowodem) | 3.11 5:23 | 7775 | 81 | 3 | 4 | 6 | **72** | 4,2 s | 2,34% | 13% | Dla Ciebie 95,6%, profil 2,1%, obserwowani 1,2%, inne 1,1%; wyszukiwania: „policja aresztuje dziewczyny”, „Policja szkola” |

Rozkład w czasie (wykres 7 dni): ok. 2 tys. w dniu publikacji (3.11), potem blisko zera, szczyt ok. 5,3 tys. czwartego dnia (ok. 6.11) – to najpewniej promocja. **Do potwierdzenia u Michała:** budżet, cel promocji i liczby z zakładki „Promocja” (podział organiczne/płatne, koszt obserwującego).

Wnioski (3 filmy):
1. **Najlepszy film konta na TikToku to seria o policji z haczykiem niesprawiedliwości** – ok. 2 tys. wyświetleń organicznie pierwszego dnia, przy płaskiej okładce. Temat i haczyk ważą więcej niż rodzaj obrazu; hipoteza „pełnokadrowy obraz” (opona 1210 vs skarbówka 9) słabnie – okładka Policji #1 była taka sama jak skarbówki.
2. **Jedyny film z realnym zaangażowaniem:** 81 polubień (1,0% wyświetleń), 4 udostępnienia, 6 zapisów, 72 nowych obserwujących (0,9% wyświetleń). To pierwsze udostępnienia i zapisy na jakiejkolwiek platformie.
3. Wcześniejszy zapis „Policja #1 – ponad 2 tys., rekord konta” (4.11) dotyczył najpewniej TikToka sprzed promocji, nie Facebooka.
4. Retencja wszędzie taka sama: wyjście po 1 s, średnio 4–5,5 s, do końca 2%. Nawet zwycięzca traci widza na starcie – skrócenie i szybszy zwrot zostają priorytetem.
5. **Uwaga do decyzji z 13.11 (policja 2× w tygodniu):** dane TikToka przemawiają za utrzymaniem policji 3× – do decyzji Michała.

### TikTok – siatka profilu (zrzut Michała, 13.11 16:59)
| Film | Wyświetlenia |
|---|---|
| Opinie w Google sprzedawano pakietami (13.11 rano, żółta okładka) | 6 |
| Mandat za letnie opony: 0 zł (12.11) | 792 |
| „7 razy” – strażnik parku (karuzela/film 13:00) | 721 |
| Pożyczasz 6000 zł. Oddajesz 13 000. (12.11) | 741 |
| Policja #1 – „weekly report Nov.02–Nov.08” (ponowna publikacja?) | 762 |
| +51 km/h na krajówce (11.11) | 836 |
| Wielkiego Muru nie widać z Księżyca (11.11) | 755 |
| „Pilny komunikat skarbówki” (10.11) | 9 |
| 99,8% – Słońce (karuzela) | 88 |

Wnioski:
1. **Typowy film na TikToku ma dziś 720–840 wyświetleń** – wielokrotnie więcej niż na Instagramie (5–110). TikTok jest realnym kanałem zasięgu obok Facebooka.
2. Rozrzut między „zwykłymi” filmami jest mały (721–836), niezależnie od tematu i okładki – wygląda na stałą pulę testową, której żaden film nie przebija (retencja 13–18%, do końca ok. 2%).
3. **Dwa filmy mają 6 i 9 wyświetleń** – to nie słabszy wynik, tylko brak dystrybucji. Wspólne: temat „pilny komunikat skarbówki” i „kupione opinie w Google” – oba brzmią jak oszustwo/usługa sztucznych opinii. Hipoteza: moderacja TikToka wstrzymała je przed „Dla Ciebie”. Do sprawdzenia: w analityce filmu komunikat o ograniczeniu / „nie kwalifikuje się do Dla Ciebie”; dla „Opinii” także to, że film ma dopiero kilka godzin.
4. Żeby przebić pułap ok. 800, trzeba poprawić retencję: krótsze rolki, zwrot w 2.–3. sekundzie, ujęcia zamiast plansz (test: kameleon 13.11).

## IG – pomiar 11.12 (Composio)
Asystencja osobista (10.12 9:00) 19 wyśw., śr. czas 6,4 s, pominięcia 66,7%; SM Kłodzko (10.12 18:00) 3 wyśw.; POLICJA #20, NEWS Starlink i dron Krynica – BRAK na IG. Mediana 14 dni 66, REKORD: nie. Szczegóły: `docs/zespol/petla/2026-12-11_wyniki.md`.

## IG – pomiar 12.12 (Composio)
KROPiK (11.12 8:17) 14 wyśw., 5,3 s, pominięcia 77,8%; POLICJA #21 (11.12 14:36) 11 wyśw., 1,5 s, pominięcia 100%; NEWS dentysta Piła i PILNE Fundusz Sprawiedliwości – BRAK na IG. Mediana 14 dni 51, REKORD: nie. Szczegóły: `docs/zespol/petla/2026-12-12_wyniki.md`.

## IG – pomiar 13.12 (Composio)
POLICJA #20 (opublikowana na IG 12.12 10:33) 149 wyśw., zasięg 103, 5,8 s, pominięcia 63,1% (2,95× mediany); POLICJA #21 → 20 wyśw.; KROPiK → 15 wyśw. (80% pominięć). Choczewo, nocna prohibicja, NEWS recepty DPS – BRAK na IG. Mediana 14 dni 50,5, REKORD: nie. Szczegóły: `docs/zespol/petla/2026-12-13_wyniki.md`.

## IG – pomiar 14.12 (Composio) – ANOMALIA API
Nocna prohibicja (13.12 9:23) 168 wyśw., ale zasięg/czas/pominięcia 0 (sprzeczne); recepty DPS (13.12 13:48) i stan wojenny (13.12 18:22) – 0; POLICJA #20 spadła ze 149 do 0. API zwraca 0 dla 17 z 22 rolek z 14 dni – błąd/reset statystyk, nie pomiar. Odniesienie: mediana z 13.12 = 50,5 → prohibicja 3,33×, REKORD: nie. Granatnik, emerytury – BRAK na IG. Szczegóły: `docs/zespol/petla/2026-12-14_wyniki.md`.

## IG – pomiar 17.12 (Composio)
POLICJA #22 (16.12 17:25) 144 wyśw. po ok. 13 h, zasięg 106, 4,1 s, pominięcia 67,9% (2,04× mediany); PILNE Żabka i Dino (14.12 18:58) 27 wyśw., 9,0 s, pominięcia 57,9% (najlepsza retencja okna); Konstytucja 3 maja (14.12 08:19) nadal 1 wyśw. – brak dystrybucji. Mediana 14 dni 70,5, REKORD: nie (próg 352,5). Szczegóły: `docs/zespol/petla/2026-12-17_wyniki.md`.

## IG – pomiar 18.12 (Composio, tylko IG)
UMWW (17.12 9:23) 44 wyśw., 4,8 s, pominięcia 75,0%; rolka bez opisu poza siatką (17.12 9:24) 39 wyśw., 88,6% pominięć – do wyjaśnienia u Michała; Straż Miejska (18:00) i PILNE mandat (21:30) – BRAK na IG. Mediana IG 14 dni 75, REKORD: nie oceniamy bez zrzutu siatki profilu (FB > 90% wyświetleń). Szczegóły: `docs/zespol/petla/2026-12-18_wyniki.md`.

## IG – pomiar 19.12 (Composio, tylko IG)
Budżet Poznania (18.12 8:23) 17 wyśw. po 22 h, 3,6 s, pominięcia 64,7% (0,30× mediany); POLICJA #23 – adwokat (18.12 19:55) 56 wyśw. po 10,5 h, 3,2 s, pominięcia 75,6% (1,00×), 0 kom. na IG mimo dyskusji na FB; Straż Miejska i PILNE mandat – BRAK na IG drugi dzień. Mediana IG 14 dni 56, REKORD: nie oceniamy bez zrzutu siatki (FB > 90% wyświetleń, `facebook_views` w API – błąd 400). Szczegóły: `docs/zespol/petla/2026-12-19_wyniki.md`.

## IG – tydzień 21–27.12 (Composio, tylko IG; przegląd 27.12)
Reklamacja prezentu (26.12 18:41) 137 wyśw., 4,6 s, 70,3% pominięć (1,17× mediany 117,5); darowizna (26.12 11:35) 117, 2,3 s, 79,2% (1,00×); „Nietrafiony prezent?…” (24.12 13:12, spoza dostaw) 15. 25.12 – brak rolek na IG. REKORD: nie (próg 587,5). Siatka IG + FB, TikTok, YouTube Shorts – BRAK. Raport: `BRAND_GROWTH/REPORTS/2026-12-27_raport_tygodniowy.md`.

## IG – pomiar 2.01.2027 (Composio, tylko IG)
Kraszewskiego 12 (31.12 8:06 UTC) 36 wyśw. po ok. 45 h, 4,8 s, pominięcia 65,2% (0,32× mediany 114, n = 19). Cisza nocna, kara OC, POLICJA #28 – BRAK na IG (nieopublikowane albo niewidoczne w API). REKORD: nie (próg 570). Szczegóły: `docs/zespol/petla/2027-01-02_wyniki.md`.
