# Procedura dostawy z agentami – sesja główna (od 29.11.2026)

Polecenie Michała 28.11: „Zautomatyzuj wszystko, przejmij kontrolę przy użyciu agentów – pamiętaj o dziennikarstwie śledczym, ustalonych zasadach, grafice, ruchu i wykorzystaniu wszystkich narzędzi”.

Każde przypomnienie dostawy (6:30 → rolka 9:00, 10:30 → karuzela 13:00, 14:30 → rolka 18:00) wykonuje tę procedurę w całości, bez pytań do Michała. Hierarchia: CLAUDE.md → ten plik → skille `szkola-klamala-redakcja` / `szkola-klamala-sledczy` / `szkola-klamala-agent` → `docs/agent/lekcje.md` → kalendarz.

## 0. Start (każda dostawa)

1. `git pull` w `/home/claude/szko-a-klamala` (gdy brak klonu – `add_repo` + clone).
2. Środowisko: `bash scripts/instaluj.sh`, gdy brak czcionki Inter Display albo `import PIL, playwright, numpy` nie działa.
3. Przeczytaj `docs/agent/lekcje.md` i wpis dnia w `docs/agent/kalendarz.md`. Status „wysłane” → koniec bez wiadomości.

## 1. Zwiad – dziennikarz śledczy (agent `zm-zwiadowca-trendow`)

**Priorytet tematów (decyzja Michała 4.12):** najpierw Poznań i Wielkopolska, potem służby mundurowe (Policja, SM, PSP, wojsko/ŻW, SG, SW, SOP, ABW/CBA), dopiero potem reszta kraju – źródła i zasady w `.claude/agents/sledczy-pilne.md`, sekcja 0.

- `python3 VIRAL_REELS_FACTORY/narzedzia/pilne.py` + `sledczy.py --godziny 48 --top 15` → 3 kandydaci z pierwszych stron (TV, radio, agencje). Link od Michała ma pierwszeństwo.
- Odrzuć tematy zakazane i już opublikowane (`docs/opublikowane.md`), tematy rolek tego dnia (karuzela 13:00 musi być inna).
- Test kontrowersji z `lekcje.md` (min. 2 z 4). Policja: pon./śr./pt. 18:00; „Twoje prawa” poza policją: sob. 18:00.

## 2. Weryfikacja – niezależny sprawdzający

- Dokument pierwotny (komunikat prokuratury, ustawa w ISAP/Sejm, wyrok, raport NIK/RPO/GUS) + 2 niezależne redakcje.
- **Fact-check adwersaryjny robi osobny agent (`general-purpose`), który nie pisał scenariusza:** dostaje same twierdzenia z planszy i opisu, szuka źródeł i obala. Co nie przejdzie – znika z planszy.
- Granice z CLAUDE.md bez wyjątków: zarzut ≠ wina, „sprawa w toku – obowiązuje domniemanie niewinności”, policjanci bez nazwisk i wizerunków, riposta do decyzji i liczb, ta sama miara wobec każdej władzy.

## 3. Format i scenariusz (agenci `brand-director` → `zm-scenarzysta`)

- `brand-director`: format z `BRAND_GROWTH/CONTENT/FORMAT_LIBRARY.md`, ocena różnorodności ≥ 7/10, wpis w `CONTENT_CALENDAR.md`.
- `zm-scenarzysta`: spec `petla7.py` – haczyk ≤ 7 słów (znany podmiot + liczba/zaprzeczenie + otwarta pętla), riposta, 1 akapit z liczbami, „Co robisz / Sprawdź sam”, pasek ≤ 40 znaków, stopka ze źródłami; pełny kontekst, stanowisko drugiej strony i źródła w opisie IG.

## 4. Grafika i ruch – wszystkie narzędzia (agenci `zm-grafik` → `zm-montazysta`)

- Tło ruchome: **weekend** – Higgsfield wg `docs/higgsfield-procedura.md` (stała zgoda z 18.11, limit 8 kr./rolkę, bez ludzi/tekstu/logo, rejestr, etykieta AI, stan kredytów w wiadomości); **dni robocze** – Canva `generate-image` 9:16 w palecie marki (zoompan) + magazyn `zrodla/ai_higgsfield/REJESTR.md` + zdjęcia CC (`zdjecia.py`).
- Każde ujęcie AI obejrzane na klatce przed użyciem.
- Render: `python3 VIRAL_REELS_FACTORY/narzedzia/petla7.py <spec> --data RRRR-MM-DD --pora 0900|1800 --opis <opis.md>` – kinetyczna typografia, marker, puls, wolny pasek, pętla bez szwu.
- Kontrola: `ffprobe` = 7,0 s, arkusz klatek z WIDEO (łamanie słów, liczby, zasłonięcia, strefy bezpieczne), szew pętli. Błąd → poprawka i ponowny render.
- **Vox Explainer w każdej rolce i karuzeli (decyzja Michała 28.11: „Wykorzystuj go do tworzenia rolek”):** przed scenariuszem i grafiką przeczytaj z `.claude/skills/vox-explainer/references/`: `plain-sight-script.md` (najpierw rozpoznanie „to widzisz codziennie”, potem zapłata – mechanizm i przyczyna), `vox-collage-layout.md` (kolaż: wycinki, dokument, liczba jako warstwy), `vox-text-overlays.md` (podświetlenia markerem, podkreślenia, etykiety), `vox-collage-motion.md` i `motion-continuity.md` (ruch kolażu, ciągłość prędkości – w pętli 7 s szczególnie szew koniec → początek). Stosuj tę gramatykę w specu `petla7.py` (tło, dokument, marker, pasek) i w slajdach karuzeli. Format zostaje: pętla 7 s 9:16 i paleta marki; bez logo Vox. Pełny film 60–90 s w HyperFrames – tylko gdy sesja ma dostęp do npm (`npx hyperframes`) i Michał zamówi dłuższą wersję.
- **Bang Motion w każdej rolce (decyzja Michała 28.11 – pełne możliwości):** przed renderem przeczytaj `.claude/skills/bang-motion/SKILL.md` i `references/techniques.md` + `anti-ppt.md` (dla rolek śledczych i PILNE także `explainer.md` i starter `assets/starter-explainer-jurnalisme.html`). Ruch, kinetyczna typografia i przejścia budujesz wg tych zasad – albo w `petla7.py`, albo jako warstwę HTML + GSAP (lokalny `vendor/gsap.min.js`, fonty marki z dysku) eksportowaną klatka po klatce Playwrightem do 7 s pętli 9:16 4K. Test anty-PPT musi przejść przed wysyłką.
- Karuzela 13:00: `zm-karuzele` – 4 slajdy 9:16 (haczyk → fakt z dokumentu → zwrot → pytanie o ocenę).

## 5. Akceptacja (agenci `zm-straznik-marki` → `zm-biurko-akceptacji`)

Zgodność z CLAUDE.md, typografia (półpauzy, „cudzysłowy”), dopiski prawne, produkt TikTok Shop z listy (albo brak koszyka), pytanie do dyskusji (`zm-pytanie-dyskusji`).

## 6. Wysyłka do Michała

- Rolka: 5 plików, **każdy osobnym `SendUserFile`** (`_INSTAGRAM.mp4`, `_TIKTOK.mp4`, `_okladka.jpg`, `_relacja.jpg`, `_opis.md`); karuzela: `_TIKTOK_01..04.jpg` + `_opis.md`.
- Terminy: 9:00 → do 8:00, 13:00 → do 12:00, 18:00 → do 17:00.
- Wiadomość: krótko, bez raportów pośrednich; najwyżej 3 linie „Zespół:”; stan kredytów Higgsfield, gdy użyty.

## 7. Zapis

Kalendarz „wysłane” (z nagłówkiem-źródłem), `docs/opublikowane.md`, 1–3 wnioski w `lekcje.md`, commit i push na `claude/szkola-klamala-iug9g0`.

## 8. Zespół

Po dostawie – agenci wg `docs/zespol/HARMONOGRAM.md` (pora, dzień tygodnia, 1. dzień miesiąca, wyzwalacze REKORD / sponsor / hejt).

## Czego nie robimy

Nie publikujemy, nie komentujemy, nie wysyłamy maili ani DM, nie płacimy (poza stałą zgodą na kredyty Higgsfield w weekendy), Composio tylko odczyt, bez nowych zadań cyklicznych.

## Agent śledczy PILNE (decyzja Michała 28.11: „Uruchom osobnego agenta śledczego, który będzie weryfikował newsy i na ich podstawie tworzył rolki z napisem PILNE”)

- Agent: `.claude/agents/sledczy-pilne.md` (skan → werdykt → weryfikacja adwersaryjna → rolka 7 s z `"tag": "PILNE"`). Sesja główna wysyła jego 5 plików do Michała od razu (każdy osobnym `SendUserFile`) i robi push.
- **Skany PILNE:** 8:30, 12:30, 16:30, 19:00, 21:30 (między dostawami; dostawy 6:30/10:30/14:30 i tak zaczynają od skanu). Każdy skan na końcu ustawia `send_later` na następną porę z tej listy (po 21:30 → 8:30 następnego dnia). **Każda dostawa w kroku 0 sprawdza `list_triggers`, czy następny skan PILNE jest zaplanowany – jeśli nie, ustawia go.**
- Brak alarmu → bez wiadomości do Michała (tylko wpis w `pilne_log.md`).
- W sesji w chmurze RSS z powłoki bywa zablokowany (URLError, 28.11) – agent skanuje wtedy przez WebSearch/WebFetch.
- Stałe czuwanie co 15 min nie działa (proces w tle zatrzymuje się kilka minut po odpowiedzi) – stąd skany o stałych porach.
