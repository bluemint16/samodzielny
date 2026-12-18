# Krok 6. Technika na koniec

Cel: krótka lista poprawek, którą właściciel wdroży sam albo przekaże informatykowi lub pomocy platformy. Ty tylko odczytujesz.

Ostatni audyt w `wyniki/seo/audyt_*` jest młodszy niż 3 miesiące? Użyj go i sprawdź tylko to, co było problemem.

## Kolejność

1. **Czy strony są dostępne.** Strona główna, wybrane produkty, kategoria i nowy artykuł: kod odpowiedzi, `noindex`, `canonical`, obecność w mapie strony. Zasady: `references/audyt.md`, część A.
2. **Roboty AI.** `OAI-SearchBot` odpowiada za wyszukiwanie w ChatGPT i nie powinien być zablokowany. `GPTBot` służy do trenowania modeli: to osobna decyzja właściciela i nie wpływa na wyszukiwanie w ChatGPT. Zwykły Googlebot obsługuje też Przegląd od AI. Zmiana w `robots.txt` działa po około dobie. Ochrona sklepu (np. Cloudflare) też może blokować roboty: jeśli tego nie widzisz, wpisz NIE SPRAWDZONO.
3. **Treść w kodzie strony.** Czy opis, cena i FAQ są w pobranym pliku HTML, a nie dopiero po uruchomieniu skryptów.
4. **Google Merchant Center.** Bezpłatne wyświetlanie produktów w Google. Sprawdź z właścicielem: konto, aktualny plik produktów, ceny i dostępność zgodne ze sklepem, EAN/GTIN (jeśli produkt go ma), marka, dobre zdjęcia, dostawa i zwroty, włączone bezpłatne informacje o produktach. Wyroby własne bez kodu: ustawienie braku identyfikatora, nigdy zmyślony EAN.
5. **Dane strukturalne** (fakty o produkcie zapisane w kodzie): `Product` z ceną, walutą, dostępnością, marką, dostawą i zwrotami; `BreadcrumbList`; `Organization` z linkami do profili; `Article` z autorem i datą przy wpisach. Zgodne z tym, co widzi klient. Google nie wymaga specjalnych danych "pod AI", więc nie obiecuj efektu z samego kodu.
6. **Produkty w ChatGPT.** Sprawdź w internecie aktualne zasady OpenAI dla sprzedawców i podaj link z datą. Stan na grudzień 2026: plik z produktami był przyjmowany dla USA, Kanady i Meksyku, więc polski sklep nie powinien na nim opierać planu. OpenAI udostępnia też profil firmy; dostępność zależy od kraju i weryfikacji. Właściciel zakłada go sam i sam akceptuje warunki.
7. **Szybkość na telefonie** i reszta z `references/audyt.md`.

`llms.txt`, płatne "indeksery" i dzielenie tekstu na kawałki "pod AI" nie są potrzebne. Nie dodawaj ich do zadań.

Reklamy w ChatGPT to osobny, płatny kanał, a nie SEO. Pyta o nie? Powiedz to wprost i wróć do procesu.

## Wynik

`wyniki/seo/technika_[RRRR-MM-DD].md`:

```markdown
# Technika, [data]

## Najwyżej 5 poprawek
1. [Pilne/Ważne] [co]: [dowód] → [jak zrobić na platformie] → [kto: ja / informatyk / pomoc platformy] → [jak sprawdzić]

## Wiadomość do informatyka lub pomocy platformy
[gotowa, z adresami i oczekiwanym efektem]

## Sprawdzone i w porządku
## Nie sprawdzono
```

Pełny audyt robisz tylko na prośbę albo gdy punkty 1–3 pokazały poważny problem (`references/audyt.md`).

Potem pierwszy pomiar: `references/ai.md`, część B.
