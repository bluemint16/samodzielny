# Przegląd miesiąca z Google Search Console

Google Search Console (w skrócie GSC) to darmowe narzędzie Google. Pokazuje, na jakie frazy sklep wyświetla się w Google, ile osób klika i na jakiej pozycji jest strona. Bez tych danych zgadujemy, z nimi decydujemy.

## Podłączenie (jeśli właściciel jeszcze nie ma)

Poprowadź krok po kroku, jedno polecenie naraz:
1. Wejdź na `https://search.google.com/search-console` i zaloguj się kontem Google firmy.
2. Dodaj usługę typu "Domena" (wymaga dodania wpisu DNS u dostawcy domeny) albo "Prefiks URL" (prostsze, np. przez tag HTML albo Google Analytics).
3. Sprawdź, czy platforma sklepu ma prostą drogę weryfikacji (`references/platformy.md`).
4. Po weryfikacji dodaj mapę strony: menu Mapy witryn, wpisz adres mapy (np. `sitemap.xml`).
5. Dane zaczną się zbierać od tego dnia. Pierwszy sensowny przegląd za około 4 tygodnie.

## Eksport

Daj właścicielowi tylko te części, których brakuje. Pliki trafiają do `dane/gsc/[RRRR-MM]/`.

**A. Obraz ogólny (na start):** Skuteczność → Wyniki wyszukiwania → ostatnie 3 miesiące → Eksportuj → CSV.

**B. Porównanie (co miesiąc):** ten sam raport → zakres dat → Porównaj → ostatnie 28 dni z poprzednim okresem → Eksportuj. Okresy nie mogą się nakładać. Dwa eksporty "ostatnie 3 miesiące" zrobione miesiąc po miesiącu mają wspólne dwa miesiące, więc nie licz z nich spadków. Sklep sezonowy: dodatkowo to samo 28 dni rok wcześniej.

**C. Frazy dla konkretnej strony:** zwykły eksport ma osobno frazy i osobno strony, bez połączenia. Dla 3–5 najważniejszych adresów: zakładka Strony → kliknij adres (pojawi się filtr) → zakładka Zapytania → Eksportuj. Nazwij plik lub folder nazwą strony, np. `strona_bransoletki`.

Pliki rozpoznawaj po zawartości: nazwy zależą od języka konta. Eksport pokazuje najwyżej 1000 wierszy, a Google ukrywa część rzadkich fraz, więc suma fraz nie musi się zgadzać z sumą strony.

## Analiza

Wczytaj pliki i policz na nich, nie na oko. Frazę przypisuj do strony tylko na podstawie eksportu C. Nie masz go? Napisz "nie wiem, która strona wyświetla się na tę frazę" i poproś o eksport C dla tego jednego adresu.

Kolejność zadań ustalaj także według sprzedaży, marży i dostępności z `wyniki/seo/dane.md`: fraza dla produktu, którego nie ma w magazynie, nie jest szybką wygraną.

Pokaż wyniki w 4 grupach:

1. **Szybkie wygrane**: frazy na pozycjach około 4–20 z dużą liczbą wyświetleń. Strona jest blisko pierwszej strony wyników. Poprawa istniejącej strony (`references/strony.md`) daje tu najszybszy efekt.
2. **Wyświetlenia bez kliknięć**: dużo wyświetleń, bardzo niski CTR (procent osób, które kliknęły). Zwykle tytuł albo opis meta nie przekonuje. Zaproponuj nowe wersje.
3. **Nowe tematy**: frazy, na które sklep się wyświetla, choć nie ma dla nich dobrej strony. Kandydaci na wpis albo podkategorię (`references/tematy.md`).
4. **Spadki**: strony, które straciły kliknięcia w eksporcie B. Najpierw sprawdź sezon, dostępność produktu i zmiany z `dziennik-zmian.md`.

## Kontrola konkurencji własnych stron

Zanim zaproponujesz nową stronę na frazę, sprawdź, czy sklep już ma stronę, która się na nią wyświetla (w GSC: filtr zapytania, zakładka Strony; albo w Google: `site:adres-sklepu fraza`). Jeśli tak, popraw tę stronę zamiast tworzyć drugą, bo dwie strony na ten sam temat konkurują ze sobą.

## Wynik

Zapisz `wyniki/seo/przeglad_[RRRR-MM].md`:

```markdown
# Przegląd SEO, [miesiąc]

## Liczby miesiąca
Kliknięcia: [ ] (poprzednio [ ]), wyświetlenia: [ ], średnia pozycja: [ ]

## Szybkie wygrane (do poprawy w tym miesiącu)
| Fraza | Strona | Pozycja | Wyświetlenia | Co zrobić |

## Tytuły do zmiany
| Strona | Wyświetlenia | CTR | Nowy tytuł | Nowy opis meta |

## Efekt wcześniejszych zmian (z dziennik-zmian.md)
| Strona | Co zmieniono | Przed | Po | Wniosek |

## Nowe tematy
| Fraza | Czy mamy stronę | Propozycja |

## Spadki
| Strona | Było | Jest | Możliwy powód |

## Plan na miesiąc (najwyżej 3 zadania)
1. ...
```

Najwyżej 3 zadania na miesiąc. Lepiej zrobić 3 niż zaplanować 15. Liczby bierzesz tylko z plików. Nie zaokrąglaj w górę i nie interpretuj jednego miesiąca jako trendu.
