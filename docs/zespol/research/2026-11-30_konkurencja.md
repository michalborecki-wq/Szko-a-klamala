# Przegląd konkurencji – poniedziałek 30.11.2026

Agent: zm-obserwator-konkurencji. Baza: `BRAND_GROWTH/ANALYTICS/KONKURENCJA_2026-11-15.md`, `docs/analiza-konkurencji-2026-10.md`. Metoda: WebSearch + WebFetch stron publicznych, bez logowania.

## Ograniczenia (uczciwie)

- WebSearch zwraca tylko tytuły i linki; profile IG/TikTok bez logowania nie pokazują liczb. **Wyświetlenia, polubienia i udostępnienia konkretnych kont z tygodnia 23–29.11: BRAK.**
- Kilka stron nie dało się otworzyć (pap.pl, wprost.pl, demagog.org.pl – błąd po stronie serwisu). Wnioski z tych pozycji opieram wyłącznie na tytułach wyników wyszukiwania i oznaczam „tylko tytuł”.
- Nie wyciągamy ranking kont „kto wygrał tydzień” – brak danych, nie zgadujemy.

## Co sprawdzone w źródle

| Sygnał | Źródło | Co z tego wynika dla nas |
|---|---|---|
| Instagram 30.04.2026 rozszerzył kary za brak oryginalności na zdjęcia i karuzele kont-agregatorów (ocena konta w oknie 30 dni; jeśli większość postów to reposty – konto traci polecenia w Eksploruj). Cudzy materiał dozwolony, gdy edycja „dodaje realną wartość”, a nie tylko go przytacza. | [Social Media Today](https://www.socialmediatoday.com/news/instagram-expands-originality-reach-penalties/819016/) | Konta newsowe, które wklejają zrzuty nagłówków, tracą zasięg – nasza plansza `wycinek` + własny tekst + dokument pierwotny to przewaga. Pilnować: żadna karuzela 13:00 nie może być „zrzut + 1 zdanie”. |
| Facebook: Meta wycofuje dodatkowe prywatne profile – znikną w grudniu 2026 (przegląd tyg. 47, 16.11). | [Kontentino, tydz. 47](https://www.kontentino.com/pl/blog/social-media-news-listopad-2026-tydzien-47/) | Nas nie dotyczy bezpośrednio (crosspost z IG idzie z konta IG). Do obserwacji: czy w grudniu zmienią się wyświetlenia z FB (>90% naszego zasięgu). |
| TikTok: wg raportu TikTok UK prawie 1/3 widzów Live kupuje prezentowane produkty. | jw. | Nie dla nas teraz (bez twarzy, bez Live). Odnotowane. |
| Reuters DNR 2026, Polska: zaufanie do newsów 39% (−8 pkt); twórcy newsowi rosną na YouTube (Kanał Zero, nowy Kanał TAK!). TikTok i Instagram w raporcie dla Polski nie są omówione. | [Reuters Institute DNR 2026 – Polska](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/poland) | Niskie zaufanie = popyt na „sprawdzam, skąd to wiadomo”. Nasz wyróżnik: dokument pierwotny na ekranie, nie opinia gadającej głowy. |

## Obserwacje z wyników wyszukiwania (tylko tytuły – do potwierdzenia przed użyciem)

- Wśród wyników o „wiralowych nagraniach policji” powtarza się wzorzec **weryfikacji**: Demagog odkłamuje nagrania przypisywane polskiej policji (stare nagranie podane jako nowe, rzekome patrole niemieckiej policji, fałszywe zdjęcia podejrzanego, oszuści podszywający się pod wizerunek Komendanta Głównego). Treści „to nagranie kłamie” krążą obok samych wiralów. Część z tych spraw dotyka polityki lub migracji – **te odpadają** (zakazy z CLAUDE.md).
- Tytuły mediów o interwencjach („wszystko się nagrało”, „jest reakcja komendanta”) – rama „nagranie → reakcja służby”. Daty i treści niesprawdzone (strony nie otworzyły się) – **nie używać jako faktów**.
- Konta prawne z twarzą (typ „porady prawnika”) nadal są punktem odniesienia w tytułach o TikToku – bez nowych danych o ich wynikach w tym tygodniu (BRAK).

## Co możemy zrobić inaczej i lepiej (bez kopiowania)

1. **Format „Szkoła kłamała sprawdza wiral”** – rolka 7 s: haczyk „To nagranie kłamie. Sprawdziliśmy.” → plansza `dokument` (komunikat policji/prokuratury lub data pierwszej publikacji) → riposta → „Jak sam sprawdzisz nagranie” (wyszukiwanie odwrotne kadru, data pierwszego wrzucenia, komunikat KWP). Pasuje do obietnicy marki (obalanie mitów) i do kąta „obywatel może się bronić” – tu: przed dezinformacją. Konkurencja albo wrzuca wiral, albo odkłamuje go długim tekstem – my dajemy dowód w 7 s.
2. **Oryginalność jako tarcza zasięgu** – każda karuzela 13:00 ma własną analizę na slajdzie 3 (zwrot/riposta), nie sam nagłówek. Kontrola na liście przed wysyłką.
3. **„Pokaż źródło” jako znak marki** wobec 39% zaufania – stały element: na klatce z dokumentem mały znacznik „DOKUMENT” + data.

## Czego unikamy

- Reposty cudzych nagrań interwencji (prawa autorskie, wizerunek policjantów, kara za brak oryginalności).
- Wirale z wątkiem migracji, polityki partyjnej, protestów – nawet gdy są „gorące”.
- Twierdzenia „nagranie jest fałszywe” bez źródła pierwotnego (komunikat służby lub udokumentowana data pierwszej publikacji) + 2. niezależnego źródła.

## Przekazanie

- **zm-scenarzysta:** format „sprawdza wiral” do 1 rolki testowej w tym tygodniu (temat z `pilne.py`/`sledczy.py`, tylko po pełnej weryfikacji).
- **brand-director:** wpis eksperymentu do `BRAND_GROWTH/CREATIVE_LAB/EXPERIMENTS.md` (porównanie z mediana rolek policyjnych z tygodnia).

## Decyzja Michała

- Czy dopuszczamy format „sprawdza wiral” w serii o policji (dotyczy cudzych nagrań – pokazujemy tylko naszą planszę z opisem i datą, nie samo nagranie)?
