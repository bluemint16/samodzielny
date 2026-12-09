# Arkusz Excel: tworzenie na komputerze właściciela

Arkusz tworzy skrypt `scripts/arkusz_rentownosci.py` z tej umiejętności. Używa tylko standardowego Pythona, nie łączy się z internetem i zapisuje plik w folderze sklepu. Arkusz ma formuły, więc właściciel może poprawić żółte pola w Excelu, a reszta przeliczy się sama.

## Arkusze w pliku

| Arkusz | Zawartość |
|---|---|
| Start | jak używać, zasady (netto, prywatność) |
| Dane | żółte pola do wpisania: 3 miesiące, suma kwartału, kolumna „Skąd wziąć / źródło” |
| Wynik | drabina: przychód netto → marża I → CM2 → CM3 → EBIT, procenty i ocena kwartału |
| Wskaźniki | AOV, zwroty, konwersja, cały marketing, MER, POAS, Max CPA, próg ROAS, CAC, wynik pierwszego zamówienia, LTV, LTV : CAC, przychód do pokrycia kosztów stałych |
| Wnioski | 3 wnioski i działania na następny kwartał |

## Plik `dane.json`

Zapisuj go po każdym piętrze w `wyniki/rentownosc/[ROK]-Q[N]/dane.json`. Kwoty netto w złotówkach jako liczby (bez spacji i „zł”). Brak danych = `null` albo brak klucza.

```json
{
  "sklep": "Nazwa sklepu",
  "kwartal": "III kwartał 2026",
  "miesiace": ["Lipiec", "Sierpień", "Wrzesień"],
  "pietra_gotowe": [1, 2, 3],
  "dane": {
    "sprzedaz": [52000, 48000, 61000],
    "rabaty": [2100, 1800, 3500],
    "cogs": [21000, null, 25000]
  },
  "zam_na_klienta": 1.4,
  "zrodla": {
    "sprzedaz": "raport sprzedaży z panelu, przeliczone z brutto / 1,23",
    "cogs": "faktury zakupu; sierpień: brak danych"
  },
  "wnioski": ["…", "…", "…"]
}
```

Klucze pól (wszystkie listy trzech liczb, poza `zam_na_klienta`):
- przychód: `sprzedaz`, `rabaty`, `dostawa_klient`, `zwroty_wartosc`
- klienci: `zamowienia`, `zamowienia_zwrot`, `nowi_klienci`, `uzytkownicy`
- towar: `cogs`
- realizacja: `kurier`, `pakowanie`, `fulfillment`
- prowizje: `prowizje_platnosci`, `prowizje_marketplace`, `oplaty_platformy`
- zwroty: `zwroty_wysylka`, `zwroty_obsluga`, `zwroty_utrata`
- reklamy: `meta`, `google`, `tiktok`, `marketplace_ads`, `influencerzy`, `reklamy_inne`
- koszty stałe: `wynagrodzenia`, `wlasciciel`, `najem`, `oprogramowanie`, `ksiegowosc`, `agencja`, `narzedzia_marketing`, `stale_inne`
- jedna liczba: `zam_na_klienta`

`pietra_gotowe` służy tylko do wznawiania pracy, skrypt go pomija. W `zrodla` opisuj szacunki i przeliczenia. Opis trafia do kolumny „Skąd wziąć / źródło” w arkuszu.

## Uruchomienie

1. Znajdź skrypt:
   ```bash
   S="${CLAUDE_PLUGIN_ROOT}/skills/rentownosc/scripts/arkusz_rentownosci.py"
   [ -f "$S" ] || S=$(find ~/.claude/plugins -path "*luka*/skills/rentownosc/scripts/arkusz_rentownosci.py" 2>/dev/null | head -1)
   echo "$S"
   ```
2. Znajdź Pythona: `python3 --version`, a na Windows także `python --version` i `py --version`. Użyj pierwszego, który wypisze wersję 3. Na macOS bez narzędzi deweloperskich `python3` może otworzyć okno instalacji: powiedz właścicielowi, że to bezpieczna instalacja narzędzi Apple, albo wybierz drogę bez Pythona.
3. Uruchom w folderze sklepu (flaga `-I` = Python ignoruje pliki z bieżącego folderu):
   ```bash
   python3 -I "$S" "wyniki/rentownosc/2026-Q3/dane.json" "wyniki/rentownosc/2026-Q3/rentownosc-2026-Q3.xlsx"
   ```
   Skrypt wypisze kluczowe liczby kwartału. Porównaj je z rozmową.
4. Przy pierwszym arkuszu skopiuj też pusty szablon do `wyniki/rentownosc/szablon-rentownosci.xlsx` (z folderu `assets/` tej umiejętności; gdy go nie ma, utwórz: `python3 -I "$S"` w folderze `wyniki/rentownosc/` tworzy `szablon-rentownosci.xlsx`).

## Droga bez Pythona

1. Skopiuj `assets/szablon-rentownosci.xlsx` z folderu umiejętności do `wyniki/rentownosc/[ROK]-Q[N]/rentownosc-[ROK]-Q[N].xlsx`.
2. Daj właścicielowi listę do przepisania w arkuszu Dane: nazwa wiersza i trzy liczby. Żółte pola wypełnia on, reszta liczy się sama.
3. Podsumowanie (`podsumowanie.md`) i tak zapisz, licząc w terminalu, jeśli to możliwe, a jeśli nie, bardzo starannie i z pokazanym działaniem.

## Excel, Numbers, Arkusze Google

Plik to zwykły `.xlsx` z formułami (SUM, IF, IFERROR), które działają w Excelu na Windows i Mac, w Numbers i w Arkuszach Google. Polski Excel sam pokazuje nazwy funkcji po polsku.

**Arkusze Google** (tylko gdy właściciel tego chce):
1. Otwórz drive.google.com i przeciągnij plik z `wyniki/rentownosc/[ROK]-Q[N]/` na stronę.
2. Kliknij plik dwa razy, potem u góry „Otwórz za pomocą Arkuszy Google” (albo w Arkuszach: Plik > Importuj > Prześlij).
3. Powiedz uczciwie: kopia z liczbami trafia wtedy na konto Google właściciela. To jego decyzja. Luka niczego nie wgrywa sam i nie łączy się z Dyskiem Google. Oryginał zostaje w folderze sklepu.
4. Zmiany zrobione w Arkuszach Google nie wracają same do pliku na komputerze. Gdy właściciel chce, żeby Luka je widział, pobiera arkusz jako `.xlsx` (Plik > Pobierz > Microsoft Excel) do folderu kwartału.

## Poprawki później

Gdy właściciel zmieni liczby bezpośrednio w Excelu, arkusz przeliczy się sam. Gdy poprosi Lukę o poprawkę, zmień `dane.json`, zbuduj arkusz ponownie (zapytaj, czy nadpisać, gdy plik był ręcznie zmieniany) i popraw podsumowanie.
