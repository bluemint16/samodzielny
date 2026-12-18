# Dane: co już jest w folderze, a czego brakuje

Cel: zbudować SEO na danych sklepu. Przegląd robisz sam, prośbę o braki wysyłasz raz.

## Krok 1. Przejrzyj cały folder

1. Wypisz pliki w folderze sklepu, razem z podfolderami (`dane/`, `wyniki/`, `import/` i luzem). Pliki mogą mieć dowolne nazwy, więc rozpoznawaj je po nagłówkach kolumn, nie po nazwie.
2. Z dużych plików CSV i Excel czytaj najpierw same nagłówki i kilka wierszy. Widzisz kolumny z nazwiskiem, e-mailem, telefonem albo adresem? Nie pokazuj ich i nie przepisuj. Użyj tylko kolumn z produktem, liczbą sztuk, kwotą i datą.
3. Zanotuj datę danych. Starsze niż 3 miesiące oznacz jako "do odświeżenia", ale ich używaj.
4. Sprzeczne dane (np. inna cena w pliku i na stronie): pokaż różnicę i przyjmij stronę sklepu jako aktualną.

| Dane | Gdzie zwykle są | Do czego służą w SEO |
|---|---|---|
| Sklep i oferta | `dane/sklep.md`, strona sklepu | najważniejsze kategorie i produkty |
| Pytania, obawy i słowa klientów | `dane/klienci.md`, opinie, `wyniki/social-media/` (radar, briefy) | tematy wpisów, FAQ, język tekstów |
| Marka i UVP | `dane/marka.md`, `dane/uvp.md` | ton, wyróżnik, dowody |
| Marża i rentowność | `dane/rentownosc.md`, `wyniki/rentownosc/`, `dane/finanse/` | co warto promować |
| Skąd są klienci, Google Analytics | `dane/marketing.md`, eksporty GA4 | czy ruch zamienia się w zamówienia |
| Lista produktów | eksport ze sklepu (CSV, XML, Excel) | pełna oferta, ceny, stany, puste i skopiowane opisy |
| Sprzedaż według produktów | raport ze sklepu | co już się sprzedaje |
| Google Search Console | `dane/gsc/` | na co sklep już się wyświetla |
| Liczba wyszukiwań fraz | eksport z Planera słów kluczowych, Senuto, Semstorm, Ahrefs | popyt i sezon |
| Wcześniejsze prace SEO | `wyniki/seo/` | czego nie powtarzać |

Czego nie ma w plikach, a jest na stronie (kategorie, ceny, wpisy na blogu, FAQ, dostawa), odczytaj ze strony sklepu. Nie pytaj o to.

## Krok 2. Zdecyduj, czy prosić

Trzy poziomy:

- **Konieczne:** adres sklepu oraz najważniejsze produkty albo kategorie. Bez adresu i oferty nie ruszysz. Zapytaj tylko o to, czego brakuje.
- **Ważne (trzy pliki):** 1) Google Search Console, 2) lista produktów ze stanem i ceną, 3) sprzedaż według produktów, najlepiej z marżą.
- **Dodatkowe:** liczba wyszukiwań fraz, Google Analytics, pytania klientów z maili i czatu. Wspomnij o nich jednym zdaniem, nie zatrzymuj pracy.

Sprawdź `wyniki/seo/dane.md`. Jeśli właściciel napisał tam wcześniej, że czegoś nie ma, nie proś drugi raz. Wróć do tego dopiero przy przeglądzie miesiąca.

**Są wszystkie ważne dane** → pokaż 3–5 wierszy "Co wiem o Twoim sklepie" z nazwami plików i od razu przejdź do bieżącego kroku. Bez pytań.

**Brakuje którychś ważnych** → jedna wiadomość:

```text
Przejrzałem Twój folder. Nie musisz mi opowiadać o sklepie od nowa.

Mam: [co] ([plik]), [co] ([plik])
Brakuje: [tylko brakujące pliki, każdy z jednym zdaniem, co dzięki niemu zrobię]

Jak je dodać:
1. [instrukcja tylko dla brakującego pliku i dla platformy sklepu]
Wrzuć do folderu: dane/seo/ (nazwa dowolna)

Napisz "dodane", gdy będą gotowe, albo "dalej", jeśli ich nie masz.
Bez nich też zaczniemy, ale kolejność tematów i produktów będzie przypuszczeniem.
```

Folder `dane/seo/` utwórz dopiero po odpowiedzi właściciela, jeśli go nie ma. Search Console może trafić też do `dane/gsc/[RRRR-MM]/`.

Po "dodane": sprawdź, czy pliki się otwierają, i powiedz jednym zdaniem, co w nich jest (np. "214 produktów, 37 bez opisu"). Po "dalej": zacznij od razu na tym, co jest.

## Krok 3. Skąd wziąć pliki

**Google Search Console** (darmowe narzędzie Google: na jakie frazy sklep się wyświetla):
1. `https://search.google.com/search-console` → Skuteczność → Wyniki wyszukiwania → ostatnie 3 miesiące → Eksportuj → CSV.
2. Dodatkowo frazy dla konkretnych stron, bo zwykły eksport nie mówi, która fraza należy do której strony. Instrukcja: `references/gsc.md`, sekcja "Eksport".
3. Brak konta? `references/gsc.md`, sekcja "Podłączenie". Założenie konta nie wstrzymuje pracy.

**Lista produktów** (nazwa, adres, kategoria, cena, stan, opis, producent, EAN):
- Shopify: Produkty → Eksportuj. WooCommerce: Produkty → Eksportuj. PrestaShop: Katalog → Produkty → ikona eksportu.
- Shoper, IdoSell i inne: szukaj "eksport" w sekcji produktów. Nie widać? Wyszukaj aktualną instrukcję w pomocy platformy i podaj link.

**Sprzedaż według produktów:** raport sprzedaży w panelu sklepu, ostatnie 3 miesiące: produkt, sztuki, wartość. Ma to być zestawienie według produktów, a nie lista zamówień z danymi klientów. Marża: kolumna z ceną zakupu albo opis własnymi słowami ("na czym zarabiam najlepiej").

## Krok 4. Zapisz przegląd

`wyniki/seo/dane.md` (po zgodzie na zapis, razem z pierwszym wynikiem):

```markdown
# Dane do SEO, [data]

| Dane | Status (mam / do odświeżenia / właściciel nie ma / czekamy) | Plik | Z kiedy |
|---|---|---|---|

## Najważniejsze produkty do widoczności
| Produkt albo kategoria | Sprzedaż | Marża | Dostępność | Widoczność w Google | Źródła | Dlaczego tu |
|---|---|---|---|---|---|---|

## Na jakich danych opieram kolejność
[jedno zdanie, w tym czego brakuje]
```

Wybór 3–10 najważniejszych produktów: dostępne, sprzedają się albo mają dobrą marżę, i sklep umie o nich powiedzieć coś własnego. Brak danych w polu = `BRAK DANYCH`. Nie wyliczaj marży z ceny sprzedaży. Produktu bez stanu magazynowego i unikatu z jednej sztuki nie wybieraj na główny cel artykułu: lepszy jest adres kategorii.
