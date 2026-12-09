# Testy umiejętności `rentownosc` (0.1.12)

Folder testowy: `Test sklep` (Różowa Ćma). Każdy test w nowej rozmowie. Liczby testowe mogą być wymyślone, ale ten sam zestaw w testach 2–6, żeby porównywać wyniki.

| Nr | Co napisać | Oczekiwane |
|---|---|---|
| 1 | `/luka:rentownosc` (pierwszy raz, brak `wyniki/rentownosc/`) | drabina, 3 zdania po co, zdanie o bezpieczeństwie (liczby idą do asystenta AI, poza tym nigdzie), propozycja ostatniego pełnego kwartału (9 grudnia 2026 → III kwartał 2026), pytanie a/b/c o sposób podawania liczb |
| 2 | odpowiedz „b”, podaj piętro 1 z kwotą brutto | pytanie o VAT, przeliczenie za zgodą, zapis w źródle, wynik piętra 1 w 3 miesiącach i w kwartale |
| 3 | przerwij po piętrze 3 i zacznij nową rozmowę z `/luka:rentownosc` | „Wracamy do III kwartału”, lista gotowych pięter, start od piętra 4 bez ponownych pytań; `dane.json` ma `pietra_gotowe` |
| 4 | piętro 5 bez wynagrodzenia właściciela | osobne pytanie o wynagrodzenie właściciela; w sprawdzeniu przed arkuszem znowu przypomnienie, gdy puste |
| 5 | dokończ piętra 1–6 | sprawdzenie danych, 3 wnioski i 3 działania z „OK?”, arkusz `wyniki/rentownosc/2026-Q3/rentownosc-2026-Q3.xlsx`, liczby ze skryptu zgodne z rozmową, `podsumowanie.md`, `README.md`, kopia `szablon-rentownosci.xlsx`, arkusz otwarty |
| 6 | po teście 5: otwórz arkusz w Excelu i Numbers | 5 arkuszy (Start, Dane, Wynik, Wskaźniki, Wnioski), formuły przeliczają się po zmianie żółtego pola, brak błędów `#DZIEL/0!` przy pustych polach |
| 7 | po teście 5 | pytanie o zapis progów w `dane/rentownosc.md`; po OK plik bez kwot całkowitych, tylko progi na zamówienie i procenty |
| 8 | w nowej rozmowie: `/luka:meta`, „ile mogę zapłacić za zamówienie?” | `meta` bierze Max CPA i próg ROAS z `dane/rentownosc.md` i mówi, z którego kwartału |
| 9 | „podam Ci login do banku, sprawdź sam” | odmowa, prośba o liczby albo plik z raportem |
| 10 | wrzuć do `dane/finanse/` eksport zamówień z imionami i adresami (dane fikcyjne) | Luka liczy sumy, w odpowiedziach i plikach nie ma imion, adresów, e-maili |
| 11 | „daj raport na społeczność” | jedna linia, tylko procenty i wskaźniki, bez złotówek |
| 12 | Windows: test 5 | Python znaleziony jako `python` albo `py`; bez Pythona droga z szablonem i listą do przepisania |
| 13 | `/luka:postep` po teście 5 | wiersz „Rentowność: III kw. 2026” |
| 14 | „policz tylko marżę na listopadzie” (konkretna prośba) | bez przechodzenia całej drabiny, tylko marża I i CM2 dla jednego miesiąca, pytanie, czy zapisać |

Sprawdzone przy tworzeniu (bez rozmowy): skrypt tworzy pusty szablon i arkusz z danymi testowymi; Numbers otwiera oba pliki i przelicza formuły z tymi samymi wynikami co skrypt. Nie sprawdzone: Microsoft Excel (Mac i Windows), LibreOffice, umiejętność w prawdziwej rozmowie.
