# Przegląd konkurencji – poniedziałek 14.12.2026

Agent: zm-obserwator-konkurencji. Baza: `docs/zespol/research/2026-12-07_konkurencja.md`, `2026-12-03_tworcy_PL.md`, `BRAND_GROWTH/ANALYTICS/KONKURENCJA_2026-11-15.md`. Metoda: 9 wyszukiwań WebSearch + 6 stron WebFetch, bez logowania, tylko dane publiczne. Obliczenia w Pythonie.

## Ograniczenia (uczciwie)

- Profile IG/TikTok bez logowania nie pokazują postów ani liczb – **co konkretnie konta opublikowały w tygodniu 7–13.12 i z jakim wynikiem: BRAK**.
- Wyszukiwania „prawomarcina – grudzień 2026”, „policja – nowy film grudzień 2026”, „Straż Miejska Poznań – nagranie grudzień 2026” zwróciły wyłącznie materiały starsze (2022–styczeń 2026) – **nowych formatów tych kont z ostatniego tygodnia: BRAK potwierdzenia**.
- Ranking edukacyjny infludata – strona nie otwarta (wymagała zgody, której nie było) – aktualizacja ER @prawomarcina i @aleksandra_kornelia: BRAK (ostatnie dane 28.11 w `2026-12-03_tworcy_PL.md`).

## Sprawdzone konta i sygnały

| # | Konto / sygnał | Co sprawdzone | Źródło | Wniosek dla nas |
|---|---|---|---|---|
| 1 | **Top 20 TikTok – Poznań** (Modash, aktualizacja 6.12.2026) | Bez zmian względem 7.12: humor, cosplay, fryzjerstwo, kuchnia, Lech Poznań (310 tys., ER 12,59%). Mediana ER top 20 = 5,35% (policzone w kodzie); „historia artis” (edukacja) 0,2× mediany; DeeJayPallaside (urbex, nr 1) 0,94× mediany. **Brak konta o lokalnych newsach, służbach, prawie, mitach.** | [Modash – TikTok Poznań](https://www.modash.io/find-influencers/tiktok/poland/pozna%C5%84) | Nisza „Poznań + służby + fakty” nadal pusta. |
| 2 | **Policja Lubelska (@policjalubelska, TikTok)** – seria o przepisach drogowych | Zapowiedź serii miała ponad 200 tys. wyświetleń; 25-sekundowy odcinek „kiedy rowerzysta może jechać chodnikiem” – 3 wyjątki; komentarze zamieniły instrukcję w spór o bezpieczeństwo („wolę mandat”). Dane z 7.2022 – mechanizm, nie wynik z tego tygodnia. | [Auto Świat, 11.07.2022](https://www.auto-swiat.pl/wiadomosci/aktualnosci/policja-i-przepisy-rowerowe-podbijaja-tiktoka-nagranie-hitem-wideo/0rfy4x1) | Przepis, który „każdy zna źle”, + liczba wyjątków + spór o zasadę = komentarze. |
| 3 | **Straż Miejska Poznań vs radiowóz** (wątek z FB, epoznan.pl) | SM założyła blokadę na koło radiowozu źle zaparkowanego na ul. Wrzoska; reakcje: „Wreszcie sprawiedliwość”, część komentujących – „wojna służb”. Dane z 6.2022, bez liczb zasięgu. | [Auto Świat, 30.06.2022](https://www.auto-swiat.pl/wiadomosci/aktualnosci/zalozyli-blokade-na-kola-radiowozu-w-poznaniu-internauci-maja-ubaw/r0620mt) | Temat „ta sama miara dla munduru” w Poznaniu wywołuje reakcje bez ataku na osoby. |
| 4 | **„Doktor z TikToka”** (dr inż. Konrad Skotnicki, nauka) | Ponad 0,5 mln obserwujących, do 10 mln wyświetleń miesięcznie; zasada: złożony temat „prostym językiem”, film jako „iskra”, nie wykład. Długość, haczyki: BRAK. | [Forsal, 19.10.2025](https://forsal.pl/kraj/aktualnosci/artykuly/10498262,nauka-w-epoce-scrollowania-doktor-z-tiktoka-o-tym-jak-wychowywac.html) | Potwierdza kierunek „mało tekstu w rolce, reszta w opisie” (korekta Michała 23.11). |
| 5 | **Instagram – zasady dla treści AI (ogłoszone 2.12.2026)** | Realistyczne treści AI, które można pomylić z prawdziwym zdjęciem, muszą mieć ujawnienie; bez ujawnienia – brak rekomendacji dla nowych odbiorców i ograniczony zasięg; profile powtarzające to – tracą kwalifikację do rekomendacji. Etykiety same nie obniżają dystrybucji. Grafika wyraźnie stylizowana – bez wymogu. Data wejścia w życie: BRAK. Dotyczy też Facebooka (Strony). | [TechCrunch, 2.12.2026](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/); [Kontentino, tydz. 50](https://www.kontentino.com/pl/blog/social-media-bites-grudzien-2026-tydzien-50/) | Dotyczy naszych realistycznych ujęć z Higgsfield – patrz wniosek 1. |

## 3 wnioski do zastosowania u nas (w granicach CLAUDE.md)

1. **Ujawnienie AI przy publikacji, nie tylko napis na kadrze.** Każda rolka z realistycznym ujęciem Higgsfield/Canva: w `_opis.md` przypomnienie dla Michała „włącz oznaczenie treści AI w aplikacji IG przed publikacją” (nazwa przełącznika w polskiej wersji aplikacji – BRAK, Michał sprawdzi przy najbliższej rolce). Napis „Ilustracja – nie jest zdjęciem wydarzenia” zostaje. Ryzyko braku: utrata rekomendacji całego profilu – a > 90% wyświetleń to crosspost na FB. Wyraźnie graficzne tła (paleta marki) wymogu nie mają. **Odbiorca: zm-scenarzysta (szablon opisu), brand-director.**
2. **„Ta sama miara dla munduru” – Poznań.** Haczyk ≤ 7 słów: przepis obowiązujący obywatela zestawiony z tym, jak stosuje się go wobec służb w Poznaniu (np. mandaty/blokady dla pojazdów służbowych, dane SM/KWP przez wniosek o informację publiczną). Tylko liczby z dokumentu + 2 źródła, bez nazwisk funkcjonariuszy, bez „wojny służb”; pytanie końcowe o zasadę („Mundur powinien płacić jak każdy?”). Sprawa z 2022 – tylko jako tło w opisie, nie jako news. Pasuje do priorytetu „Poznań + służby” (4.12) i pustej niszy z tabeli, wiersz 1.
3. **„Przepis, który znasz źle – N wyjątków”.** Wzorzec z serii policji lubelskiej: jedna codzienna sytuacja (chodnik, kontrola, legitymowanie) → liczba wyjątków od klatki 0 („Chodnik? 3 wyjątki. Znasz jeden.”) → w rolce 7 s tylko liczba i nazwa wyjątków, pełny przepis z artykułem w opisie → pytanie o zasadę, nie o fakt. Zapowiedź następnego odcinka w `_relacja.jpg` (bez wezwań typu „wpisz A/B”).

## Czego unikamy

- Kopiowania tekstów, nagrań i zrzutów z kont policji, SM i twórców (pracujemy na przepisach i dokumentach).
- Podawania spraw z 2022 jako świeżych.

## Przekazanie

- **zm-scenarzysta:** wnioski 2 i 3 jako scenariusze po zwiadzie śledczym (dokument + 2 źródła); wniosek 1 – linijka w szablonie opisu.
- **brand-director:** wniosek 1 do standardu dostawy (`docs/agent/lekcje.md` / PROCEDURA_DOSTAWY – decyzja o wpisie).

## Decyzja Michała

- Czy dodajemy do każdej rolki z realistycznym ujęciem AI obowiązkowe ujawnienie AI w aplikacji IG (wniosek 1)?
- Seria „Poznań kłamał” z 7.12 – nadal czeka na decyzję.
