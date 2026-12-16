#!/usr/bin/env python3
"""Liczy metryki ig-audit (Jake Schincariol) z pliku CSV z Composio.

Użycie: python3 docs/zespol/ig-agent/audyt.py docs/zespol/ig-agent/dane/RRRR-MM-DD_rolki.csv [--min-wiek-h 48]
Kolumny CSV: id,timestamp,permalink,haczyk,views,reach,saved,likes,comments,shares,avg_watch_s,skip_rate
- outlier = views / mediana views konta (rolki starsze niż --min-wiek-h),
- hold@3s ≈ 100 − skip_rate (API IG podaje odsetek pominięć w pierwszych 3 s),
- wysłania/zasięg = shares / reach; zapisy/zasięg = saved / reach.
Wiersz podejrzany (PODEJRZ.): views = 0 i reach = 0 przy wieku > 24 h albo reach > views × 1,2.
"""
import argparse, csv, statistics as st
from datetime import datetime, timezone

ap = argparse.ArgumentParser()
ap.add_argument("csv"); ap.add_argument("--min-wiek-h", type=float, default=48)
ap.add_argument("--teraz", help="ISO UTC, domyślnie teraz")
a = ap.parse_args()
teraz = datetime.fromisoformat(a.teraz) if a.teraz else datetime.now(timezone.utc)
rows = list(csv.DictReader(open(a.csv, encoding="utf-8")))
for r in rows:
    r["t"] = datetime.strptime(r["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
    r["wiek_h"] = (teraz - r["t"]).total_seconds() / 3600
    for k in ("views", "reach", "saved", "likes", "comments", "shares"):
        r[k] = int(float(r[k] or 0))
    r["avg"] = float(r["avg_watch_s"] or 0); r["skip"] = float(r["skip_rate"] or 0)
    r["podejrz"] = (r["views"] == 0 and r["reach"] == 0 and r["wiek_h"] > 24) or (r["views"] and r["reach"] > r["views"] * 1.2)
    r["swiezy"] = r["wiek_h"] < a.min_wiek_h
baza = [r for r in rows if not r["swiezy"] and not r["podejrz"]]
med = st.median([r["views"] for r in baza]) if baza else 0
for r in rows:
    r["outlier"] = r["views"] / med if med else 0
    r["hold"] = 100 - r["skip"] if r["views"] else None
    r["wys"] = r["shares"] / r["reach"] if r["reach"] else 0
    r["zap"] = r["saved"] / r["reach"] if r["reach"] else 0

def wiersz(r):
    flag = " PODEJRZ." if r["podejrz"] else (" ŚWIEŻY" if r["swiezy"] else "")
    hold = f'{r["hold"]:5.1f}%' if r["hold"] is not None else "  BRAK"
    return (f'{r["outlier"]:5.2f}×  {r["t"]:%d.%m %H:%M}  wyśw. {r["views"]:4d}  zasięg {r["reach"]:4d}  '
            f'hold@3s {hold}  śr. {r["avg"]:5.2f} s  wysł. {r["shares"]}  zap. {r["saved"]}{flag}  | {r["haczyk"][:70]}')

ranked = sorted(baza, key=lambda r: (r["outlier"], r["wys"]), reverse=True)
print(f"AUDYT · {len(rows)} rolek · {min(r['t'] for r in rows):%d.%m}–{max(r['t'] for r in rows):%d.%m} · mediana wyśw. {med:g} (n = {len(baza)})")
print("\nTOP 5 (outlier)"); [print("  " + wiersz(r)) for r in ranked[:5]]
print("\nBOTTOM 5"); [print("  " + wiersz(r)) for r in ranked[-5:]]
print("\nWSZYSTKIE"); [print("  " + wiersz(r)) for r in sorted(rows, key=lambda r: r["t"], reverse=True)]
top, bot = ranked[:5], ranked[-5:]
f = lambda xs, k: st.mean([x[k] for x in xs if x[k] is not None])
print(f"\nhold@3s: TOP {f(top,'hold'):.1f}% vs BOTTOM {f(bot,'hold'):.1f}%")
print(f"śr. czas: TOP {f(top,'avg'):.2f} s vs BOTTOM {f(bot,'avg'):.2f} s")
print(f"wysłania łącznie: {sum(r['shares'] for r in rows)} · zapisy: {sum(r['saved'] for r in rows)} · polubienia: {sum(r['likes'] for r in rows)} · komentarze: {sum(r['comments'] for r in rows)}")
