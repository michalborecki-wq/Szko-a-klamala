# Audyt viralowy – rolki-pętle 7 s na IG, czw. 3.12.2026

Prośba Michała (3.12): „Zweryfikuj rolki pod kątem viralu – mają być mocne, chwytliwe, przykuwające wzrok, żeby widz wracał”.

**Źródło:** Composio, tylko odczyt – `INSTAGRAM_GET_IG_USER_MEDIA` z `insights.metric(views, reach, saved, shares, likes, comments, ig_reels_avg_watch_time, reels_skip_rate)` + `INSTAGRAM_GET_IG_MEDIA` (opisy do dopasowania), stan 3.12 ok. 19:00. Godziny Europe/Warsaw. Haczyki, tagi, serie i tła z `publikacje/*/*/spec.json`; dopasowanie po godzinie i opisie (dzienne raporty `docs/zespol/petla/2026-11-26…12-01_wyniki.md`). Wszystkie liczby policzone w kodzie.

**Zakres:** 26 rolek od 16.11 – pętle 7 s od 22.11 wieczorem (wzór „przeszukanie” 19:48 i PILNE „rakiety” 22:41 to już format pętli, więc liczę je do okresu pętli) do 3.12; porównanie: 14 rolek 20+ s z 16–22.11 (do 18:13).

**Ograniczenia (czytać przed wnioskami):**
- API IG nie podaje wyświetleń z Facebooka (crosspost > 90% ruchu) – to ranking jakości **na IG**, nie zasięgu całkowitego. Przykład: „przeszukanie” ma w API 191 wyświetleń, a Michał podał ok. 90 tys. (23.11, łącznie z FB).
- Próba mała (19 rolek z zasięgiem ≥ 20), 8 interakcji łącznie – wzorce to sygnały, nie dowody.
- TikTok: **BRAK** – Composio nie loguje TikToka (błąd `client_key`); tylko zrzuty/eksport Michała.
- Poza rankingiem (za mały zasięg lub brak opisu): Kopernik 1.12 (zasięg 3, 100% pominięć), Policja #16 alkomat 2.12 (zasięg 9, 12,7 s, 57,1%), Gwiazda Polarna 3.12 (godzina po publikacji, 0), 2 rolki **bez opisu** (29.11 08:30 – prawdopodobny duplikat dotacji UE; 3.12 12:12 – BRAK opisu). Na IG brak rolek: 1 km/h (26.11), Policja #15 i granatnik (30.11).

**Miary:** views/reach = proxy powtórnych obejrzeń; pętle = śr. czas ÷ 7 s; ER = (polubienia + komentarze + udostępnienia + zapisy) / zasięg. **Wynik** = średnia z miejsc w trzech rankingach (pominięcia rosnąco, śr. czas malejąco, views/reach malejąco) – im niższy, tym lepiej.

## Ranking pętli 7 s (zasięg ≥ 20)

| # | Data | Haczyk | Typ | Wyśw. | Zasięg | views/reach | śr. czas | pętle (÷7 s) | pominięcia | interakcje (ER %) | wynik |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 25,11 06:56 | Broń w domu. / Badanie raz w życiu. ([link](https://www.instagram.com/reel/DgJ1A-DChWS/)) | NEWS/władza | 161 | 111 | 1,45 | 5,0 s | 0,71 | 65,8% | 0 (0,0) | 2,33 |
| 2 | 22,11 19:48 | Policja przeszuka Ci mieszkanie / bez sądu. ([link](https://www.instagram.com/reel/DgDe7KliyFT/)) | policja | 191 | 116 | 1,65 | 8,0 s | 1,15 | 69,2% | 0 (0,0) | 3,00 |
| 3 | 23,11 19:57 | Policja Cię nagrywa. / Ty ją też możesz. ([link](https://www.instagram.com/reel/DgGE1zGiY1S/)) | policja | 230 | 163 | 1,41 | 4,8 s | 0,68 | 66,1% | 0 (0,0) | 3,33 |
| 4 | 26,11 09:15 | Zmowa na gazomierzach. / Mogłeś dopłacać. ([link](https://www.instagram.com/reel/DgMptSFijyD/)) | NEWS/pieniądze | 139 | 103 | 1,35 | 4,5 s | 0,65 | 66,7% | 0 (0,0) | 5,33 |
| 5 | 22,11 22:41 | MON: dron. / Prokuratura: rakieta. ([link](https://www.instagram.com/reel/DgDypBpiPhG/)) | PILNE/bezpieczeństwo | 180 | 136 | 1,32 | 4,5 s | 0,64 | 63,2% | 2 (1,5) | 6,00 |
| 6 | 23,11 07:00 | Korek za torami? / Tracisz prawko. ([link](https://www.instagram.com/reel/DgEr4YeCKZk/)) | NEWS/kierowcy | 175 | 126 | 1,39 | 4,5 s | 0,65 | 71,8% | 1 (0,8) | 6,33 |
| 7 | 28,11 07:40 | Były szef policji. / Zarzut za Pegasusa. ([link](https://www.instagram.com/reel/DgRocslibIo/)) | NEWS/władza | 152 | 113 | 1,35 | 4,4 s | 0,63 | 69,3% | 3 (2,7) | 7,33 |
| 8 | 24,11 07:03 | Zgoda na strzał. / Nie strzelili. ([link](https://www.instagram.com/reel/DgHRGRtCiJz/)) | PILNE/bezpieczeństwo | 153 | 110 | 1,39 | 4,3 s | 0,62 | 70,3% | 0 (0,0) | 7,67 |
| 9 | 03,12 07:45 | Apteka bez celebryty. / Kara: do 1 mln zł. ([link](https://www.instagram.com/reel/Dgeg-YbKX4g/)) | „od dziś” | 27 | 22 | 1,23 | 4,4 s | 0,62 | 60,0% | 1 (4,5) | 8,67 |
| 10 | 30,11 09:08 | Karetka już jedzie. / Mogą ją zawrócić. ([link](https://www.instagram.com/reel/DgW8HU4i2vE/)) | „od dziś” | 53 | 40 | 1,32 | 3,7 s | 0,53 | 67,5% | 0 (0,0) | 9,33 |
| 11 | 27,11 17:16 | Nie wykonałeś polecenia? / Paralizatora nie wolno. ([link](https://www.instagram.com/reel/DgQFjb5iZO4/)) | policja | 142 | 106 | 1,34 | 3,9 s | 0,55 | 72,6% | 0 (0,0) | 10,00 |
| 12 | 27,11 07:42 | Kupiłeś mieszkanie? / Dopłać 30%. ([link](https://www.instagram.com/reel/DgPD5vcit12/)) | NEWS/pieniądze | 132 | 102 | 1,29 | 4,4 s | 0,62 | 78,4% | 0 (0,0) | 13,00 |
| 13 | 24,11 08:06 | Dyplom za łapówkę? / Najpierw zgoda Sejmu. ([link](https://www.instagram.com/reel/DgHYSIqis96/)) | NEWS/władza | 52 | 40 | 1,30 | 3,7 s | 0,53 | 80,5% | 0 (0,0) | 14,00 |
| 14 | 25,11 18:18 | Zatrzymał zamachowca. / Dostał donos. ([link](https://www.instagram.com/reel/DgLDH2iiYYm/)) | policja | 149 | 120 | 1,24 | 3,6 s | 0,51 | 73,9% | 0 (0,0) | 14,00 |
| 15 | 24,11 16:17 | Szlaban prawie w górze. / Prawko zabrane. ([link](https://www.instagram.com/reel/DgIQcFXirZl/)) | NEWS/kierowcy | 145 | 113 | 1,28 | 3,4 s | 0,49 | 75,2% | 0 (0,0) | 14,33 |
| 16 | 29,11 08:29 | Projekty były fikcyjne. / 19 mln zł – nie. ([link](https://www.instagram.com/reel/DgUS5C-C4Hp/)) | NEWS/władza | 89 | 68 | 1,31 | 3,2 s | 0,46 | 78,3% | 0 (0,0) | 14,67 |
| 17 | 28,11 22:54 | Grudzień: 3 niedziele handlowe. / Pracujesz najwyżej w 2. ([link](https://www.instagram.com/reel/DgTRHM7C6f0/)) | NEWS/twoje prawa | 174 | 132 | 1,32 | 3,3 s | 0,47 | 84,7% | 1 (0,8) | 15,00 |
| 18 | 23,11 09:30 | Odpolitycznili spółki. / Swoimi. ([link](https://www.instagram.com/reel/DgE9IM5iKNH/)) | NEWS/polityka | 37 | 32 | 1,16 | 2,8 s | 0,40 | 78,1% | 0 (0,0) | 16,67 |
| 19 | 29,11 18:17 | Panele na dachu. / Abonament o 50% wyższy. ([link](https://www.instagram.com/reel/DgVWNHnCJhj/)) | „od dziś”/pieniądze | 49 | 48 | 1,02 | 1,2 s | 0,17 | 93,3% | 0 (0,0) | 19,00 |

**TOP 3:** Broń w domu (65,8%, 5,0 s), Przeszukanie bez sądu (69,2%, **8,0 s = 1,15 pętli – jedyna rolka, która średnio kręci się więcej niż raz**, views/reach 1,65), Policja Cię nagrywa (66,1%, 4,8 s, najwięcej wyświetleń w API: 230).
**BOTTOM 3:** Panele na dachu (93,3%, 1,2 s, statyczne tło-obraz), Odpolitycznili spółki (78,1%, 2,8 s, 37 wyśw.), 3 niedziele handlowe (84,7%, 3,3 s – dużo wyświetleń, ale widzowie odpadają).

## Pętla 7 s a okres przed (rolki 20+ s, 16–22.11)

| Miara | Przed (n = 14) | Przed, zasięg ≥ 20 (n = 8) | Pętla 7 s (n = 19) |
|---|---|---|---|
| Pominięcia – mediana | 85,7% | 95,5% | **71,8%** |
| Pominięcia – ważone wyświetleniami | 91,5% | 94,4% | **71,9%** |
| Śr. czas – mediana | 2,86 s | 1,49 s | **4,34 s** |
| views/reach – mediana | 1,09 | 1,07 | **1,32** |
| Wyświetlenia – średnia na rolkę | 37,9 | 58,9 | **127,9** |
| Interakcje łącznie | 3 | 1 | 8 |

Wniosek: pętla poprawiła wszystko – pominięcia −13,9 pp (mediana; −23,7 pp wobec rolek z realnym zasięgiem), czas oglądania ×1,5 (×2,9), powtórne obejrzenia +21% (views/reach 1,09 → 1,32), średnie wyświetlenia IG ×3,1 – **i to przy filmie 3–4 razy krótszym**. Ale: mediana to **0,62 pętli** – typowy widz nie dogląda nawet pierwszego obrotu; „wracanie” działa tylko w rolce-wzorze (1,15). Interakcje dalej prawie zero (ER 0–4,5%).

**Uwaga – spadek dystrybucji od 29.11:** zasięgi 3–48 (Kopernik 3, alkomat 9, apteki 22) wobec 100–160 w tygodniu 23–28.11; w tym czasie 2 rolki bez opisu (prawdopodobne duplikaty) i tylko 1 rolka dziennie 30.11–2.12. Przyczyny nie da się potwierdzić z API – hipoteza do sprawdzenia, nie fakt.

## Wzorce (mediany w grupach, n w nawiasie)

| Cecha | Lepiej | Gorzej |
|---|---|---|
| Typ haczyka | PILNE (2): 66,8% / 4,4 s; „od dziś” (3): 67,5% / 3,7 s; policja (4): 70,9% / 4,3 s, najwięcej wyśw. (170) | NEWS (10): 76,7% / 4,1 s; mit z lekcji – BRAK danych (Kopernik zasięg 3, Polarna świeża) |
| Pierwsze słowo | znany podmiot/instytucja (6: Policja, MON, Karetka, Apteka, „Były szef policji”): 66,8% / 4,45 s | bez podmiotu lub opis sytuacji (13): 75,2% / 3,7 s |
| Temat | szeroki – dotyczy każdego (12): 69,8% / 4,4 s, 152 wyśw. | wąski (prosumenci, spółki, immunitet, dotacje) (7): 78,1% / 3,6 s, 52 wyśw. |
| Forma 1. linii | stwierdzenie (15): 69,3% | pytanie „…?” (4): 75,5% |
| Liczba w haczyku | bez liczby (14): 69,8% / 4,4 s | z liczbą (5): 78,4% / 3,3 s (sprzeczne z lekcją 11.11 – w pętli liczba spowalnia odczyt) |
| Długość haczyka (obie linie) | 4–7 słów – różnice małe (70–74%) | 1. linia 3 słowa najlepsza (69,8%); 2 słowa 76,0%, 4 słowa 75,2% |
| Tło | wideo Higgsfield (17): 70,3% / 4,4 s | statyczny obraz (2: szlaban, panele): 84,2% / 2,3 s |
| Pora | rano (11): 70,3% | wieczór (8): 73,2%, ale więcej wyśw. (162) |
| Kolor | BRAK różnicy do zbadania – wszystkie pętle w tej samej palecie (ciemne tło, żółty/czerwony) | – |

Wspólny mianownik TOP 3: **władza vs zwykły człowiek + druga linia = osobista stawka** („bez sądu”, „Ty ją też możesz”, „Badanie raz w życiu”) – prosty kontrast, zero liczb, temat dotyczący każdego. BOTTOM: abstrakcja bez podmiotu („Odpolitycznili spółki”), wąska grupa (prosumenci), liczby na starcie („Grudzień: 3 niedziele…”, 9 słów), statyczne tło.

## 5 reguł do specu od 4.12

1. **Haczyk = 2 linie, łącznie ≤ 7 słów, 1. linia ≤ 4 słowa (najlepiej 3), stwierdzenie bez „?”**; 1. słowo = znany podmiot (Policja, Sąd, Urząd, MON, ZUS, Lekarz, Twój pracodawca) albo „Ty/Cię”. Dowód: 66,8% vs 75,2% pominięć; pytania 75,5%.
2. **Druga linia (`*…*`) = osobista stawka widza lub zwrot władzy, bez liczb** („bez sądu”, „Ty też możesz”, „bez Twojej zgody”). Liczby i kwoty – do akapitu i paska, nie do haczyka (z liczbą 78,4% vs 69,8%).
3. **Pierwsza sekunda: tło zawsze wideo w ruchu (nigdy statyczny obraz) + haczyk w całości od klatki 0**, bez wjazdu dłuższego niż ok. 0,3 s; temat szeroki (dotyczy każdego kierowcy/pracownika/obywatela). Tematy wąskie (prosumenci, spółki skarbu, immunitet) – tylko na karuzelę 13:00. Dowód: obraz 84,2% / 2,3 s; wąskie 78,1% i 52 wyśw.
4. **Koniec pętli = cięcie w pół zdania wracające do haczyka**: ostatnia klatka (ok. 6,5–7 s) pokazuje pytanie o ocenę, którego odpowiedź jest w haczyku („Legalnie?” → klatka 0 „…bez sądu.”), a na pasku ostatnie słowo urwane i dokończone na klatce 0. Cel: z 0,62 do ≥ 1 pętli (wzór: przeszukanie 1,15).
5. **Rotacja według danych:** wieczór 18:00 – policja / władza vs obywatel (najwyższe wyświetlenia), rano 9:00 – PILNE albo „od dziś” (najniższe pominięcia); NEWS bez osobistej stawki dla widza odrzucać na etapie testu kontrowersji. Żadnej publikacji bez opisu i żadnych duplikatów (29.11, 3.12) – co dzień 2 rolki na IG.

## Do decyzji Michała

- Sprawdzić w aplikacji IG rolki **bez opisu** z 29.11 08:30 i 3.12 12:12 (duplikaty?) – czy zostawić, czy zarchiwizować.
- Na IG nie było: 1 km/h (26.11), Policja #15 i granatnik (30.11) – czy wrzucić później.
- Zrzut „Statystyki rolki” (Facebook) dla TOP 3 i BOTTOM 3 – bez tego nie wiadomo, czy ranking IG zgadza się z FB (> 90% ruchu).
- TikTok: eksport z TikTok Studio za 23.11–3.12 (Composio – błąd `client_key`).

Przekazuję do: `zm-karmienie-petli` (reguły 1–5 → `docs/agent/lekcje.md` / spec `petla7.py`).
