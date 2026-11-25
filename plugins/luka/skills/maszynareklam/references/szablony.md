# Szablony maszyny reklam

## wyniki/maszyna-reklam/dziennik.md

```markdown
# Maszyna reklam: dziennik warsztatu [NAZWA SKLEPU]

Zaczęto: [DATA]. Zaktualizowano: [DATA]

## Zasady dnia
1. Zawsze najpierw zaglądam do dziennika. Wszystko, co powstaje, zapisuję tu pod zwykłymi nazwami.
2. Reklamy, grafiki, wideo, teksty reklam i kampanie prowadzi ekspert Meta Ads (/luka:meta). Zaczyna od zdania „Pracuję jako Twój ekspert Meta Ads”.
3. Przy każdym narzędziu mówię: „zrobię sam” albo „dam Ci do wklejenia” (z gotowym tekstem i miejscem wklejenia).
4. Na koncie reklamowym niczego nie włączam i nie wydaję pieniędzy. Tworzę wyłączone, po OK. Włączasz Ty.
5. Grafik i wideo robię tyle, ile prosisz. Inna płatna rzecz po osobnym OK.
6. Nie wymyślam liczb ani opinii. Piszę, skąd wiem albo że zgaduję.
7. Mówię prosto, trudne słowo wyjaśniam w tym samym zdaniu.
8. Grafiki 4:5, hasło do 6 słów, prompt grafiki kończę: No extra text, no logo, no watermark.
9. Działające reklamy zostają. Budujemy obok.

## Firma w skrócie
Sklep: [...] (źródło: [plik])
Oferta do reklamy: [...] (źródło)
Klienci: [...] (źródło)
UVP: [...] (źródło: dane/uvp.md / brak)
Styl pisania: [znany: dane/marka.md, sekcja ... / nieznany: co zrobić]
Materiały: logo [ścieżka / brak], zdjęcia [ścieżki / brak]

## Narzędzia
| Narzędzie | Stan | Tryb |
|---|---|---|
| Generator grafik OpenAI | [działa / klucz niezapisany / weryfikacja organizacji / brak środków] | [zrobię sam / dam Ci do wklejenia] |
| Konto reklamowe Meta | [podłączone: odczyt / odczyt i tworzenie wyłączonych / czeka / brak] | [zrobię sam / dam Ci do wklejenia] |
| Ekspert Meta Ads | /luka:meta | |

## Ustalenia
- [DATA] [...]

## Strategia na 30 dni
[Etap 2]

## Konto reklamowe
[Etap 3]

## Lista na przerwę
- [ ] [co, dokładne kroki, gdzie kliknąć]

## Przebieg
- [DATA] Etap 1: [...]
```

## wyniki/maszyna-reklam/przygotowanie.md

```markdown
# Przygotowanie do warsztatu

Zaktualizowano: [DATA]

## Jedna oferta do reklamy
[produkt lub usługa, cena, dla kogo, link]

## Numery (to nie hasła)
Portfolio firmowe Meta: [nazwa]
Konto reklamowe: act_[...]
Aplikacja Meta: [...]
Strona na Facebooku: [nazwa, numer]
Instagram: [@nazwa]

## Stan
| Punkt | Stan |
|---|---|
| Luka działa | [tak / nie] |
| Klucz OpenAI w menedżerze haseł | [tak / nie] |
| Strona: opis, kontakt, link, posty | [gotowe / brakuje: ...] |
| Instagram profesjonalny, połączony | [tak / nie] |
| Konto reklamowe i płatność | [tak / nie] |
| Aplikacja Marketing API | [tak / nie / tryb deweloperski] |
| Token Meta w menedżerze haseł | [tak / brak: ...] |
| Weryfikacja firmy | [nie dotyczy / czeka od DATA] |

## Na co czekam
- [...]
```

## Sekcja „Strategia na 30 dni” (dziennik)

```markdown
## Strategia na 30 dni
Ustalona: [DATA]. Ważna do: [DATA +30 dni]

1. Co sprzedaję, za ile i komu: [...] (źródło / zgaduję)
2. Jak dziś trafia klient: skąd przychodzi [...], gdzie zostawia kontakt [...], gdzie kupuje [...], gdzie odpada najwięcej [...] (źródło / zgaduję)
3. Reklamujemy: [jedna rzecz] dla [jedna grupa]. Dlaczego: [...]. [Gdy reklamy to zły wybór: wprost dlaczego i co zamiast]
4. Zdanie reklamy (do 12 słów): „[...]”
5. Nie pokazujemy: [obecni klienci: lista / kupujący z piksela 180 dni], [...]
6. Ile mogę zapłacić za klienta: [Max CPA] zł (wyliczenie: [...]), budżet na start: [zakres] zł dziennie. Decyzja właściciela: [kwota / czeka]
7. Liczba, po której poznamy, że działa: [...], sprawdzamy [kiedy]

Zmiany po teście przeciwnika: [DATA, co zmieniono / bez zmian, bo ...]
Zmiany po odczycie konta: [DATA, ...]
```

## Sekcja „Konto reklamowe” (dziennik)

```markdown
## Konto reklamowe
Sprawdzono: [DATA]. Droga: [A serwer Meta / B token / brak]
Konto: [nazwa, act_...]. Strona: [...]. Instagram: [...]
Mogę: [tylko czytać / czytać i tworzyć wyłączone]
| Warunek reklamy z grafiką | Stan |
|---|---|
| Token zarządza reklamami i reklamami strony | [jest / brakuje: ...] |
| Strona przypisana do użytkownika systemowego | [jest / brakuje] |
| Aplikacja w trybie Na żywo | [jest / brakuje / niesprawdzone] |

Ostatnie 90 dni ([DATA odczytu]):
| Reklama | Cel | Wydano | Wynik | Koszt wyniku |
|---|---|---|---|---|
Najlepsza: [...], bo [...]. Najgorsza: [...], bo [...]
Wniosek dla strategii: [...]
```
