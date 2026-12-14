"""Parse the card sources into deck.json (for the widget) and deck.md (for reading)."""
import json, re, sys, pathlib, datetime

ROOT = pathlib.Path(__file__).parent
SRC = ["k3a.txt", "k3b.txt", "k2.txt", "st1.txt", "st2.txt"]
COURSES = {"K3": "Kalkulus 3", "K2": "Kalkulus 2", "ST": "Statistika"}
TYPES = {"def": "Definice", "thm": "Věta", "brk": "Co se pokazí?", "tf": "Pravda / nepravda",
         "brg": "Most", "bld": "Stavba"}
W = (0.30, 0.25, 0.25, 0.20)  # L, S, E, Q

def unit(ch):
    if re.match(r"[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ0-9]", ch): return 0.7
    if ord(ch) <= 0x24F: return 0.6
    return 0.8
def width(s): return sum(unit(ch) for ch in s)
def wrap(text, cap):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            if not w: continue
            nxt = (line + " " + w) if line else w
            if width(nxt) <= cap: line = nxt; continue
            if line: out.append(line)
            line = w
            while width(line) > cap:
                k = len(line)
                while k > 1 and width(line[:k]) > cap: k -= 1
                out.append(line[:k]); line = line[k:]
        out.append(line)
    return out
# Room, in width units per line (same rule as the widget): medium body 13 pt, small 13 pt semibold, titles.
MED = 122 * 0.85 / 13         # a part fits 4 lines of the small widget
SMALL_T = 122 * 0.9 / 13 * 0.93  # small title, 4 lines
SMALL_Q = 122 * 0.9 / 13      # small true/false claim, 4 lines
MED_T = 302 * 0.9 / 17 * 0.93 # medium title 17 semibold, 3 lines
LARGE_T = 302 * 0.9 / 20 * 0.93
def fits(text, cap, n): return len(wrap(text, cap)) <= n
ABBR = ("resp.", "tj.", "např.", "s.v.", "tzv.", "atd.", "apod.", "viz", "popř.", "č.", "str.", "Pozn.", "Oprava:", "Důkaz:", "Př.")
def clauses(para):
    """Split a paragraph at ';', ':' and sentence ends, never after an abbreviation."""
    out, cur = [], ""
    for w in para.split(" "):
        cur = (cur + " " + w) if cur else w
        if re.search(r"[.;:]$", w) and not w.endswith(ABBR) and not re.match(r"^\(?[ivx]+\)$|^\d+\.$", w):
            out.append(cur); cur = ""
    if cur: out.append(cur)
    return out
def split_para(para):
    """Whole clauses, each fitting the small widget; a clause that is too long splits after a comma, else between words."""
    segs = []
    for cl in clauses(para):
        pieces = [cl] if fits(cl, MED, 4) else re.split(r"(?<=,)\s+", cl)
        for pc in pieces:
            while not fits(pc, MED, 4):
                ws = pc.split(" "); k = len(ws) - 1
                while k > 1 and not fits(" ".join(ws[:k]), MED, 4): k -= 1
                segs.append(" ".join(ws[:k])); pc = " ".join(ws[k:])
            if segs and fits(segs[-1] + " " + pc, MED, 4): segs[-1] += " " + pc
            else: segs.append(pc)
    return segs
def split_parts(answer):
    return [split_para(para) for para in answer.split("\n") if para.strip()]

SHORT = {"k3-02": "Otevřené množiny, vnitřek", "k3-31": "Lᵖ-konvergence a bodová s.v.", "k3-04": "Konvergence v metr. prostoru", "k3-09": "Spojité zobrazení",
  "k3-15": "Cauchyovská posloupnost", "k3-51": "Rieszova reprezentace (Hilbert)", "k3-58": "Hausdorffova věta o maximalitě",
  "k3-64": "Normovaný a Banachův prostor", "k3-66": "Norma lineárního zobrazení", "k3-89": "ODR přes Fourierovu transformaci",
  "k3-99": "∫ derivace podél uzavřené cesty", "k3-105": "Kořeny holomorfní funkce", "k3-121": "Globální Cauchyova věta",
  "k2-01": "Diferenciální rovnice, řešení", "k2-05": "Lineární ODR 1. řádu", "k2-07": "Struktura řešení LODR 2. řádu",
  "k2-16": "Stejnoměrná konvergence a spojitost", "k2-42": "Funkce intervalu (LSFI)", "k2-58": "Objem koule, Stirling",
  "st-18": "Interval přes pivot", "st-21": "Interval pro rozptyl", "st-28": "Výběrová kovariance, korelace",
  "st-41": "Síla z-testu, rozsah výběru", "st-46": "LR, Wald, Rao (jednoduchá H₀)", "st-50": "Kolmogorov–Smirnov",
  "st-64": "Binomické rozdělení", "st-69": "Dvě binomická rizika", "st-73": "Test korelace, Fisherovo Z",
  "st-83": "Nástroje asymptotiky", "st-85": "Proč E skóre = 0?"}
def short(cid, t):
    if cid in SHORT: return SHORT[cid]
    m = re.match(r"^(Věta|Věty|Tvrzení|Lemma|Fakt)[^(]*\((.+)\)$", t)
    return (m.group(2)[0].upper() + m.group(2)[1:]) if m else t

cards, errors = [], []
for name in SRC:
    text = (ROOT / "src" / name).read_text(encoding="utf-8")
    for block in re.split(r"\n(?=#)", text.strip()):
        lines = block.strip().split("\n")
        head = [p.strip() for p in lines[0][1:].split("|")]
        if len(head) != 5:
            errors.append(f"{name}: bad header {lines[0]!r}"); continue
        cid, course, typ, scores, title = head
        s = [int(x) for x in scores.split()]
        q = [l[1:].strip() for l in lines[1:] if l.startswith("? ")]
        ans = [l[1:].strip() for l in lines[1:] if l.startswith("! ")]
        body = [l for l in lines[1:] if not l.startswith(("? ", "! "))]
        back = "\n".join(l.rstrip() for l in body).strip()
        if course not in COURSES or typ not in TYPES or len(s) != 4 or not all(1 <= v <= 5 for v in s):
            errors.append(f"{cid}: bad course/type/scores")
        if typ in ("brk", "tf", "brg", "bld") and not q:
            errors.append(f"{cid}: needs a front question")
        if typ == "tf" and (len(ans) != 1 or ans[0] not in ("P", "N")):
            errors.append(f"{cid}: tf needs '! P' or '! N'")
        if not back:
            errors.append(f"{cid}: empty back")
        parts = split_parts(back)
        if not all(fits(x, MED, 4) for para in parts for x in para): errors.append(f"{cid}: a part is too long")
        if q and not fits(q[0], 302 * 0.9 / 13, 4): errors.append(f"{cid}: question too long for medium")
        if typ == "tf" and not fits(q[0], SMALL_Q, 4): errors.append(f"{cid}: claim too long for small: {q[0]}")
        k = short(cid, title)
        if not fits(k, SMALL_T, 4): errors.append(f"{cid}: short title too long for small: {k}")
        if not fits(title, 302 * 0.9 / 15 * 0.93, 3): errors.append(f"{cid}: title too long for medium: {title}")
        card = {"id": cid, "c": course, "t": typ, "n": title,
                "k": k, "q": q[0] if q else "", "a": back, "p": parts,
                "s": s, "i": round(sum(w * v for w, v in zip(W, s)), 2)}
        if typ == "tf":
            card["v"] = ans[0] == "P"
        cards.append(card)

ids = [c["id"] for c in cards]
dups = {i for i in ids if ids.count(i) > 1}
if dups: errors.append(f"duplicate ids: {dups}")
if errors:
    print("\n".join(errors)); sys.exit(1)

out = ROOT
deck = {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "w": {"L": W[0], "S": W[1], "E": W[2], "Q": W[3]},
        "cards": [{k: v for k, v in c.items() if k != "a"} for c in cards]}
(out / "deck.json").write_text(json.dumps(deck, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

md = ["# MFF concept cards", "",
      f"{len(cards)} cards from Kalkulus 2, Kalkulus 3 and Statistika pro finanční matematiky (NMFM301).", "",
      "Importance I = 0.30·L + 0.25·S + 0.25·E + 0.20·Q (L landmark, S structural, E exam, Q quant; each 1–5).",
      "The widget shows card i with probability ∝ I² · min(t / 2^b, 3) (b = memory box, t = days since last seen).", ""]
for code, cname in COURSES.items():
    cs = [c for c in cards if c["c"] == code]
    md += [f"## {cname} ({len(cs)})", ""]
    for c in cs:
        L, S, E, Q = c["s"]
        md.append(f'<a id="{c["id"]}"></a>')
        md.append(f"### {c['id']} · {TYPES[c['t']]} · {c['n']}")
        md.append(f"*I = {c['i']} (L{L} S{S} E{E} Q{Q})*  ")
        if c["q"]: md.append(f"**Otázka:** {c['q']}  ")
        if c["t"] == "tf": md.append(f"**Odpověď:** {'Pravda' if c['v'] else 'Nepravda'}  ")
        md += ["", c["a"].replace("\n", "  \n"), ""]
(out / "deck.md").write_text("\n".join(md), encoding="utf-8")

by_t = {t: sum(c["t"] == t for c in cards) for t in TYPES}
by_c = {k: sum(c["c"] == k for c in cards) for k in COURSES}
lens = sorted(len(c["a"]) for c in cards)
print(f"{len(cards)} cards; by course {by_c}; by type {by_t}")
print(f"deck.json {(out/'deck.json').stat().st_size/1024:.1f} KB; answer chars median {lens[len(lens)//2]}, max {lens[-1]}")
print("segments per card max", max(sum(len(x) for x in c["p"]) for c in cards), "total", sum(len(x) for c in cards for x in c["p"]))
print("importance range", min(c['i'] for c in cards), max(c['i'] for c in cards))
