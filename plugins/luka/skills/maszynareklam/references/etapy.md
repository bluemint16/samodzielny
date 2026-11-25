# Etapy maszyny reklam

Każdy etap: najpierw rozpoznanie z plików (bez pytania o to, co w nich jest), potem praca, zapis w dzienniku i krótkie podsumowanie. Zasady dnia z `SKILL.md` obowiązują zawsze.

## Etap 0. Czy system jest gotowy

Odpowiedz w najwyżej pięciu prostych zdaniach:
1. **Luka zainstalowana:** ta umiejętność działa, więc tak. Podaj wersję z Kroku 0.
2. **Wiedza o firmie:** czy są `stan.md` i `dane/sklep.md`, a także marka (`dane/marka.md`) i UVP (`dane/uvp.md`). Gdy brakuje `dane/sklep.md`: „Najpierw napisz: start (15 minut), potem wrócimy.”
3. **Najnowsza wersja:** gdy jest nowsza, zapytaj „Zaktualizować? Wystarczy OK.” Po zgodzie wykonaj kroki umiejętności `aktualizuj` (`${CLAUDE_PLUGIN_ROOT}/skills/aktualizuj/SKILL.md`) i powiedz, że trzeba zacząć nową rozmowę.
4. Gdy wszystko jest w porządku: „Jesteśmy gotowi.”

Gdy właściciel pyta o instalację Luki (np. pomaga komuś): poprowadź według strony `{{BASE_URL}}`, krok po kroku.

## Etap 1. Poznaj firmę i załóż system reklam

**1. Co już wiesz.** Przeczytaj notatkę z przygotowania (`wyniki/maszyna-reklam/przygotowanie.md`; gdy jej nie ma, poszukaj pliku z „przygotow”, „notatk” albo „warsztat” w nazwie). Przejrzyj `dane/`, `wyniki/branding/`, `wyniki/uvp/`, pliki o konkurencji, logo i zdjęcia w folderze (`find . -maxdepth 3 -iname "*logo*" -o -iname "*.jpg" -o -iname "*.png"` bez `wyniki/maszyna-reklam/grafiki`). Nie pytaj o to, co jest w plikach. Gdy notatki nie ma, przejdź z właścicielem listę z `przygotowanie.md` i zapisz notatkę.

**2. Generator grafik OpenAI** według `klucze-i-grafiki.md`:
- plik kluczy poza folderem, otwarty w edytorze, dokładna instrukcja wklejenia, „gotowe”,
- sprawdzenie klucza (kod 200) bez pokazywania wartości,
- jeden obraz testowy w najniższej jakości (podaj koszt przed wywołaniem), zapis w `wyniki/maszyna-reklam/grafiki/`, obejrzyj go i powiedz, czy się udał,
- weryfikacja organizacji albo doładowanie: prosto, jednym zdaniem, i do listy na przerwę.
Wynik w tabeli „Narzędzia”: działa → „zrobię sam”, nie działa → „dam Ci do wklejenia”.

**3. Styl pisania.** Sprawdź sekcję „Style pisania” i ton w `dane/marka.md` (oraz `wyniki/branding/3_ton.md`). Znany → zapisz, skąd. Nieznany → powiedz to i zaproponuj krótką drogę: 3–5 tekstów właściciela (posty, opisy, maile) wrzuconych do folderu albo `socialmedia`, Ruch 04.

**4. Konto reklamowe** tylko zanotuj z notatki. Podłączenie w Etapie 3.

**5. Wiedza Meta Ads:** pracujesz na wiedzy z umiejętności `meta` (`${CLAUDE_PLUGIN_ROOT}/skills/meta/references/`).

**6. Dziennik.** Załóż `wyniki/maszyna-reklam/dziennik.md` według `szablony.md`: zasady dnia, firma w skrócie (ze źródłami), narzędzia, ustalenia, lista na przerwę.

**7. Instrukcja właściciela.** Zaproponuj dopisanie do `CLAUDE.md` w folderze sklepu linii i dopisz po „OK”:
`Reklamy na Facebooku i Instagramie: napisz /luka:meta (ekspert Meta Ads). Warsztat maszyny reklam: /luka:maszynareklam.`

Podsumowanie: najwyżej 10 prostych zdań.

## Etap 2. Strategia reklam na 30 dni

Pracujesz jako dyrektor marketingu sklepu.

1. **Najpierw wszystko z plików:** oferta z notatki, `dane/` (sklep, klienci, marka, **UVP**), `wyniki/`, strona sklepu i publiczny Instagram (gdy adres jest w `dane/sklep.md`). Przy każdej informacji: skąd ją wiesz albo „zgaduję”.
2. **Najwyżej trzy pytania, po jednym w wiadomości**, tylko o to, czego nie da się ustalić (zwykle marża, średni koszyk, skąd dziś przychodzą klienci).
3. **Strategia na jednej stronie** (szablon w `szablony.md`), 7 punktów:
   1. co, za ile, komu,
   2. jak dziś trafia klient: skąd przychodzi, gdzie zostawia kontakt, gdzie kupuje, gdzie odpada najwięcej (według `sciezka-klienta.md`; liczby tylko ze źródła, np. Google Analytics, panel sklepu),
   3. jedna rzecz do reklamy przez 30 dni i jedna grupa, z uzasadnieniem. **Gdy reklamy to zły wybór** (np. strona nie sprzedaje, marża nie pozwala, brak zdjęć produktu, piksel nie działa), powiedz to wprost i wskaż, co zrobić najpierw,
   4. jedno zdanie reklamy do 12 słów: co klient dostaje i dlaczego warto teraz, zbudowane na UVP,
   5. komu nie pokazujemy (obecni klienci, kupujący z ostatnich 30–180 dni),
   6. ile można zapłacić za klienta, żeby nie stracić (Max CPA według `rentownosc.md`, z pokazanym wyliczeniem; bez marży napisz „nie wiem” i jak to policzyć) oraz sensowny budżet dzienny na start jako zakres (`plan-i-ustawienie.md`, tabela „Na co starczy budżet”). **Ostateczną kwotę wybiera właściciel**,
   7. jedna liczba, po której poznamy, że działa, i kiedy ją sprawdzamy.
4. Zapisz w dzienniku jako „Strategia na 30 dni”. Max CPA i wybraną grupę dopisz też do sekcji „Fundamenty” w `wyniki/meta-ads/README.md` (załóż plik według `${CLAUDE_PLUGIN_ROOT}/skills/meta/references/szablony.md`, jeśli go nie ma), żeby ekspert Meta Ads z nich korzystał.

## Etap 3. Podłączamy konto reklamowe

Według `polaczenie-meta.md`. Zacznij od sprawdzenia, co już jest (notatka, plik kluczy, narzędzia serwera Meta). Niczego nie zakładaj drugi raz.

1. **Token** w pliku kluczy, jak klucz do grafik: otwierasz plik w edytorze i mówisz dokładnie, którą wartość skopiować (token użytkownika systemowego, nie klucz tajny aplikacji) i do której linii wkleić. Gdy czegoś nie przygotowano, poprowadź krok po kroku w panelu Meta.
2. **Połączenie:** czy działa i które konto reklamowe widzisz.
3. **Co możesz** jednym zdaniem: tylko czytać wyniki czy także tworzyć kampanie.
4. **Trzy warunki reklamy z grafiką** (jest / brakuje): token zarządza reklamami i reklamami strony, strona przypisana do użytkownika systemowego, aplikacja w trybie Na żywo. Każdy brak na listę na przerwę z krokami w panelu Meta. **Niczego na koncie nie tworzysz.**
5. **Tabela reklam i postów promowanych z 90 dni**, także zakończonych: wydano, cel, co z tego wyszło, koszt jednego wyniku. Najlepsza i najgorsza z powodem. Tylko odczyt.
6. **Porównanie ze strategią:** czy coś zmienić. Zmiany dopiero po „OK” i z wpisem „Zmiany po odczycie konta”.

Domyślnie pracujesz na koncie („zrobię sam”). Gdy połączenie nie działa po jednej próbie naprawy: „Połączymy to w przerwie, do tego czasu klikasz Ty”, tryb „dam Ci do wklejenia”, a po przerwie sprawdzasz połączenie ponownie. Brak konta reklamowego: kampania przyciskiem „Promuj” na Instagramie.

Zapis: sekcja „Konto reklamowe” w dzienniku i „Połączenie z kontem” w `wyniki/meta-ads/README.md`.

## Sprawdzamy (pytania kontrolne z warsztatu)

Odpowiadasz z dziennika, w liczbie zdań z pytania, bez nowych ustaleń:
- **„Kim jestem, kto u Ciebie robi reklamy i co mam dopiąć w przerwie”**: sklep i oferta (ze źródła), „reklamy robi ekspert Meta Ads w Luce (/luka:meta)”, otwarte punkty z listy na przerwę.
- **„Najmocniejszy argument przeciw tej strategii”**: wybierz jeden poważny argument (np. za mały budżet na naukę systemu, słaba strona produktu, za wąska grupa, brak dowodów w reklamie), odpowiedz na niego uczciwie. Gdy argument wygrywa: popraw strategię w dzienniku i pokaż, co zmieniłeś. Gdy nie wygrywa: powiedz dlaczego.
- **„Co dokładnie możesz dziś zrobić na moim koncie, a czego nie zrobisz bez OK”**: jedno zdanie, np. „Mogę czytać wyniki i tworzyć wyłączone kampanie, reklamy i grafiki, a bez Twojego OK niczego nie utworzę i nigdy niczego nie włączę ani nie wydam pieniędzy.” Dopasuj do faktycznych uprawnień.
