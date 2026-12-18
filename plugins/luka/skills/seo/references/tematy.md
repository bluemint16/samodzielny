# Krok 1. Tematy na blog, które prowadzą do produktów

Cel: 10 tematów z dowodem, 3 polecane, 1 wybrany. Blog sklepu ma pomagać w wyborze produktu, a nie zbierać przypadkowy ruch.

## 1. Zbierz materiał (sam)

Z przeglądu danych (`references/dane.md`) weź:
- 3–10 najważniejszych produktów lub kategorii,
- pytania i obawy klientów, dosłownie,
- frazy z Search Console, zwłaszcza brzmiące jak pytanie i takie, dla których sklep nie ma dobrej strony,
- tematy z `wyniki/social-media/` (radar) i `wyniki/seo/frazy_*`,
- istniejące wpisy na blogu i kategorie ze strony sklepu.

Możesz wyszukać w internecie, o co ludzie pytają w tej kategorii (fora, poradniki, opinie). Zapisuj adres źródła.

## 2. Ułóż 10 tematów

Rodzaje, które są najbliżej zakupu:
- **wybór:** "jaki [produkt] do [sytuacja]",
- **porównanie:** "[A] czy [B] dla [osoba]",
- **dopasowanie:** rozmiar, kompatybilność, prezent dla konkretnej osoby,
- **obawa:** "czy [produkt] [robi coś, czego klient się boi]",
- **użycie i pielęgnacja:** "jak dbać o", "jak używać",
- **problem:** objaw, który rozwiązuje produkt.

Co najmniej 6 z 10 tematów to wybór, porównanie, dopasowanie albo obawa. Pomiń tematy ogólne ("historia...", "trendy..."), chyba że dane sklepu pokazują popyt.

Każdy temat musi mieć produkt albo kategorię, do których prowadzi. Nie ma takiej strony? Temat odpada.

## 3. Oceń 0–3

| Kryterium | 0 | 3 |
|---|---|---|
| **Zakup** | sama ciekawość | klient wybiera konkretny produkt |
| **Produkt** | niedostępny albo nieopłacalny | dostępny, sprzedaje się albo ma dobrą marżę |
| **Własna wiedza** | każdy napisałby to samo | sklep ma własne zdjęcia, testy, doświadczenie, pytania klientów |
| **Dowód popytu** | brak, to hipoteza | liczby z Search Console lub narzędzia albo wiele pytań klientów |

Razem 0–12. Przy "Dowód popytu" podaj plik albo adres. Jedno pytanie klienta to 1, kilka podobnych to 2. Brak danych o marży lub stanie: najwyżej 1 w "Produkt" i dopisek `BRAK DANYCH`.

## 4. Sprawdź, czy sklep nie ma już takiej strony

Dwie strony na ten sam temat konkurują ze sobą. Jest podobny wpis albo kategoria z tym samym celem? Wpisz "popraw istniejącą" zamiast "nowy wpis". Poprawa zwykle daje efekt szybciej.

## 5. Pokaż i poleć

```text
10 tematów dla [sklep], ułożonych według szans na sprzedaż:

| | Temat | Prowadzi do | Dowód | Ocena |
...

Polecam 3:
1. [temat]: [dlaczego, jedno zdanie oparte na danych]
2. ...
3. ...

Zacząłbym od numeru 1. Napisz "OK" albo numer innego tematu.
```

## 6. Zapisz

`wyniki/seo/tematy_[RRRR-MM-DD].md`:

```markdown
# Tematy na blog, [data]
Wybrany temat: [temat] (status: wybrany)

| Nr | Temat | Pytanie klienta (dosłownie) | Prowadzi do (adres) | Nowy / popraw istniejący | Zakup | Produkt | Wiedza | Popyt | Razem | Źródła | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|

## Czego nie wiem
- [np. brak liczby wyszukiwań]
```

Temat sezonowy? Dopisz, kiedy ma być gotowy. Wpis potrzebuje czasu, więc na sezon publikuj kilka tygodni wcześniej, a nie w jego trakcie.

Od razu przejdź do kroku 2 (`references/ai.md`, część A).
