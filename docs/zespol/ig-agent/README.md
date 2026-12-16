# IG agent – skille Jake'a Schincariola na danych z Composio

Skille `ig-*` (Jakeschincariol/instagram-agent-skill, MIT, `.claude/skills/ig-*`) pracują na tekście i liczbach, które się im poda. Ten folder łączy je z prawdziwymi danymi konta @szkola_klamala z Composio. **Tylko odczyt** – nic nie publikujemy, nie komentujemy, nie zmieniamy profilu; publikuje i edytuje wyłącznie Michał. Przy konflikcie obowiązuje CLAUDE.md (bez engagement bait, najwyżej 1 wezwanie, półpauzy zostają).

## Przepływ

```
Composio (odczyt) → dane/RRRR-MM-DD_rolki.csv + dane/RRRR-MM-DD_profil.json → skrypty skilli → RRRR-MM-DD_audyt_ig.md
```

### 0. Przygotowanie (na początku sesji)

```bash
mkdir -p ~/.claude/instagram && cp docs/ig-voice.md ~/.claude/instagram/voice.md
```

### 1. Pobranie danych z Composio

1. `COMPOSIO_SEARCH_TOOLS` (toolkit instagram, konto `szkola_klamala`).
2. Profil: `INSTAGRAM_GET_USER_INFO` z `ig_user_id: "me"`, `fields: "id,username,name,account_type,followers_count,follows_count,media_count,biography"` → zapisz jako `dane/RRRR-MM-DD_profil.json`.
3. Lista: `INSTAGRAM_GET_IG_USER_MEDIA` z `ig_user_id: "me"`, `limit: 45`, `fields: "id,caption,media_type,media_product_type,timestamp,permalink,like_count,comments_count"`; zostaw `media_product_type = REELS`, ok. 30 ostatnich.
4. Statystyki każdej rolki: `INSTAGRAM_GET_IG_MEDIA_INSIGHTS` z `metric: ["views","reach","saved","likes","comments","shares","ig_reels_avg_watch_time","reels_skip_rate"]`. Najszybciej w `COMPOSIO_REMOTE_WORKBENCH` pętlą `run_composio_tool` (6 wątków).
   - **Nie dodawać** `crossposted_views` ani `facebook_views` – 16.12 cała seria wywołań z nimi na liście padała z błędem „Fatal” (bez nich działa).
   - `ig_reels_avg_watch_time` jest w milisekundach – w CSV dziel przez 1000.
5. Zapisz CSV (UTF-8) z kolumnami:
   `id,timestamp,permalink,haczyk,views,reach,saved,likes,comments,shares,avg_watch_s,skip_rate`
   (`haczyk` = pierwsze zdanie opisu, bez hashtagów; pusty opis → „(brak opisu)”).

### 2. Kontrola danych (zanim cokolwiek policzysz)

- Rolka < 24 h z zerami – normalne (ŚWIEŻA). Rolka > 24 h z `views = 0` i `reach = 0` – **PODEJRZANA**, oznaczyć i nie liczyć do mediany.
- Gdy zera ma większość starszych rolek (jak 14.12) – to błąd API: nie wpisywać do `docs/wyniki.md`, powtórzyć pomiar następnego dnia.
- API nie daje wyświetleń z Facebooka (crosspost) ani obserwacji z rolki – te tylko ze zrzutów z aplikacji.

### 3. Skrypty

```bash
# ig-audit – outlier, hold@3s (≈ 100 − skip_rate), wysłania/zasięg, TOP/BOTTOM 5
python3 docs/zespol/ig-agent/audyt.py docs/zespol/ig-agent/dane/RRRR-MM-DD_rolki.csv

# ig-reel – ocena haczyków (jeden na linię); po polsku tylko orientacyjnie
python3 .claude/skills/ig-reel/hookscore.py haczyki.txt

# ig-caption – lint opisu IG (blok z _opis.md / opis.md zapisany do pliku)
python3 .claude/skills/ig-caption/caption.py opis_ig.txt --keywords "izba wytrzeźwień,co może policja"
```

- **ig-profile** nie ma skryptu: ocena wg `.claude/skills/ig-profile/rubric.json` (12 pozycji, 100 pkt) na danych z `profil.json`. Przypiętych postów, wyróżnień, linku i kategorii API nie zwraca – oceniać ze zrzutu od Michała albo oznaczać „BRAK danych”.

### 4. Znane ograniczenia skryptów przy polskim tekście

- `caption.py`: hashtag z ą/ę/ł/ś/ż urywa się („#szkołakłamała” → „#szko”); „#22” w „Co może policja #22” liczy jako hashtag; nie zna polskich wezwań („Zapisz”, „Wyślij komuś”) → fałszywe „0 asks”; frazy wyszukiwania szuka dosłownie, bez odmiany. **Limit 2 200 znaków i 1. linia ≤ 125 znaków – działają poprawnie, to obowiązkowa kontrola.**
- `hookscore.py`: sygnały „stawki” i liczb są angielskie – polskie haczyki dostają ok. 40/100 niezależnie od wyniku. Nie wybierać nim haczyka.

### 5. Wynik

Jeden plik `RRRR-MM-DD_audyt_ig.md` w tym folderze: jakość danych → ig-audit → ig-profile (wynik /100 + 3 poprawki) → ig-caption (lint) → wnioski dla ig-plan i ig-viral. Krótkie podsumowanie pomiaru można dopisać do `docs/wyniki.md`.

Pierwszy audyt: `2026-12-16_audyt_ig.md`.
