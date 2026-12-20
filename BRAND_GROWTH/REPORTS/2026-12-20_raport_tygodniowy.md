# Raport tygodniowy marki – 14–20.12.2026 (łącznie z „/zespol tydzien”)

Przygotował: Brand Growth Director (subagent sesji głównej), niedz. 20.12.2026. Bez WebFetch i WebSearch – tylko pliki repo.

**Skąd dane:**
- Dostawy: `docs/agent/kalendarz.md`, `docs/opublikowane.md` (wpisy 14–20.12), spece `publikacje/2026-12-14…20/`.
- Instagram (tylko IG, Composio, odczyt): `docs/zespol/petla/2026-12-14`, `12-17`, `12-18`, `12-19_wyniki.md`, audyt `docs/zespol/ig-agent/2026-12-16_audyt_ig.md`. Przeglądu 20.12 nie ma w repo.
- Siatka profilu IG (IG + crosspost FB): jedyny zrzut tygodnia – 17.12 9:29, liczby przepisane w `docs/agent/lekcje.md` (wpis 17.12). Rolek z 17–20.12 na siatce jeszcze nie widzieliśmy.
- TikTok: brak eksportu (kolejny tydzień).
- Liczby policzone w kodzie (Python, `statistics`).

## 1. Co wyszło w tygodniu

### Sloty i dostawy

| | Plan | Dostarczone | Przepadło |
|---|---|---|---|
| Rolki 9:00/18:00 | 14 | **10** | 14.12 18:00 (POLICJA #22 z pon.), 15.12 9:00 i 18:00, 16.12 9:00 – przestój sesji 14.12 ok. 15:30 → 16.12 14:30 |
| Karuzele TikTok 13:00 | 7 | **5** | 15.12, 16.12 (ten sam przestój) |
| PILNE/NEWS poza slotami | – | **3** | – |

Spóźnienia: karuzela 18.12 (ok. 12:45, przestój serwera), rolka 19.12 9:00 (ok. 8:40 – agent czekał na zgodę na WebFetch; lekcja 19.12).

### Rolki (13 materiałów wideo)

| Data | Etykieta | Hook: kontekst / wciągnięcie / ZWROT | Filar | Format* |
|---|---|---|---|---|
| pon. 14.12 9:00 | MIT Z LEKCJI | Konstytucja majowa „pierwsza”. / Szkoła pominęła Korsykę. / Korsyka miała swoją 36 lat wcześniej. | 1 | MYTH |
| pon. 14.12 ok. 12:30 | PILNE | Żabka i Dino z zarzutami. / Za promocje. / Ile kosztuje jedna sztuka? | 2 | NEWS |
| śr. 16.12 18:00 | POLICJA #22 | Policja Cię wytrzeźwi. / Rachunek przyjdzie pocztą. / Wystarczy „zgorszenie”. | 3 | POV |
| czw. 17.12 9:00 | NEWS (Wielkopolska) | Urząd Marszałkowski szkolił. / Kontrola: szkolenie było dodatkiem. / Reszta? Występy i upominki. | 2 | NEWS |
| czw. 17.12 18:00 | TWOJE PRAWA | Straż Miejska przeszuka Ci torbę. / Legalnie. / Wystarczy „uzasadnione podejrzenie”. | 3 | MYTH |
| czw. 17.12 ok. 21:30 | PILNE | Z zarzutami korupcyjnymi – / może wejść do Sejmu. / A proces? Sejm może go zawiesić. | 2 | NEWS |
| pt. 18.12 9:00 | NEWS · TWOJE MIASTO | Mieszkasz w Poznaniu? / W budżecie 2027 brakuje miliarda. / Ok. 2000 zł na głowę. | 2 | NEWS |
| pt. 18.12 ok. 16:30 | NEWS | Odpady niebezpieczne w Rudzie Śląskiej – / wiceprezydent w areszcie. / Zarzut: za to, czego nie zrobił. | 2 | NEWS |
| pt. 18.12 18:00 | POLICJA #23 | Zatrzymała Cię policja? / Możesz żądać rozmowy z adwokatem. / Wyjątkowo policjant może przy niej być. | 3 | POV |
| sob. 19.12 9:00 | NEWS | Płacisz za prąd w Tauronie? / Twoje dane mogły trafić do hakerów. / Spółka radzi: zastrzeż PESEL. | 2 | NEWS |
| sob. 19.12 18:00 | TWOJE PRAWA | Paczka z prezentem nie doszła? / Nie dzwoń do kuriera. / Odpowiada sklep – aż do odbioru. | 3 | POV |
| nd. 20.12 9:00 | TWOJE PRAWA | Zatrzymała Cię policja niesłusznie? / Państwo musi Ci zapłacić. / Masz na to tylko rok. | 3 | POV |
| nd. 20.12 18:00 | TWOJE PRAWA | Przyjąłeś mandat od policji? / Myślisz, że sprawa zamknięta. / Sąd może go uchylić. | 3 | MYTH |

\* Kody z `FORMAT_LIBRARY.md` przypisane wstecz – kart rolki przed renderem znów nie było (pkt 2).

### Karuzele TikTok 13:00 (5)
ROADPOL – trzeźwość (14.12), UOKiK – greenwashing paczkomatów 62,8 mln zł (17.12), radny z firmą traci mandat (18.12), Dino – strajk przed świętami (19.12), drugie MBA wiceminister za 36,2 tys. zł (20.12). Wszystkie z przeglądu kontrowersji – zgodnie z decyzją 25.11.

### Jakość redakcyjna – co się udało, co nie
- **Hook w 3 krokach (od 18.12): 7 z 7 rolek ma nazwane trzy części.** Limit słów (policzone w kodzie): kontekst + wciągnięcie ≤ 10 – spełnione w 6 z 7 (Tauron 11); zwrot ≤ 6 – 7 z 7.
- Sprawy bez wyroku (PILNE mandat, Ruda Śląska, UMWW) – w specach dopisek „Sprawa w toku – obowiązuje domniemanie niewinności”, bez nazwisk. Uwaga do PILNE 17.12: „b. przewodniczący RM Częstochowy” praktycznie identyfikuje osobę mimo braku nazwiska – dopuszczalne przy zarzutach prokuratury, ale riposta musi zostać przy decyzji i przepisie (art. 105 ust. 3 Konstytucji), nie przy osobie. Tak jest w specu.
- **Błąd POLICJI #19 (7.12)** wykryty 18.12 (przeoczony wyrok SN). Lekcja zapisana; w repo nie widzę potwierdzenia, że sprostowanie trafiło do opisu i przypiętego komentarza na IG/FB – pytanie 3.
- 19.12 18:00 (paczka) – przepis sparafrazowany bez dostępu do treści; brzmienie art. 548 § 3 k.c. miał sprawdzić Michał przed publikacją. Brak potwierdzenia w repo.

## 2. Różnorodność formatów i filarów vs zasady – ocena 4/10

| Zasada | Stan tygodnia | Wynik |
|---|---|---|
| Min. 6 formatów tygodniowo | **3** (NEWS 6, POV 4, MYTH 3) | NIE (poprzedni tydzień: 4) |
| Żaden format > 2 razy z rzędu | NEWS ×3: PILNE mandat → budżet Poznania → Ruda Śląska (17–18.12) | NIE |
| Filar 1 „szkoła kłamała” min. 3× | **1×** (Konstytucja, 14.12) | NIE |
| Maks. 2 rolki z rzędu z filarów 2+3 | **12 z rzędu** (od PILNE Żabka 14.12 do końca tygodnia) | NIE |
| Policja pon./śr./pt. 18:00 | #22 (śr.), #23 (pt.); pon. przepadł | 2 z 3 |
| „Twoje prawa” poza policją, sob. 18:00 | paczka (sob.) + SM (czw.) | TAK |
| Karta rolki + ocena ≥ 7 w `CONTENT_CALENDAR.md` | brak – ostatni wpis to rekonstrukcja z 6.12 | NIE (5. tydzień) |
| Rotacja układów pętli | jeden układ `petla7` we wszystkich rolkach | NIE (czeka od 29.11) |

Obserwacja ważniejsza niż sama liczba formatów: **w niedzielę 20.12 obie rolki slotowe dotyczyły policji** (odszkodowanie za zatrzymanie, uchylenie mandatu), choć niedziela nie jest dniem serii. Licząc tematycznie, policja była w tym tygodniu w 4 z 10 slotów, a z karuzelą ROADPOL – w 5. To zgodne z tym, czego chce widz FB (pkt 3), ale zjada rotację i filar 1.

**Ocena składowa:** temat 6, kompozycja 3, schemat narracji 4 (hook 3-krokowy ujednolicił schemat – dobrze dla jakości, źle dla różnorodności), hook 6, nowość 3, doświadczenie 3 → **4,17 ≈ 4/10** (poprzedni tydzień 4/10).

**Rekomendacja:** nie gonić formatów kosztem tematów, które działają na FB, tylko zmieniać **kompozycję w obrębie tych samych tematów**: ten sam temat policyjny raz jako POV, raz jako BA („było/jest”), raz jako QUESTION (dwie strony), raz jako TOP („3 rzeczy, które musi zrobić policjant…”). To podnosi ocenę bez odchodzenia od widowni.

## 3. Wnioski z wyników

### 3.1 Najpierw metoda – API IG nie widzi Facebooka
Siatka profilu (IG + FB) a API (tylko IG) dla rolek, które mamy w obu źródłach (siatka 17.12 9:29; API z 16–17.12):

| Rolka | Siatka IG+FB | API (tylko IG) | API jako % siatki | Siatka / mediana siatki* |
|---|---|---|---|---|
| POLICJA #22 – izba wytrzeźwień (16.12, po ok. 16 h) | **9 573** | 144 | 1,5% | **3,62×** |
| Stan wojenny – dekrety wstecz (13.12) | 4 218 | 153 | 3,6% | 1,60× |
| NFZ/DPS – recepty (13.12) | 2 644 | 131 | 5,0% | 1,00× |
| PILNE Żabka i Dino (14.12) | 2 121 | 27 | 1,3% | 0,80× |
| Konstytucja 3 maja – mit z lekcji (14.12) | 1 307 | **1** | 0,08% | 0,49× |

\* Mediana z 5 rolek tej tabeli = 2 644 (nie z pełnych 14 dni – siatki z 14 dni nie mamy). Przypięte hity (art. 246, korek za torami, przeszukanie: 83–97 tys.) są starsze i poza medianą.

Wnioski:
1. **API pokazuje 0,1–5% prawdziwego wyniku.** Każdy wniosek typu „niski zasięg” z samego API (audyt 16.12, przeglądy pętli) dotyczy wyłącznie młodej widowni IG. Konto ma 336,7 tys. wyświetleń w 30 dni (siatka 17.12).
2. **Konstytucja 3 maja nie była „wstrzymana”** – na IG 1 wyświetlenie, ale z FB 1 307. To IG jej nie rozdał, FB tak. Hipoteza „blokada rolki” (przegląd 17.12) przestaje być pilna.
3. **POLICJA #22 to najlepszy start tygodnia:** 9 573 w ok. 16 h. Wspólny mianownik z hitami: konkretna sytuacja widza + przepis dosłownie + osobista stawka („rachunek pocztą”).
4. **Mit z lekcji jest najsłabszy także na FB** (1 307, 0,49× mediany tabeli). Stan wojenny (historia + dzisiejsze prawa obywatela) – 4 218. To argument za mitem historycznym z kątem „co to znaczy dla Ciebie dziś”, nie za mitem czysto szkolnym.
5. **Retencja na IG nie przewiduje wyniku FB:** Żabka i Dino miały najlepszą retencję na IG (9,0 s, 57,9% pominięć), a na siatce 0,80× mediany; #23 ma na IG 75,6% pominięć, a wg sesji głównej dyskusję na FB. Pominięcia z API mówią o IG, nie o widzu docelowym.

### 3.2 Rolki 17–20.12 – czego nie wiemy
- Na siatce jeszcze ich nie było. W API (19.12): UMWW 50, rolka bez opisu poza siatką 44 (17.12 9:24 – prawdopodobny duplikat UMWW), budżet Poznania 17, POLICJA #23 56. To liczby tylko IG – **bez oceny zasięgu**.
- **W API IG nie ma: Straż Miejska (17.12 18:00), PILNE mandat (17.12 21:30), NEWS Ruda Śląska (18.12)** – dwa odczyty z rzędu. Tauron, paczka i obie rolki z 20.12 jeszcze nie były mierzone.
- Interakcje na IG: 0 udostępnień i 0 zapisów – dziesiąty przegląd z rzędu, ale to tylko IG. Prawdziwą miarę nr 1 (udostępnienia + zapisy) da wyłącznie „Statystyki rolki” z częścią FB.

### 3.3 Co z tego wynika na kolejny tydzień
- Oceniamy rolki z **siatki profilu**, nie z API (reguła 17.12 – potwierdzona). Bez cotygodniowego zrzutu nie da się wskazać zwycięzcy ani REKORDU.
- Tematy i ton pod widza FB: państwo, policja, prawo, Poznań, pamięć PRL. Filar 1 – w wersji „historia/szkoła + Twoje prawa dziś”.

## 4. Plan tygodnia 21–27.12

Zasady planu: gorący temat z `sledczy.py`/`pilne.py` i link Michała mają pierwszeństwo; każdy temat poniżej przechodzi pełną procedurę (dokument pierwotny + 2 niezależne źródła, fact-check osobnym agentem). Większość pozycji pochodzi z `docs/zespol/promocja/2026-12-19_akcje.md` – tam źródła i statusy. **Nic z tego nie jest jeszcze zweryfikowane** – fakty w hookach to hipotezy do sprawdzenia.

### Część stała (21–23.12 i 26–27.12)

| Dzień / slot | Temat | Filar | Format | Hook (kontekst / wciągnięcie / ZWROT) – do weryfikacji |
|---|---|---|---|---|
| pon. 21.12 9:00 | Przesilenie: najkrótszy dzień ≠ najwcześniejszy zachód słońca | 1 | SVR | „Dziś najkrótszy dzień roku. / Najwcześniej słońce zaszło już wcześniej. / Najciemniejszy poranek – dopiero w styczniu.” Daty dla Poznania policzyć w kodzie z efemeryd; źródło astronomiczne + 2. |
| pon. 21.12 13:00 | Karuzela – kontrowersja z przeglądu TV/radio | 2 | – | z `pilne.py`/`sledczy.py` |
| pon. 21.12 18:00 | POLICJA #24 – Wigilia wolna, nie dla munduru | 3 | EXPLAINER | z akcji #1 (Dz.U. 2024 poz. 1965); rekompensata – artykuł do znalezienia, bez kwot przed potwierdzeniem |
| wt. 22.12 9:00 | OD 1 STYCZNIA #1 – abonament RTV | 4 | BA | z akcji #2 (stawki BYŁO/JEST); kara i „5 lat wstecz” – do sprawdzenia |
| wt. 22.12 13:00 | Karuzela – IKE: limit roczny nie przechodzi na kolejny rok | 4 | – | `docs/pomysly-tematow.md` F2; limit 2026 do potwierdzenia w obwieszczeniu; tylko mechanizm, „To nie jest porada inwestycyjna” |
| wt. 22.12 18:00 | Poznań/służby z `sledczy.py`; gdy nic nie przejdzie – QUESTION (spór o zasadę) | 2 | NEWS lub QUESTION | – |
| śr. 23.12 9:00 | Zimą Ziemia jest najbliżej Słońca (perihelium na początku stycznia) | 1 | MYTH | „Zimno, bo Ziemia jest dalej od Słońca? / Za kilka dni będzie najbliżej. / Winne jest nachylenie osi.” Źródło: NASA/obserwatorium + 2. |
| śr. 23.12 13:00 | Karuzela – płaca minimalna 2027, netto | 4 | – | z akcji #3; netto policzyć w kodzie |
| śr. 23.12 18:00 | POLICJA #25 – nakaz opuszczenia mieszkania | 3 | POV | z akcji #4 (art. 15aa i n. ustawy o Policji – do sprawdzenia w całości, bez drastycznych opisów) |
| sob. 26.12 9:00 | wariantowo (patrz niżej) | – | – | – |
| sob. 26.12 13:00 | Karuzela – 27 grudnia: święto państwowe bez dnia wolnego | 1/2 | – | z akcji #5 |
| sob. 26.12 18:00 | TWOJE PRAWA – nietrafiony prezent ze sklepu stacjonarnego | 3 | MYTH | z akcji #6 (art. 27 u.p.k. – do odczytu) |
| nd. 27.12 9:00 | 108. rocznica Powstania Wielkopolskiego (mit z lekcji, Poznań) | 1 | DARK | z akcji #7; zwrot „bez pomocy z Warszawy” – nie używać bez źródła historycznego |
| nd. 27.12 13:00 | Karuzela – z przeglądu | 2 | – | – |
| nd. 27.12 18:00 | TOP – „3 rzeczy, które policjant musi zrobić przy kontroli” (zebranie hitów #20–#23 w nowej kompozycji) | 3 | TOP | tylko fakty już zweryfikowane w rolkach #20–#23; przed renderem sprawdzić, czy przepisy się nie zmieniły |

W tej części: **filar 1 – 3× (21, 23, 27.12)**, formaty SVR, EXPLAINER, BA, NEWS/QUESTION, MYTH, POV, DARK, TOP = **8**, żaden 2× z rzędu, filary 2+3 maks. 2 z rzędu. Policja pon./śr.; piątek 25.12 – wg wariantu.

### 24–26.12 – decyzja Michała otwarta (trzy warianty)

| | A. Przerwa świąteczna | B. „Święta bez ściemy” – 1–2 materiały dziennie (rekomendacja zespołu) | C. Zwykłe sloty |
|---|---|---|---|
| czw. 24.12 | nic; relacja z życzeniami bez tematu religijnego (opcjonalnie) | 9:00 S1 karp – prawo o zwierzętach (tylko z sygnaturą SN albo stanowiskiem Inspekcji Weterynaryjnej); 18:00 S3 białe święta w Poznaniu (tylko z danymi IMGW policzonymi w kodzie) | 9:00 / 13:00 / 18:00 jak zwykle |
| pt. 25.12 | nic | 9:00 S4 „wino do kolacji, rano za kółko” (art. 87 k.w., 178a k.k.; bez tempa spalania alkoholu); 18:00 – brak | 3 sloty; policja 18:00 |
| sob. 26.12 9:00 | nic (wracamy od 13:00) | S2 Wigilia w pracy – wersja „po fakcie”: co należy się za pracę 24.12 | slot z `sledczy.py` |
| Plusy | odpoczynek; zero ryzyka wpadki w okresie, gdy redakcje i urzędy pracują słabo (trudniej o 2 źródła i komunikat pierwotny) | ciągłość publikacji (po przestojach 8–9.12 i 14–16.12 zasięg IG spadał), tematy praktyczne na dokładnie ten dzień, ruch w święta na FB jest | pełna ciągłość |
| Minusy | 2,5 dnia bez publikacji – w historii konta przerwy szły w parze ze spadkiem dystrybucji (hipoteza, niepotwierdzona) | wymaga fact-checku przed 23.12 wieczorem; S1 i S3 odpadają bez źródeł | najwięcej pracy przy najmniejszej pewności źródeł; tematy „newsowe” w Wigilię zwykle słabe |

**Moja rekomendacja: B w wersji okrojonej** – przygotować S4 i S2 do 23.12 (najprostsze źródłowo), S1 i S3 tylko jeśli dane znajdą się do 22.12; zrezygnować z karuzel 13:00 w dniach 24–25.12. Przypomnienia dostaw na 24–25.12 są już ustawione warunkowo (kalendarz, wpis 19.12 14:30) – po decyzji Michała sesja główna je zostawia albo pomija.

## 5. Zespół – tydzień (wg `docs/zespol/HARMONOGRAM.md`)

| Dział / zadanie z harmonogramu | Termin | Stan w tygodniu | Uwagi |
|---|---|---|---|
| The loop – `zm-analityk-postow` (codz. 6:30) | 7 dni | **4 z 7** (14, 17, 18, 19.12); brak 15–16.12 (przestój) i 20.12 | od 18.12 przeglądy poprawnie opisane jako „tylko IG”; `facebook_views` w API – błąd 400 |
| Community – `zm-odpowiedzi-komentarze` (codz. 10:30) | 7 dni | odpowiedzi 14, 17.12 + pytania do przypięcia 17, 18.12 | na IG 0 komentarzy – dział widzi tylko IG; komentarze z FB poza zasięgiem narzędzi |
| `zm-pytanie-dyskusji` + `zm-przypominacz` (codz. 14:30) | 7 dni | pytania w opisach rolek; CRM sponsorów pusty | brak leadów |
| Research – `zm-obserwator-konkurencji` (pon.) | 14.12 | zrobione | nisza „Poznań + służby + fakty” nadal pusta (Modash) |
| `zm-profil-i-wyszukiwanie` (śr.) | 16.12 | w ramach audytu IG 16.12 | wnioski o „niskim zasięgu” z audytu nieaktualne po 17.12 |
| `zm-wspolprace-tworcy` (pt.) | 18.12 | zrobione – 5 propozycji (Prawo Drogowe, Klinika Prawa UAM, karnisci.pl, Court Watch, Sierżant Bagieta) | czeka na decyzję razem z listami z 27.11 i 11.12; nic nie wysłano |
| `zm-kampanie-i-akcje` (sob.) | 19.12 | zrobione – plan 20.12–2.01 | podstawa pkt 4; źródła tylko z tytułów wyszukiwania – wszystko do fact-checku |
| `/zespol tydzien` + `zm-reklama-platna` (nd.) | 20.12 | ten raport + pkt 6 | – |
| Wyzwalacz REKORD | – | **nieoceniony** – brak siatki dla 17–20.12 | – |
| Wyzwalacz hejt/zarzut błędu | – | błąd #19 wykryty wewnętrznie 18.12 | sprostowanie – do potwierdzenia (pytanie 3) |

Największy problem działu „The loop”: mierzy kanał, który daje kilka procent wyświetleń. Dopóki nie ma cotygodniowego zrzutu siatki i „Statystyk rolki” z FB, pętla poprawia rolki pod młodą widownię IG, a nie pod widza docelowego.

## 6. Reklama płatna

**Próg zwycięzcy (HARMONOGRAM):** ≥ 5× mediana wyświetleń z 14 dni.
- Na danych z siatki (jedyne miarodajne) mediana z dostępnych 5 rolek = 2 644 → próg 13 220. **POLICJA #22: 9 573 po ok. 16 h = 3,62× – progu nie przebiła** (stan z 17.12 9:29; dziś liczba jest na pewno wyższa, ale jej nie znamy).
- Na danych z API IG – żadna rolka nie zbliża się do progu (najlepsza #22: 144 przy medianie 56–75).
- Rolki 17–20.12 – nieocenione (brak siatki).

**Wniosek: formalnie zwycięzcy nie ma.** Najmocniejszy kandydat: **POLICJA #22** – najszybszy start tygodnia, temat ponadczasowy, przepis z dokumentu pierwotnego, bez osób i nazwisk. Jeśli zrzut siatki z 20.12 pokaże ≥ 13 220, szkic poniżej staje się propozycją.

**Szkic promocji (do decyzji Michała – nic nie uruchamiam, nic nie wydaję):**
- **Gdzie:** „Promuj” w aplikacji IG z emisją także na Facebooku (tam jest widz tej rolki). TikTok Promote – dopiero gdy eksport z TikTok Studio pokaże wynik tej rolki.
- **Cel:** wizyty w profilu / nowi obserwujący, nie same wyświetlenia. Miara: koszt jednego obserwującego.
- **Odbiorcy:** dorośli 30+, Polska (wariant: Wielkopolska). Bez kierowania wg cech wrażliwych.
- **Kwota orientacyjna:** test ok. 60–90 zł (np. 20–30 zł dziennie przez 3 dni – skala z `docs/zespol/promocja/2026-11_strategia.md`; przykład, nie rekomendacja). Stop po 1. dniu bez nowych obserwujących.
- **Warunek merytoryczny:** opłata maks. 469,90 zł pochodzi z obwieszczenia MZ na 2026 (M.P. 2026 poz. 167). **Promocja musi skończyć się do 31.12** albo przed przedłużeniem trzeba sprawdzić obwieszczenie na 2027 – inaczej płacimy za rozpowszechnianie liczby, która może być już nieaktualna.
- **Oznaczenia:** przed startem sprawdzić skillem `compliance-check` wymogi dla promocji własnej treści (bez koszyka i bez marki partnera – etykieta „Reklama – <marka>” z CLAUDE.md dotyczy koszyka).
- Budżet, wybór filmu i uruchomienie – wyłącznie Michał.

## 7. Pytania do Michała

1. **Zrzuty (najważniejsze):** proszę o zrzut **siatki profilu IG** (liczby IG + FB) dziś lub jutro rano oraz „Statystyki rolki” z częścią **Facebook** dla: POLICJA #22, POLICJA #23, budżet Poznania, Straż Miejska, obie rolki z 20.12. Jeśli możesz – eksport z TikTok Studio za 7 dni. Bez tego nie ocenimy zwycięzcy ani promocji.
2. **Święta 24–26.12:** wariant A (przerwa), B („Święta bez ściemy”, 1–2 materiały dziennie – rekomendacja w wersji okrojonej: S4 + S2, S1 i S3 tylko ze źródłami) czy C (zwykłe sloty)? Do tego: czy piątek 25.12 18:00 ma odcinek policyjny (rekomendacja: nie)?
3. **Porządek publikacji:** czy Straż Miejska (17.12), PILNE mandat (17.12) i NEWS Ruda Śląska (18.12) wyszły – na IG/FB czy tylko na TikToku? Czy sprostowanie do POLICJI #19 (wyrok SN) jest już w opisie i przypiętym komentarzu? Czy rolka bez opisu z 17.12 9:24 to duplikat UMWW do usunięcia?

Proponowana lekcja tygodnia (do wpisu przez sesję główną w `docs/agent/lekcje.md`): „14–20.12: API IG = 0,1–5% wyniku z siatki (Konstytucja 1 vs 1 307, #22 144 vs 9 573). Hook 3-krokowy wdrożony 7/7, ale 3 formaty i 12 rolek z rzędu z filarów 2+3 – różnicować kompozycją w obrębie tematów policja/prawo, nie odchodzić od nich.”
