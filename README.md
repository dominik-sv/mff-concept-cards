# MFF concept cards

Card deck for the "Karty z matiky" iPhone widget: 287 cards from Kalkulus 2, Kalkulus 3 and Statistika pro finanční matematiky (NMFM301), in Czech, statements as in the lecture notes (typos corrected and marked).

- `deck.md`: readable deck with scores
- `deck.json`: what the widget downloads
- `src/*.txt`: card sources; run `python3 build_deck.py` to rebuild both files

Importance I = 0.30·L + 0.25·S + 0.25·E + 0.20·Q (landmark, structural, exam, quant; each 1–5).
The widget shows card i with probability ∝ I² · min(t / 2^b, 3), where b is the card's memory box (review interval 2^b days; "Umím" moves it up, "Znovu" resets it) and t is days since last seen.
