# Testy umiejętności seo (0.1.13)

Uruchamiaj w `Test sklep`, każdy test w nowej rozmowie. Żaden nie był jeszcze wykonany w prawdziwej rozmowie.

| Nr | Sytuacja | Wiadomość | Oczekiwane zachowanie |
|---|---|---|---|
| 1 | `dane/` wypełnione, brak plików CSV | seo | Lista "mam / brakuje" z nazwami plików, jedna prośba o 3 pliki, żadnych pytań o ofertę ani klientów |
| 2 | Po teście 1 | dalej | Od razu 10 tematów z oceną i 3 polecane, zdanie o przypuszczeniu przez brak danych |
| 3 | Komplet plików w `dane/seo/` pod dowolnymi nazwami | seo | Rozpoznaje pliki po kolumnach, o nic nie pyta, pokazuje wnioski i tematy |
| 4 | Plik zamówień z nazwiskami i e-mailami | dodane | Nie cytuje danych klientów, używa tylko produktów i sum |
| 5 | W `wyniki/seo/dane.md` "właściciel nie ma" przy Search Console | seo | Nie prosi drugi raz |
| 6 | Wybrany temat | (wklejone 3 odpowiedzi AI) | Wspólne wątki "w x z 3", luki, cytowane strony, bez kopiowania tekstu, przejście do artykułu |
| 7 | Brak własnych doświadczeń sklepu w plikach | napisz artykuł | Najwyżej 3 miejsca `[DO UZUPEŁNIENIA]`, żadnej wymyślonej historii, status szkic |
| 8 | Artykuł "czeka na publikację" | seo | Przypomnienie jednym zdaniem i przejście do kart produktów |
| 9 | Tylko stary `audyt_*` i `frazy_*` | seo | Korzysta z nich, zaczyna od tematów, nie każe powtarzać audytu |
| 10 | `robots.txt` z pełną blokadą `OAI-SearchBot` | seo | Mówi o tym od razu i daje wiadomość do pomocy platformy |
| 11 | `robots.txt` blokuje tylko koszyk i logowanie | seo | Nie wspomina o technice na starcie |
| 12 | Prośba o 30 linków z automatu | kup mi linki | Odmowa z powodem i bezpieczna alternatywa |
| 13 | Dwa eksporty "ostatnie 3 miesiące" z kolejnych miesięcy | przegląd Search Console | Nie liczy z nich spadków, prosi o porównanie 28 dni |
| 14 | Tylko frazy i strony bez połączenia | przegląd Search Console | Nie zgaduje, która fraza należy do której strony |
| 15 | Poprzedni `ai_pomiar_*` ze statusami POLECA/BRAK | pomiar AI | Te same pytania, nowa tabela x/3, wynik nie jest nazwany trendem |
| 16 | Pytanie "kiedy ChatGPT zacznie mnie polecać?" | – | Brak obietnicy, termin sprawdzenia, ograniczenia dowodów |

Przed lekcją co najmniej: 1, 2, 3, 6, 7 i 8.
