# Krok 3. Artykuł na blog sklepu

Cel: wpis, który najlepiej odpowiada na pytanie klienta, zawiera wiedzę, której nie ma konkurencja, i prowadzi do produktu. Jeden wpis naraz.

**Sklep nie ma bloga?** Sprawdź, czy platforma go oferuje. Jeśli nie, przygotuj ten sam materiał jako poradnik pod listą produktów w kategorii (skrócony) albo jako zwykłą podstronę poradnika. Nie wstrzymuj pracy i nie każ zakładać osobnej strony.

## 1. Zbierz wejście

- temat z `tematy_*.md`, analiza z `odpowiedzi-ai_*.md` (jeśli jest),
- `dane/marka.md`, `dane/uvp.md`, `dane/klienci.md`,
- karty produktów, do których wpis prowadzi (aktualna cena, dostępność, fakty ze strony),
- własne materiały sklepu: zdjęcia, testy, odpowiedzi na maile, opinie.

Czego brakuje do wiedzy własnej, oznacz w szkicu jako `[DO UZUPEŁNIENIA: konkretne pytanie]`, najwyżej 3 takie miejsca. Nie przeprowadzaj osobnego wywiadu.

## 2. Plan wpisu

Pokaż krótko i od razu pisz dalej (właściciel może przerwać):
- główna fraza i pytanie klienta,
- H1 i 4–7 nagłówków H2; nagłówek to pytanie albo konkretna odpowiedź,
- co dajemy, czego nie ma w odpowiedziach AI i u konkurencji,
- dokąd linkujemy: 1 kategoria i 1–3 produkty.

## 3. Napisz

Układ:
1. **Odpowiedź od razu:** 2–4 zdania, które odpowiadają na pytanie z tytułu i mają sens po wyjęciu z tekstu.
2. **Jak wybrać:** kryteria, od najważniejszego. Każda sekcja zaczyna się od odpowiedzi, potem wyjaśnienie i przykład.
3. **Tabela:** te same kryteria dla każdej opcji, kolumna "dla kogo".
4. **Z naszego doświadczenia:** co sklep widzi u klientów, co radzi, kiedy odradza. To jest część, której AI nie ma skąd wziąć.
5. **Polecane produkty:** 1–3, z powodem i "nie dla kogo".
6. **FAQ:** 3–5 prawdziwych pytań, krótkie odpowiedzi.
7. **Autor i data aktualizacji:** prawdziwa osoba ze sklepu i jedno zdanie, skąd zna temat.

Długość wynika z pytania. Nie rozciągaj tekstu dla liczby słów.

Główna fraza naturalnie w: adresie wpisu, tytule strony, H1 i pierwszym akapicie. W H2 i opisie zdjęcia tylko wtedy, gdy pasuje. Opis zdjęcia mówi, co na nim jest.

Zasady treści:
- odpowiedzi AI i teksty konkurencji służą do analizy, nie do kopiowania ani parafrazowania,
- liczby i twierdzenia z zewnątrz mają link do pierwotnego źródła, które otworzyłeś,
- nie używaj cudzych zdjęć; poproś o 1–3 własne,
- usuń ogólniki ("w dzisiejszych czasach", "wysoka jakość", "idealny wybór dla każdego").

## 4. Kontrola przed pokazaniem

- [ ] Pierwszy akapit odpowiada na pytanie.
- [ ] Każdy fakt ma źródło w plikach, w sklepie albo link.
- [ ] Jest co najmniej jedna rzecz z własnego doświadczenia sklepu albo wyraźne `[DO UZUPEŁNIENIA]`.
- [ ] Linki prowadzą do istniejących, dostępnych produktów (sprawdź adresy).
- [ ] Jest uczciwe "dla kogo nie".
- [ ] Ton zgodny z `dane/marka.md`, bez słów zakazanych.
- [ ] Brak obietnic zdrowotnych i prawnych bez podstaw.
- [ ] Wpis nie powiela istniejącej strony sklepu.

## 5. Zapis i publikacja

`wyniki/seo/artykuly/[nazwa-wpisu].md`:

```markdown
# [Tytuł]
Status: szkic / czeka na publikację / opublikowany
Temat: [...] | Główna fraza: [...] | Data: [...]
Adres wpisu: /[krotki-adres-bez-polskich-znakow]
Adres po publikacji: [...]

## Tytuł strony (title)
## Opis meta
## Treść
## Zdjęcia i ich opisy (alt)
## Linki z innych stron sklepu do tego wpisu
- [kategoria albo produkt]: [zdanie z linkiem do wklejenia]
## Źródła faktów
```

Ma `[DO UZUPEŁNIENIA]` → status `szkic`. Poproś właściciela o te odpowiedzi w jednej wiadomości, własnymi słowami. Po uzupełnieniu status `czeka na publikację`.

Powiedz właścicielowi:
1. Przeczytaj na głos i popraw zdania, których byś nie powiedział.
2. Dodaj własne zdjęcie i opublikuj (miejsce w panelu: `references/platformy.md`).
3. Wklej link do wpisu w kategorii i w produktach, które wymieniłem.
4. W Search Console wklej adres wpisu w górne pole i kliknij "Poproś o zindeksowanie". To bezpłatne. Nie gwarantuje zaindeksowania ani cytowania.
5. Wróć i wklej adres wpisu.

Po otrzymaniu adresu: otwórz stronę, sprawdź tytuł, linki i brak `[DO UZUPEŁNIENIA]`, zmień status na `opublikowany`, dopisz wiersz w `dziennik-zmian.md`. Zaproponuj wykorzystanie wpisu w social mediach: "napisz: socialmedia". Następny krok: produkty (`references/strony.md`).

## Odświeżenie starego wpisu

Ma pierwszeństwo przed nowym, gdy wpis już wyświetla się w Google. Zachowaj adres. Popraw odpowiedź na początku, nieaktualne fakty, tabelę, linki do produktów. Datę aktualizacji zmień tylko wtedy, gdy treść naprawdę się zmieniła.
