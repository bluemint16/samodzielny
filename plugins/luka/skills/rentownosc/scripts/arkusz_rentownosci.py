#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arkusz rentowności sklepu: kwartał z podziałem na miesiące.

Tylko biblioteka standardowa Pythona. Plik powstaje lokalnie, nic nie jest wysyłane.

Użycie:
    python3 arkusz_rentownosci.py                      -> pusty szablon (szablon-rentownosci.xlsx)
    python3 arkusz_rentownosci.py dane.json wynik.xlsx -> arkusz z liczbami z pliku JSON

Plik JSON (wszystkie kwoty netto, bez VAT; brak klucza = puste pole):
{
  "sklep": "Nazwa sklepu",
  "kwartal": "IV kwartał 2026",
  "miesiace": ["Październik", "Listopad", "Grudzień"],
  "dane": {"sprzedaz": [100000, 120000, 150000], "...": [...]},
  "zam_na_klienta": 1.6,
  "zrodla": {"sprzedaz": "raport sprzedaży Shoper", "...": "..."},
  "wnioski": ["zdanie 1", "zdanie 2"]
}
"""
import json
import re
import sys
import zipfile
from xml.sax.saxutils import escape

# ---------------------------------------------------------------- model danych

SEKCJE = [
    ("A. Sprzedaż (kwoty netto, bez VAT)", [
        ("sprzedaz", "Sprzedaż produktów netto (przed rabatami)", "zl", "panel sklepu: raport sprzedaży; marketplace: raport sprzedaży"),
        ("rabaty", "Rabaty i kody rabatowe netto", "zl", "raport sprzedaży; wpisz 0, gdy sprzedaż jest już po rabatach"),
        ("dostawa_klient", "Opłaty za dostawę zapłacone przez klientów netto", "zl", "raport zamówień, pozycja dostawa"),
        ("zwroty_wartosc", "Wartość zwróconych towarów netto (oddane pieniądze)", "zl", "panel zwrotów, faktury korygujące"),
    ]),
    ("B. Zamówienia i klienci", [
        ("zamowienia", "Liczba zamówień", "szt", "panel sklepu i marketplace"),
        ("zamowienia_zwrot", "Liczba zamówień ze zwrotem lub reklamacją", "szt", "panel zwrotów"),
        ("nowi_klienci", "Liczba nowych klientów (pierwszy zakup)", "szt", "panel sklepu: klienci po raz pierwszy"),
        ("uzytkownicy", "Liczba użytkowników sklepu", "szt", "Google Analytics 4: Raporty > Pozyskiwanie > Pozyskiwanie użytkowników"),
    ]),
    ("C. Koszt towaru", [
        ("cogs", "Koszt zakupu lub wytworzenia sprzedanych towarów netto", "zl", "faktury zakupu, wartość sprzedanego towaru w cenach zakupu, bez towarów, które wróciły na półkę"),
    ]),
    ("D. Realizacja zamówień", [
        ("kurier", "Kurier i paczkomaty (faktury przewoźnika netto)", "zl", "faktury od przewoźników, KSeF albo księgowa"),
        ("pakowanie", "Pakowanie: kartony, wypełniacze, etykiety", "zl", "faktury za materiały"),
        ("fulfillment", "Magazyn zewnętrzny za zamówienia (fulfillment)", "zl", "faktury operatora magazynu; 0, gdy pakujesz sam"),
    ]),
    ("E. Prowizje", [
        ("prowizje_platnosci", "Prowizje operatorów płatności (BLIK, PayU, Przelewy24 itp.)", "zl", "rozliczenia i faktury operatora płatności"),
        ("prowizje_marketplace", "Prowizje marketplace (Allegro, Amazon, Empik itp.)", "zl", "faktury marketplace"),
        ("oplaty_platformy", "Opłaty transakcyjne platformy sklepu", "zl", "faktura platformy sklepu (część zależna od sprzedaży)"),
    ]),
    ("F. Zwroty i reklamacje", [
        ("zwroty_wysylka", "Przesyłki zwrotne i reklamacyjne", "zl", "faktury przewoźników"),
        ("zwroty_obsluga", "Obsługa zwrotów (czas pracy, magazyn)", "zl", "szacunek: godziny × stawka albo faktura magazynu"),
        ("zwroty_utrata", "Utrata wartości zwróconego towaru", "zl", "towar, którego nie sprzedasz już jako nowy"),
    ]),
    ("G. Reklamy płatne", [
        ("meta", "Meta Ads (Facebook, Instagram)", "zl", "Menedżer reklam: Rozliczenia (kwota netto)"),
        ("google", "Google Ads", "zl", "Google Ads: Płatności"),
        ("tiktok", "TikTok Ads", "zl", "TikTok Ads Manager: Płatności"),
        ("marketplace_ads", "Reklamy na marketplace (np. Allegro Ads)", "zl", "faktury marketplace"),
        ("influencerzy", "Influencerzy i afiliacja (prowizje)", "zl", "faktury i rozliczenia"),
        ("reklamy_inne", "Inne reklamy płatne", "zl", ""),
    ]),
    ("H. Koszty stałe", [
        ("wynagrodzenia", "Wynagrodzenia zespołu (z kosztami pracodawcy)", "zl", "lista płac, umowy"),
        ("wlasciciel", "Wynagrodzenie właściciela (ile chcesz wypłacać)", "zl", "Twoja decyzja; bez tego zysk wygląda lepiej, niż jest"),
        ("najem", "Najem biura i magazynu", "zl", "umowa najmu"),
        ("oprogramowanie", "Oprogramowanie i abonamenty (sklep, narzędzia)", "zl", "faktury abonamentów"),
        ("ksiegowosc", "Księgowość i usługi", "zl", "faktury"),
        ("agencja", "Agencja, SEO i treści (stała obsługa marketingu)", "zl", "faktury agencji i wykonawców"),
        ("narzedzia_marketing", "Narzędzia marketingowe (newsletter, automatyzacja, rekomendacje)", "zl", "faktury abonamentów"),
        ("stale_inne", "Inne koszty stałe (ZUS właściciela, media, leasing)", "zl", "księgowa"),
    ]),
]

ZAM_NA_KLIENTA = ("zam_na_klienta", "Średnia liczba zamówień jednego klienta w 12 miesięcy", "panel sklepu: raport klientów; bez danych zostaw puste")

GRUPY = {
    "realizacja": ["kurier", "pakowanie", "fulfillment"],
    "prowizje": ["prowizje_platnosci", "prowizje_marketplace", "oplaty_platformy"],
    "zwroty_koszt": ["zwroty_wysylka", "zwroty_obsluga", "zwroty_utrata"],
    "reklamy": ["meta", "google", "tiktok", "marketplace_ads", "influencerzy", "reklamy_inne"],
    "stale": ["wynagrodzenia", "wlasciciel", "najem", "oprogramowanie", "ksiegowosc", "agencja", "narzedzia_marketing", "stale_inne"],
}

MIESIACE = ["B", "C", "D"]
KOLUMNY = MIESIACE + ["E"]

# ---------------------------------------------------------------- style

NUMFMTS = {164: '#,##0 "zł"', 165: '0.00"x"', 166: '0.0%', 167: '#,##0', 168: '0.0'}
# (font, fill, border, numFmt, wrap, align)
XF = {
    "default": (0, 0, 0, 0, False, None),
    "title": (1, 0, 0, 0, False, None),
    "header": (2, 2, 1, 0, True, "center"),
    "section": (2, 3, 1, 0, False, None),
    "label": (0, 0, 1, 0, True, None),
    "label_b": (2, 0, 1, 0, True, None),
    "in_zl": (0, 4, 1, 164, False, None),
    "in_szt": (0, 4, 1, 167, False, None),
    "in_dec": (0, 4, 1, 168, False, None),
    "in_txt": (0, 4, 1, 0, False, None),
    "c_zl": (0, 5, 1, 164, False, None),
    "c_zl_b": (2, 5, 1, 164, False, None),
    "c_pct": (0, 5, 1, 166, False, None),
    "c_pct_b": (2, 5, 1, 166, False, None),
    "c_x": (0, 5, 1, 165, False, None),
    "c_szt": (0, 5, 1, 167, False, None),
    "c_txt": (0, 5, 1, 0, True, None),
    "hint": (3, 0, 0, 0, True, None),
    "wrap": (0, 0, 0, 0, True, None),
    "bold": (2, 0, 0, 0, True, None),
}
XF_NAMES = list(XF)


def styles_xml():
    nf = "".join('<numFmt numFmtId="%d" formatCode="%s"/>' % (k, escape(v, {'"': "&quot;"})) for k, v in NUMFMTS.items())
    fonts = ('<font><sz val="11"/><name val="Calibri"/></font>'
             '<font><b/><sz val="16"/><name val="Calibri"/></font>'
             '<font><b/><sz val="11"/><name val="Calibri"/></font>'
             '<font><i/><sz val="10"/><color rgb="FF6B6B6B"/><name val="Calibri"/></font>')
    def fill(rgb):
        return '<fill><patternFill patternType="solid"><fgColor rgb="%s"/><bgColor indexed="64"/></patternFill></fill>' % rgb
    fills = ('<fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
             + fill("FFD9EAD3") + fill("FFEFEFEF") + fill("FFFFF2CC") + fill("FFF3F3F3"))
    borders = ('<border><left/><right/><top/><bottom/><diagonal/></border>'
               '<border><left style="thin"><color rgb="FFBFBFBF"/></left><right style="thin"><color rgb="FFBFBFBF"/></right>'
               '<top style="thin"><color rgb="FFBFBFBF"/></top><bottom style="thin"><color rgb="FFBFBFBF"/></bottom><diagonal/></border>')
    xfs = ""
    for name in XF_NAMES:
        font, fil, bord, num, wrap, align = XF[name]
        attrs = 'numFmtId="%d" fontId="%d" fillId="%d" borderId="%d" xfId="0"' % (num, font, fil, bord)
        attrs += ' applyNumberFormat="1" applyFont="1" applyFill="1" applyBorder="1"'
        al = ""
        if wrap or align:
            attrs += ' applyAlignment="1"'
            al = '<alignment vertical="top"%s%s/>' % (' wrapText="1"' if wrap else "", ' horizontal="%s"' % align if align else "")
        xfs += "<xf %s>%s</xf>" % (attrs, al)
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            '<numFmts count="%d">%s</numFmts><fonts count="4">%s</fonts><fills count="6">%s</fills>'
            '<borders count="2">%s</borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
            '<cellXfs count="%d">%s</cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
            '</styleSheet>') % (len(NUMFMTS), nf, fonts, fills, borders, len(XF_NAMES), xfs)

# ---------------------------------------------------------------- arkusz w pamięci


class Sheet:
    def __init__(self, name, widths, freeze=None):
        self.name, self.widths, self.freeze = name, widths, freeze
        self.cells = {}  # "B7" -> (kind, value, style)  kind: n / s / f

    def set(self, ref, value, style="default"):
        if isinstance(value, str) and value.startswith("="):
            self.cells[ref] = ("f", value[1:], style)
        elif value is None or value == "":
            self.cells[ref] = ("e", None, style)
        elif isinstance(value, (int, float)):
            self.cells[ref] = ("n", value, style)
        else:
            self.cells[ref] = ("s", str(value), style)


def split_ref(ref):
    m = re.match(r"([A-Z]+)(\d+)$", ref)
    return m.group(1), int(m.group(2))


def col_num(c):
    n = 0
    for ch in c:
        n = n * 26 + ord(ch) - 64
    return n


def col_letter(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

# ---------------------------------------------------------------- mały kalkulator formuł (wartości podglądu)


class FErr(Exception):
    pass


TOKEN = re.compile(r"\s*(?:(?P<num>\d+(?:\.\d+)?)|(?P<str>\"(?:[^\"]|\"\")*\")|(?P<ref>(?:'[^']+'!|[A-Za-z]+!)?\$?[A-Z]+\$?\d+(?::\$?[A-Z]+\$?\d+)?)|(?P<fn>[A-Z]+)\(|(?P<op><>|>=|<=|[-+*/(),<>=&]))")


class Calc:
    def __init__(self, sheets):
        self.sheets = {s.name: s for s in sheets}
        self.cache = {}

    def value(self, sheet, ref):
        key = (sheet, ref.replace("$", ""))
        if key in self.cache:
            return self.cache[key]
        cell = self.sheets[sheet].cells.get(key[1])
        if cell is None or cell[0] == "e":
            v = None
        elif cell[0] in ("n", "s"):
            v = cell[1]
        else:
            self.cache[key] = None
            try:
                v = self.evaluate(sheet, cell[1])
            except (FErr, ZeroDivisionError, TypeError):
                v = FErr("#ARG")
        self.cache[key] = v
        return v

    def evaluate(self, sheet, formula):
        toks = []
        pos = 0
        while pos < len(formula):
            m = TOKEN.match(formula, pos)
            if not m:
                raise ValueError("nieznany fragment formuły: " + formula[pos:])
            pos = m.end()
            toks.append((m.lastgroup, m.group(m.lastgroup)))
        self.toks, self.i, self.sheet = toks, 0, sheet
        v = self.expr()
        if self.i != len(toks):
            raise ValueError("nadmiarowe znaki w formule: " + formula)
        return v

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else (None, None)

    def take(self, val=None):
        t = self.toks[self.i]
        if val is not None and t[1] != val:
            raise ValueError("oczekiwano %s" % val)
        self.i += 1
        return t

    def expr(self):
        a = self.concat()
        while self.peek()[1] in ("=", "<>", ">", "<", ">=", "<="):
            op = self.take()[1]
            b = self.concat()
            a = self.compare(a, b, op)
        return a

    def compare(self, a, b, op):
        self.check(a), self.check(b)
        a = 0 if a is None else a
        b = 0 if b is None else b
        if isinstance(a, str) != isinstance(b, str):
            raise TypeError("porównanie tekstu z liczbą")
        return {"=": a == b, "<>": a != b, ">": a > b, "<": a < b, ">=": a >= b, "<=": a <= b}[op]

    def concat(self):
        a = self.add()
        while self.peek()[1] == "&":
            self.take()
            b = self.add()
            a = self.text(a) + self.text(b)
        return a

    def text(self, v):
        self.check(v)
        if v is None:
            return ""
        if isinstance(v, float) and v.is_integer():
            return str(int(v))
        return str(v)

    def add(self):
        a = self.mul()
        while self.peek()[1] in ("+", "-"):
            op = self.take()[1]
            b = self.mul()
            a = self.num(a) + self.num(b) if op == "+" else self.num(a) - self.num(b)
        return a

    def mul(self):
        a = self.unary()
        while self.peek()[1] in ("*", "/"):
            op = self.take()[1]
            b = self.unary()
            if op == "*":
                a = self.num(a) * self.num(b)
            else:
                d = self.num(b)
                if d == 0:
                    raise FErr("#DZIEL/0!")
                a = self.num(a) / d
        return a

    def unary(self):
        if self.peek()[1] == "-":
            self.take()
            return -self.num(self.unary())
        return self.atom()

    def check(self, v):
        if isinstance(v, FErr):
            raise v

    def num(self, v):
        self.check(v)
        if v is None:
            return 0
        if isinstance(v, bool):
            return int(v)
        if isinstance(v, str):
            raise TypeError("tekst w działaniu")
        return v

    def atom(self):
        kind, val = self.take()
        if kind == "num":
            return float(val)
        if kind == "str":
            return val[1:-1].replace('""', '"')
        if kind == "op" and val == "(":
            v = self.expr()
            self.take(")")
            return v
        if kind == "ref":
            return self.ref_values(val, single=True)
        if kind == "fn":
            return self.function(val)
        raise ValueError("nieoczekiwany element: %s" % val)

    def ref_values(self, ref, single=False):
        sheet = self.sheet
        if "!" in ref:
            s, ref = ref.split("!")
            sheet = s.strip("'")
        ref = ref.replace("$", "")
        if ":" in ref:
            a, b = ref.split(":")
            ca, ra = split_ref(a)
            cb, rb = split_ref(b)
            vals = []
            for r in range(ra, rb + 1):
                for c in range(col_num(ca), col_num(cb) + 1):
                    vals.append(self.sub(sheet, col_letter(c) + str(r)))
            return vals
        return self.sub(sheet, ref)

    def sub(self, sheet, ref):
        saved = (self.toks, self.i, self.sheet)
        v = self.value(sheet, ref)
        self.toks, self.i, self.sheet = saved
        return v

    def args_raw(self):
        """Zwraca listę argumentów jako (start, end) pozycji tokenów, bez liczenia."""
        spans, depth, start = [], 0, self.i
        while True:
            kind, val = self.toks[self.i]
            if kind == "fn" or val == "(":
                depth += 1
            elif val == ")":
                if depth == 0:
                    spans.append((start, self.i))
                    self.i += 1
                    return spans
                depth -= 1
            elif val == "," and depth == 0:
                spans.append((start, self.i))
                start = self.i + 1
            self.i += 1

    def eval_span(self, span):
        saved = (self.toks, self.i)
        sub = self.toks[span[0]:span[1]]
        self.toks, self.i = sub, 0
        try:
            v = self.expr()
        finally:
            self.toks, self.i = saved
        return v

    def function(self, name):
        spans = self.args_raw()
        if name == "IFERROR":
            try:
                v = self.eval_span(spans[0])
                self.check(v)
                return v
            except (FErr, ZeroDivisionError, TypeError):
                return self.eval_span(spans[1])
        if name == "IF":
            cond = self.eval_span(spans[0])
            self.check(cond)
            if cond:
                return self.eval_span(spans[1])
            return self.eval_span(spans[2]) if len(spans) > 2 else False
        if name in ("SUM", "COUNT"):
            total, count = 0, 0
            for sp in spans:
                sub = self.toks[sp[0]:sp[1]]
                if len(sub) == 1 and sub[0][0] == "ref" and ":" in sub[0][1]:
                    vals = self.ref_values(sub[0][1])
                else:
                    vals = [self.eval_span(sp)]
                for v in vals:
                    self.check(v)
                    if isinstance(v, (int, float)) and not isinstance(v, bool):
                        total += v
                        count += 1
            return total if name == "SUM" else count
        if name == "ABS":
            return abs(self.num(self.eval_span(spans[0])))
        raise ValueError("nieznana funkcja " + name)

# ---------------------------------------------------------------- budowa skoroszytu


def build(data):
    d = data.get("dane", {})
    miesiace = (data.get("miesiace") or ["Miesiąc 1", "Miesiąc 2", "Miesiąc 3"])[:3]
    zrodla = data.get("zrodla", {})

    # --- Dane
    dane = Sheet("Dane", [58, 15, 15, 15, 16, 60], freeze="B7")
    dane.set("A1", "Rentowność sklepu: dane kwartału", "title")
    dane.set("A2", "Sklep", "label_b")
    dane.set("B2", data.get("sklep", ""), "in_txt")
    dane.set("A3", "Kwartał", "label_b")
    dane.set("B3", data.get("kwartal", ""), "in_txt")
    dane.set("A4", "Wpisuj kwoty netto (bez VAT) w żółte pola. Szare pola liczą się same. Brak danych zostaw puste, nie wpisuj zgadywanych liczb.", "hint")
    dane.set("A6", "Pozycja", "header")
    for c, m in zip(MIESIACE, miesiace):
        dane.set(c + "6", m, "header")
    dane.set("E6", "Kwartał", "header")
    dane.set("F6", "Skąd wziąć / źródło", "header")
    row = 7
    rows = {}
    for tytul, pozycje in SEKCJE:
        dane.set("A%d" % row, tytul, "section")
        for c in KOLUMNY + ["F"]:
            dane.set("%s%d" % (c, row), "", "section")
        row += 1
        for key, label, typ, hint in pozycje:
            rows[key] = row
            dane.set("A%d" % row, label, "label")
            vals = d.get(key) or [None, None, None]
            for c, v in zip(MIESIACE, vals):
                dane.set("%s%d" % (c, row), v, "in_zl" if typ == "zl" else "in_szt")
            dane.set("E%d" % row, "=SUM(B%d:D%d)" % (row, row), "c_zl" if typ == "zl" else "c_szt")
            dane.set("F%d" % row, zrodla.get(key) or hint, "hint")
            row += 1
    dane.set("A%d" % row, "I. Klienci w czasie", "section")
    for c in KOLUMNY + ["F"]:
        dane.set("%s%d" % (c, row), "", "section")
    row += 1
    key, label, hint = ZAM_NA_KLIENTA
    rows[key] = row
    dane.set("A%d" % row, label, "label")
    dane.set("E%d" % row, data.get(key), "in_dec")
    dane.set("F%d" % row, zrodla.get(key) or hint, "hint")

    def D(k, c):
        return "Dane!%s%d" % (c, rows[k])

    # --- Wynik
    wynik = Sheet("Wynik", [52, 15, 15, 15, 16, 34], freeze="B5")
    wynik.set("A1", "Rachunek rentowności: od przychodu do zysku", "title")
    wynik.set("A2", '=IF(Dane!B2="","",Dane!B2&", "&Dane!B3)', "hint")
    wynik.set("A4", "Pozycja", "header")
    for c in MIESIACE:
        wynik.set(c + "4", "=Dane!%s6" % c, "header")
    wynik.set("E4", "Kwartał", "header")
    wynik.set("F4", "Ocena kwartału", "header")
    W = {}

    def suma(keys, c):
        return "+".join(D(k, c) for k in keys)

    linie = [
        ("przychod", "Przychód netto (sprzedaż − rabaty + dostawa − zwroty)", "c_zl_b",
         lambda c: "=%s-%s+%s-%s" % (D("sprzedaz", c), D("rabaty", c), D("dostawa_klient", c), D("zwroty_wartosc", c))),
        ("cogs", "− Koszt sprzedanych towarów (COGS)", "c_zl", lambda c: "=" + D("cogs", c)),
        ("m1", "Marża I stopnia (produktowa)", "c_zl_b", lambda c: "=%s%d-%s%d" % (c, 0, c, 0)),
        ("m1p", "Marża I stopnia w % przychodu", "c_pct", None),
        ("realizacja", "− Realizacja zamówień (kurier, pakowanie, magazyn)", "c_zl", lambda c: "=" + suma(GRUPY["realizacja"], c)),
        ("prowizje", "− Prowizje płatnicze i platformowe", "c_zl", lambda c: "=" + suma(GRUPY["prowizje"], c)),
        ("zwroty_koszt", "− Koszty zwrotów i reklamacji", "c_zl", lambda c: "=" + suma(GRUPY["zwroty_koszt"], c)),
        ("cm2", "Marża II stopnia przed reklamami (CM2)", "c_zl_b", None),
        ("cm2p", "CM2 w % przychodu", "c_pct", None),
        ("reklamy", "− Reklamy płatne", "c_zl", lambda c: "=" + suma(GRUPY["reklamy"], c)),
        ("cm3", "Marża II stopnia po reklamach (CM3)", "c_zl_b", None),
        ("cm3p", "CM3 w % przychodu", "c_pct", None),
        ("stale", "− Koszty stałe", "c_zl", lambda c: "=" + suma(GRUPY["stale"], c)),
        ("ebit", "Zysk operacyjny (EBIT)", "c_zl_b", None),
        ("ebitp", "Marża netto (EBIT w % przychodu)", "c_pct_b", None),
    ]
    r = 5
    for key, label, style, _ in linie:
        W[key] = r
        r += 1

    def w(k, c):
        return "%s%d" % (c, W[k])

    formuly = {
        "m1": lambda c: "=%s-%s" % (w("przychod", c), w("cogs", c)),
        "m1p": lambda c: '=IFERROR(%s/%s,"")' % (w("m1", c), w("przychod", c)),
        "cm2": lambda c: "=%s-%s-%s-%s" % (w("m1", c), w("realizacja", c), w("prowizje", c), w("zwroty_koszt", c)),
        "cm2p": lambda c: '=IFERROR(%s/%s,"")' % (w("cm2", c), w("przychod", c)),
        "cm3": lambda c: "=%s-%s" % (w("cm2", c), w("reklamy", c)),
        "cm3p": lambda c: '=IFERROR(%s/%s,"")' % (w("cm3", c), w("przychod", c)),
        "ebit": lambda c: "=%s-%s" % (w("cm3", c), w("stale", c)),
        "ebitp": lambda c: '=IFERROR(%s/%s,"")' % (w("ebit", c), w("przychod", c)),
    }
    for key, label, style, f in linie:
        rr = W[key]
        wynik.set("A%d" % rr, label, "label_b" if style.endswith("_b") else "label")
        fn = formuly.get(key) or f
        for c in KOLUMNY:
            wynik.set("%s%d" % (c, rr), fn(c), style)
        wynik.set("F%d" % rr, "", "c_txt")

    def ocena(expr, warunki):
        """warunki: [(próg, tekst), ...] malejąco, ostatni tekst bez progu."""
        body = '"%s"' % warunki[-1]
        for prog, txt in reversed(warunki[:-1]):
            body = 'IF(%s>=%s,"%s",%s)' % (expr, prog, txt, body)
        return '=IFERROR(%s,"")' % body

    E = lambda k: "E%d" % W[k]
    wynik.set("F%d" % W["m1p"], ocena("%s/%s" % (E("m1"), E("przychod")), [(0.4, "dobra marża produktowa"), (0.25, "niska marża produktowa"), "bardzo niska marża produktowa"]), "c_txt")
    wynik.set("F%d" % W["cm3p"], ocena("%s/%s" % (E("cm3"), E("przychod")), [(0.0001, "sprzedaż z reklamami zarabia"), "sprzedaż z reklamami traci"]), "c_txt")
    wynik.set("F%d" % W["ebitp"], ocena("%s/%s" % (E("ebit"), E("przychod")), [(0.15, "zdrowo: 15% i więcej"), (0.05, "do poprawy"), (0, "na granicy zera"), "strata"]), "c_txt")
    r = W["ebitp"] + 2
    wynik.set("A%d" % r, "Marża I: ile zostaje ze sprzedaży po zapłaceniu za towar. CM2: ile zostaje po kosztach każdego zamówienia. CM3: ile zostaje po reklamach. EBIT: wynik firmy po kosztach stałych. W zdrowym, rosnącym sklepie EBIT to zwykle 15% przychodu albo więcej.", "hint")

    # --- Wskaźniki
    wsk = Sheet("Wskaźniki", [52, 15, 15, 15, 16, 46], freeze="B5")
    wsk.set("A1", "Wskaźniki do obserwacji", "title")
    wsk.set("A2", '=IF(Dane!B2="","",Dane!B2&", "&Dane!B3)', "hint")
    wsk.set("A4", "Wskaźnik", "header")
    for c in MIESIACE:
        wsk.set(c + "4", "=Dane!%s6" % c, "header")
    wsk.set("E4", "Kwartał", "header")
    wsk.set("F4", "Ocena kwartału", "header")

    def W2(k, c):
        return "Wynik!%s%d" % (c, W[k])

    zam = lambda c: D("zamowienia", c)
    marketing = lambda c: "(%s+%s+%s)" % (W2("reklamy", c), D("agencja", c), D("narzedzia_marketing", c))
    cm2_zam = lambda c: "%s/%s" % (W2("cm2", c), zam(c))
    cac = lambda c: "%s/%s" % (W2("reklamy", c), D("nowi_klienci", c))
    ltv = lambda c: "%s*Dane!$E$%d" % (cm2_zam(c), rows["zam_na_klienta"])
    wskazniki = [
        ("aov", "Średnia wartość koszyka netto (AOV)", "c_zl", lambda c: '=IFERROR(%s/%s,"")' % (W2("przychod", c), zam(c)), None),
        ("zam", "Liczba zamówień", "c_szt", lambda c: "=" + zam(c), None),
        ("rr", "Zwroty: % zamówień", "c_pct", lambda c: '=IFERROR(%s/%s,"")' % (D("zamowienia_zwrot", c), zam(c)), None),
        ("rrv", "Zwroty: % wartości sprzedaży", "c_pct", lambda c: '=IFERROR(%s/(%s-%s),"")' % (D("zwroty_wartosc", c), D("sprzedaz", c), D("rabaty", c)), None),
        ("udzial", "Reklamy w % przychodu", "c_pct", lambda c: '=IFERROR(%s/%s,"")' % (W2("reklamy", c), W2("przychod", c)), None),
        ("konw", "Konwersja: zamówienia / użytkownicy", "c_pct", lambda c: '=IFERROR(%s/%s,"")' % (zam(c), D("uzytkownicy", c)), None),
        ("mkt", "Cały marketing: reklamy + agencja + narzędzia", "c_zl", lambda c: "=" + marketing(c)[1:-1], None),
        ("mer", "MER: przychód netto / cały marketing", "c_x", lambda c: '=IFERROR(%s/%s,"")' % (W2("przychod", c), marketing(c)), None),
        ("poas", "POAS: marża CM2 / reklamy", "c_x", lambda c: '=IFERROR(%s/%s,"")' % (W2("cm2", c), W2("reklamy", c)),
         lambda: ocena("Wynik!E%d/Wynik!E%d" % (W["cm2"], W["reklamy"]), [(1, "reklamy zarabiają (POAS 1 i więcej)"), "reklamy kosztują więcej, niż zostawiają"])),
        ("maxcpa", "Max CPA: marża CM2 na zamówienie (tyle reklama może kosztować za zamówienie, żeby wyjść na zero)", "c_zl", lambda c: '=IFERROR(%s,"")' % cm2_zam(c), None),
        ("beroas", "Próg ROAS netto (poniżej reklama traci)", "c_x", lambda c: '=IFERROR(%s/%s,"")' % (W2("przychod", c), W2("cm2", c)), None),
        ("cac", "CAC: reklamy / nowi klienci", "c_zl", lambda c: '=IFERROR(%s,"")' % cac(c), None),
        ("pierwszy", "Wynik pierwszego zamówienia nowego klienta (Max CPA − CAC)", "c_zl", lambda c: '=IFERROR(%s-%s,"")' % (cm2_zam(c), cac(c)),
         lambda: ocena("%s-%s" % (cm2_zam("E"), cac("E")), [(0, "zarabiasz już na pierwszym zamówieniu"), "zwrot dopiero z kolejnych zamówień"])),
        ("ltv", "LTV: marża CM2 z klienta w 12 miesięcy", "c_zl", lambda c: '=IFERROR(IF(Dane!$E$%d=0,"",%s),"")' % (rows["zam_na_klienta"], ltv(c)), None),
        ("ltvcac", "LTV : CAC", "c_x", lambda c: '=IFERROR(IF(Dane!$E$%d=0,"",%s/(%s)),"")' % (rows["zam_na_klienta"], ltv(c), cac(c)),
         lambda: '=IFERROR(IF(Dane!$E$%d=0,"brak liczby zamówień na klienta",%s),"")' % (rows["zam_na_klienta"], ocena("%s/(%s)" % (ltv("E"), cac("E")), [(3, "zdrowo: 3 i więcej"), (1, "klient się zwraca, ale słabo"), "klient się nie zwraca"])[len('=IFERROR('):-len(',"")')])),
        ("prog", "Przychód potrzebny do pokrycia kosztów stałych (przy obecnej marży CM3)", "c_zl",
         lambda c: '=IFERROR(IF(%s/%s>0,%s/(%s/%s),"brak: po reklamach nic nie zostaje"),"")' % (W2("cm3", c), W2("przychod", c), W2("stale", c), W2("cm3", c), W2("przychod", c)), None),
    ]
    r = 5
    for key, label, style, fn, oc in wskazniki:
        wsk.set("A%d" % r, label, "label")
        for c in KOLUMNY:
            wsk.set("%s%d" % (c, r), fn(c), style)
        wsk.set("F%d" % r, oc() if oc else "", "c_txt")
        r += 1
    r += 1
    for t in [
        "MER pokazuje, ile przychodu daje każda złotówka wydana na cały marketing, niezależnie od tego, co raportują platformy reklamowe.",
        "POAS liczy zysk, a nie obrót: powyżej 1 reklamy zostawiają pieniądze po pokryciu kosztów zamówień.",
        "Max CPA i próg ROAS mówią, ile najwyżej możesz zapłacić za zamówienie z reklamy. Wpisz je do planu kampanii.",
        "CAC jest uproszczony: dzieli wszystkie reklamy przez nowych klientów. Gdy dużo reklam idzie do obecnych klientów, prawdziwy CAC jest niższy.",
        "LTV liczy marżę CM2 z jednego klienta w 12 miesięcy. Zdrowy sklep często wychodzi na zero na pierwszym zamówieniu i zarabia na kolejnych.",
    ]:
        wsk.set("A%d" % r, t, "hint")
        r += 1

    # --- Wnioski
    wn = Sheet("Wnioski", [110])
    wn.set("A1", "Wnioski z kwartału", "title")
    wn.set("A2", '=IF(Dane!B2="","",Dane!B2&", "&Dane!B3)', "hint")
    r = 4
    wnioski = data.get("wnioski") or ["Tu Luka zapisze 3 najważniejsze wnioski i działania na następny kwartał."]
    for t in wnioski:
        wn.set("A%d" % r, t, "wrap")
        r += 1

    # --- Start
    st = Sheet("Start", [110])
    teksty = [
        ("Rentowność sklepu: kwartał z podziałem na miesiące", "title"),
        ("", "default"),
        ("Jak używać", "bold"),
        ("1. Raz na kwartał wpisz w arkuszu Dane liczby z trzech miesięcy. Żółte pola wypełniasz Ty, szare liczą się same.", "wrap"),
        ("2. Arkusz Wynik pokazuje drogę od przychodu do zysku: marża I stopnia, marża II stopnia przed reklamami (CM2) i po reklamach (CM3), zysk operacyjny (EBIT).", "wrap"),
        ("3. Arkusz Wskaźniki pokazuje AOV, zwroty, MER, POAS, Max CPA, CAC i LTV. Arkusz Wnioski: co poprawić w następnym kwartale.", "wrap"),
        ("4. Najwygodniej: w folderze sklepu napisz do Luki „rentowność”. Luka przeprowadzi Cię przez pytania i sam wypełni ten plik.", "wrap"),
        ("", "default"),
        ("Zasady", "bold"),
        ("Wszystkie kwoty netto, bez VAT. Brak danych zostaw puste. Szacunek oznacz w kolumnie „Skąd wziąć”.", "wrap"),
        ("Plik zostaje na Twoim komputerze. Nie wysyłaj go publicznie i nie wklejaj kwot w społeczności. Do porównań wystarczą procenty.", "wrap"),
        ("Arkusz pokazuje rentowność zarządczą (do decyzji). Rozliczenia podatkowe i księgowe prowadzi księgowa.", "wrap"),
    ]
    for i, (t, s) in enumerate(teksty, 1):
        st.set("A%d" % i, t, s)

    sheets = [st, dane, wynik, wsk, wn]
    calc = Calc(sheets)
    return sheets, calc

# ---------------------------------------------------------------- zapis xlsx


def sheet_xml(sheet, calc):
    rows = {}
    for ref, cell in sheet.cells.items():
        c, r = split_ref(ref)
        rows.setdefault(r, []).append((col_num(c), ref, cell))
    out = []
    for r in sorted(rows):
        cells = []
        for _, ref, (kind, val, style) in sorted(rows[r]):
            s = XF_NAMES.index(style)
            if kind == "e":
                cells.append('<c r="%s" s="%d"/>' % (ref, s))
            elif kind == "n":
                cells.append('<c r="%s" s="%d"><v>%s</v></c>' % (ref, s, repr(float(val)) if isinstance(val, float) else val))
            elif kind == "s":
                cells.append('<c r="%s" s="%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (ref, s, escape(val)))
            else:
                v = calc.value(sheet.name, ref)
                f = escape(val)
                if isinstance(v, bool):
                    cells.append('<c r="%s" s="%d" t="b"><f>%s</f><v>%d</v></c>' % (ref, s, f, int(v)))
                elif isinstance(v, (int, float)):
                    cells.append('<c r="%s" s="%d"><f>%s</f><v>%s</v></c>' % (ref, s, f, repr(float(v))))
                elif isinstance(v, FErr):
                    cells.append('<c r="%s" s="%d" t="e"><f>%s</f><v>#DIV/0!</v></c>' % (ref, s, f))
                else:
                    cells.append('<c r="%s" s="%d" t="str"><f>%s</f><v>%s</v></c>' % (ref, s, f, escape(v or "")))
        out.append('<row r="%d">%s</row>' % (r, "".join(cells)))
    cols = "".join('<col min="%d" max="%d" width="%s" customWidth="1"/>' % (i, i, w) for i, w in enumerate(sheet.widths, 1))
    view = '<sheetView workbookViewId="0"%s>' % (' tabSelected="1"' if sheet.name == "Start" else "")
    if sheet.freeze:
        c, r = split_ref(sheet.freeze)
        view += '<pane xSplit="%d" ySplit="%d" topLeftCell="%s" activePane="bottomRight" state="frozen"/>' % (col_num(c) - 1, r - 1, sheet.freeze)
    view += "</sheetView>"
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            '<sheetViews>%s</sheetViews><sheetFormatPr defaultRowHeight="15"/><cols>%s</cols>'
            '<sheetData>%s</sheetData><pageMargins left="0.5" right="0.5" top="0.75" bottom="0.75" header="0.3" footer="0.3"/>'
            '<pageSetup orientation="landscape" fitToHeight="0"/></worksheet>') % (view, cols, "".join(out))


def write_xlsx(path, sheets, calc):
    n = len(sheets)
    ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/>'
          '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
          '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
          + "".join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' % i for i in range(1, n + 1))
          + '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
          '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
          '</Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
            '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
            '</Relationships>')
    core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>Rentowność sklepu</dc:title><dc:creator>Luka</dc:creator></cp:coreProperties>')
    app = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
           '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Luka</Application></Properties>')
    wb = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
          '<bookViews><workbookView activeTab="0"/></bookViews><sheets>'
          + "".join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (escape(s.name), i, i) for i, s in enumerate(sheets, 1))
          + '</sheets><calcPr calcId="191029" fullCalcOnLoad="1"/></workbook>')
    wbrels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
              '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
              + "".join('<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet%d.xml"/>' % (i, i) for i in range(1, n + 1))
              + '<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>' % (n + 1)
              + '</Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rels)
        z.writestr("docProps/core.xml", core)
        z.writestr("docProps/app.xml", app)
        z.writestr("xl/workbook.xml", wb)
        z.writestr("xl/_rels/workbook.xml.rels", wbrels)
        z.writestr("xl/styles.xml", styles_xml())
        for i, s in enumerate(sheets, 1):
            z.writestr("xl/worksheets/sheet%d.xml" % i, sheet_xml(s, calc))


def podsumowanie(calc):
    """Kluczowe liczby kwartału do sprawdzenia w rozmowie (wypisywane na ekran)."""
    out = {}
    for name in ("Wynik", "Wskaźniki"):
        sheet = calc.sheets[name]
        for ref, cell in sorted(sheet.cells.items(), key=lambda x: split_ref(x[0])[1]):
            c, r = split_ref(ref)
            if c == "A" and r >= 5 and cell[0] == "s":
                v = calc.value(name, "E%d" % r)
                if v not in (None, "") and not isinstance(v, FErr):
                    out[cell[1]] = round(v, 4) if isinstance(v, float) else v
    return out


def main(argv):
    if len(argv) == 1:
        data, out = {}, "szablon-rentownosci.xlsx"
    elif len(argv) == 3:
        with open(argv[1], encoding="utf-8") as f:
            data = json.load(f)
        out = argv[2]
    else:
        print(__doc__)
        return 1
    sheets, calc = build(data)
    write_xlsx(out, sheets, calc)
    print("Zapisano:", out)
    for k, v in podsumowanie(calc).items():
        print(" -", k + ":", v)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
