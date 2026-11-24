"""Glossar-Verlinkung wie bei Wikipedia/Obsidian (wird von build.sh aufgerufen).

1. Für jeden Begriff im Glossar (kapitel/90_glossar.html) wird die Stelle gesucht, an der er definiert ist
   (Definitionskasten > Kastentitel > h3 > Kartenkopf > Tabellen-Kopfspalte > fett > Fließtext), bevorzugt in den
   Kapiteln aus der Spalte "Kap.". Diese Stelle bekommt eine id="g-…".
2. Im Glossar wird der Begriff zum Link auf diese Stelle, die Kapitelspalte zeigt per CSS zusätzlich die Seite.
3. Im Text wird das erste Vorkommen jedes Begriffs pro Kapitel zum Link auf die Definition.

Steuerung im Glossar (optional, am <tr>):
  data-such="A|B"   Suchbegriffe statt der automatisch abgeleiteten (z. B. "Kriechstrecke|Luftstrecke")
  data-ziel="Text"  Text, an dessen Stelle die Definition steht, falls die automatische Wahl falsch ist
Die Quelldateien werden nicht verändert, nur _gesamt.html.
"""
import re, html

TOK = re.compile(r"(<[^>]+>)")
TAG = re.compile(r"<\s*(/)?\s*([a-zA-Z0-9]+)([^>]*?)(/)?\s*>")
VOID = {"br", "img", "hr", "meta", "link", "input", "col", "wbr", "path", "rect", "circle", "line",
        "polygon", "polyline", "ellipse", "use", "stop"}
NOLINK = {"svg", "style", "script", "a", "h1", "h2", "h3", "h4", "th", "thead", "title", "sub", "sup"}
BLOCK = {"div", "p", "li", "tr", "h2", "h3", "h4", "td"}
INLINE = {"sub", "sup", "b", "strong", "i", "em", "span", "a", "small", "u"}
W = "A-Za-z0-9ÄÖÜäöüßλβ"


def cls(attrs):
    m = re.search(r'class\s*=\s*"([^"]*)"', attrs)
    return m.group(1).split() if m else []


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).replace("\xa0", " ").strip()


def slug(s):
    s = s.lower().translate(str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", "λ": "lambda", "β": "beta"}))
    return "g-" + re.sub(r"[^a-z0-9]+", "-", s).strip("-")


class Doc:
    """Token-Liste einer Kapiteldatei mit Elementstapel je Text-Token."""

    def __init__(self, src):
        self.tok = TOK.split(src)
        self.stack_at = {}     # Token-Index (Text) -> Stapel [(tag, attrs, open_idx)]
        self.close_of = {}     # open_idx -> close_idx
        st = []
        for i, t in enumerate(self.tok):
            if t.startswith("<"):
                m = TAG.match(t)
                if not m or t.startswith("<!"):
                    continue
                end, name, attrs, selfc = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
                if end:
                    for j in range(len(st) - 1, -1, -1):
                        if st[j][0] == name:
                            self.close_of[st[j][2]] = i
                            del st[j:]
                            break
                elif not selfc and name not in VOID:
                    st.append((name, attrs, i))
            elif t:
                self.stack_at[i] = list(st)

    def text_of(self, oi):
        ci = self.close_of.get(oi, oi)
        return strip("".join(self.tok[oi:ci + 1]))

    def plain(self):
        """Fließtext mit Zuordnung Zeichen -> Token."""
        buf, pos = [], []
        for i, t in enumerate(self.tok):
            if i in self.stack_at:
                s = html.unescape(t).replace("\xa0", " ").replace("\xad", "")
                buf.append(s); pos.extend([i] * len(s))
            elif t.startswith("<") and (m := TAG.match(t)) and m.group(2).lower() not in INLINE:
                buf.append("\n"); pos.append(i)     # Trenner zwischen Zellen/Absätzen
        return "".join(buf), pos

    def set_id(self, oi, wunsch):
        t = self.tok[oi]
        m = re.search(r'\sid\s*=\s*"([^"]*)"', t)
        if m:
            return m.group(1)
        self.tok[oi] = re.sub(r"^<(\w+)", lambda mm: f'<{mm.group(1)} id="{wunsch}"', t, count=1)
        return wunsch

    def html(self):
        return "".join(self.tok)


def varianten(term):
    """'MTBF / MTTF / MTTR' -> [MTBF, MTTF, MTTR]; 'Ausfallrate λ' -> [Ausfallrate λ, Ausfallrate]."""
    t = strip(term)
    teile = re.split(r"\s*/\s*|,\s*|\s*\(|\)", t)
    out = []
    for p in [t] + teile:
        p = p.strip(" -")
        if len(p) < 2:
            continue
        out.append(p)
        w = p.split()
        if len(w) > 1 and (len(w[-1]) <= 3 or not w[-1].isalpha()):
            out.append(" ".join(w[:-1]))
    seen, res = set(), []
    for p in out:
        if p not in seen and not p.endswith("-"):
            seen.add(p); res.append(p)
    return res


def rx(v, suffix=True):
    e = re.escape(v)
    return re.compile(rf"(?<![{W}\-]){e}" + (rf"[a-zäöüß]{{0,3}}(?![{W}])" if suffix else rf"(?![{W}])"))


def bewerte(doc, ti, wort):
    """Punktzahl und Anker-Element für einen Treffer (wort) in Text-Token ti."""
    st = doc.stack_at[ti]
    block = next((oi for name, a, oi in reversed(st) if name in BLOCK), None)
    fett = next((oi for name, a, oi in reversed(st) if name in ("b", "strong")), None)
    for name, attrs, oi in reversed(st):
        c = cls(attrs)
        if name == "div" and "box" in c:
            txt = doc.text_of(oi)
            titel = fett is not None and txt.startswith(doc.text_of(fett))   # im ersten fetten Titel des Kastens
            if titel:
                if "red" in c:
                    return 50, oi
                return (100 if txt.startswith("Definition") else 90), oi
            break
        if name == "h3":
            return 85, oi
        if "hd" in c:
            for n2, a2, o2 in reversed(st):
                if n2 == "div" and "card" in cls(a2):
                    return 88, o2
            return 88, oi
        if name == "td" and "k" in c:
            for n2, a2, o2 in reversed(st):
                if n2 == "tr":
                    return 70, o2
        if name == "th":
            for n2, a2, o2 in reversed(st):
                if n2 == "table":
                    return 65, o2
    if block is None:
        return -1, None
    if fett is not None:
        ft = doc.text_of(fett)
        if ft.startswith("Definition"):
            return 95, block
        if ft.startswith(wort):
            return 75, block
        return 30, block
    return 10, block


def verlinke(dateien):
    """dateien: Liste (dateiname, html). Gibt (neue Liste, Bericht-Zeilen) zurück."""
    gi = next((i for i, (n, _) in enumerate(dateien) if re.match(r"9\d_glossar", n)), None)
    if gi is None:
        return dateien, []
    kapnr = [int(m.group(1)) if (m := re.match(r"(\d+)_", n)) else -1 for n, _ in dateien]
    docs = [Doc(h) for _, h in dateien]
    gsrc = dateien[gi][1]
    rows = re.findall(r'(<tr([^>]*)>\s*<td class="k"[^>]*>(.*?)</td>\s*<td>.*?</td>\s*<td[^>]*>(.*?)</td>\s*</tr>)', gsrc, re.S)
    bericht, ziele = [], []          # ziele: (varianten, doc_index, anker_oi, id)
    for row, tr_attrs, term, kap in rows:
        such = re.search(r'data-such="([^"]*)"', tr_attrs)
        zielhint = re.search(r'data-ziel="([^"]*)"', tr_attrs)
        vs = such.group(1).split("|") if such else varianten(term)
        kaps = [int(k) for k in re.findall(r"\d+", strip(kap))]
        best = None
        manuell = next((i for i, d in enumerate(docs) if i != gi and f'id="{slug(strip(term))}"' in d.html()), None)
        if manuell is not None:
            best = (999, manuell, next(k for k, t in enumerate(docs[manuell].tok) if f'id="{slug(strip(term))}"' in t))
        im_kap = [i for i in range(len(docs)) if i != gi and kapnr[i] in kaps]
        rest = [i for i in range(len(docs)) if i != gi and 0 < kapnr[i] < 90 and i not in im_kap]
        muster = [rx(zielhint.group(1), False)] if zielhint else [rx(v) for v in vs]
        for di in ([] if best else im_kap + ["?"] + rest):      # erst die angegebenen Kapitel, nur ohne Treffer alle anderen
            if di == "?":
                if best:
                    break
                continue
            doc = docs[di]
            txt, pos = doc.plain()
            for r in muster:
                for m in r.finditer(txt):
                    ti = pos[m.start()]
                    sc, anker = bewerte(doc, ti, m.group(0))
                    if anker is None:
                        continue
                    sc += 5 if kaps and kapnr[di] == kaps[0] else 0
                    if best is None or sc > best[0]:
                        best = (sc, di, anker)
        name = strip(term)
        if not best:
            bericht.append(f"  ✗ {name}: keine Fundstelle")
            continue
        sc, di, anker = best
        gid = docs[di].set_id(anker, slug(name))
        ziele.append((vs, di, anker, gid, row))
        if sc < 60:
            bericht.append(f"  ? {name} → {dateien[di][0]} (unsicher, Punkte {sc}): {docs[di].text_of(anker)[:60]}")

    # Glossar: Begriff + Kapitelspalte verlinken
    g = gsrc
    for vs, di, anker, gid, row in ziele:
        neu = re.sub(r'(<td class="k"[^>]*>)(.*?)(</td>)', rf'\1<a class="gg" href="#{gid}">\2</a>\3', row, count=1, flags=re.S)
        neu = re.sub(r'(<td[^>]*>)([^<]*)(</td>\s*</tr>)$', rf'\1<a class="gs" href="#{gid}">\2</a>\3', neu, count=1, flags=re.S)
        g = g.replace(row, neu, 1)
    out = [d.html() for d in docs]
    out[gi] = g

    # Text: erstes Vorkommen je Begriff und Kapitel verlinken
    alle = sorted(((v, gid, di, anker) for vs, di, anker, gid, _ in ziele for v in vs), key=lambda x: -len(x[0]))
    if alle:
        gross = re.compile(rf"(?<![{W}\-])(" + "|".join(re.escape(v) for v, *_ in alle) + rf")([a-zäöüß]{{0,3}})(?![{W}])")
        info = {v: (gid, di, anker) for v, gid, di, anker in reversed(alle)}
        n_links = 0
        for di, doc in enumerate(docs):
            if di == gi or not (0 < kapnr[di] < 90):
                continue
            doc = Doc(out[di])
            erledigt = set()
            for ti in list(doc.stack_at):
                st = doc.stack_at[ti]
                if any(n in NOLINK for n, _, _ in st) or any("src" in cls(a) for _, a, _ in st):
                    continue
                nxt = doc.tok[ti + 1] if ti + 1 < len(doc.tok) else ""
                def ersetze(m):
                    nonlocal n_links
                    v = m.group(1)
                    gid, zdi, zanker = info[v]
                    if gid in erledigt:
                        return m.group(0)
                    if zdi == di and any(oi == zanker for _, _, oi in st):
                        return m.group(0)   # nicht innerhalb der Definition selbst
                    if m.end() == len(doc.tok[ti]) and re.match(r"<sub", nxt):
                        return m.group(0)   # z. B. MTTF<sub>D</sub> ≠ MTTF
                    erledigt.add(gid); n_links += 1
                    return f'<a class="gl" href="#{gid}">{m.group(0)}</a>'
                doc.tok[ti] = gross.sub(ersetze, doc.tok[ti])
            out[di] = doc.html()
        bericht.insert(0, f"Glossar: {len(ziele)}/{len(rows)} Begriffe verlinkt, {n_links} Links im Text")
    return [(n, h) for (n, _), h in zip(dateien, out)], bericht
