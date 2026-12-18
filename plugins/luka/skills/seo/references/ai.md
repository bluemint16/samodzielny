# Co mówi AI: analiza tematu (część A) i pomiar sklepu (część B)

Powiedz właścicielowi prosto: "Asystenci AI przy wielu pytaniach szukają w internecie i składają odpowiedź z kilku stron. Dobre SEO pomaga, ale lista stron w odpowiedzi AI nie jest kopią wyników Google. Odpowiedzi zmieniają się za każdym razem i nikt nie może zagwarantować polecenia."

Nie wpisujesz pytań do Google ani do ChatGPT za właściciela. Robi to on, ręcznie. Twoją wyszukiwarką internetową możesz sprawdzać strony, ale nie przedstawiaj jej wyników jako odpowiedzi ChatGPT albo Google.

---

# Część A. Krok 2: co AI już mówi na wybrany temat

## 1. Daj właścicielowi gotowe pytanie

Ułóż jedno pytanie tak, jak zadałby je klient, np. "Jaka bransoletka na prezent dla przyjaciółki, która zmienia pracę?". Jeśli pasuje, dodaj drugie, krótkie, jak do Google.

```text
Teraz Twoje 10 minut. Skopiuj pytanie:
"[pytanie]"

1. Google (okno prywatne): wpisz pytanie 3 razy, za każdym razem od nowa. Nad wynikami może być "Przegląd od AI". Skopiuj tekst i nazwy stron, które podaje.
2. ChatGPT (czat tymczasowy, z wyszukiwaniem w internecie): zadaj to samo 3 razy, za każdym razem w nowej rozmowie. Skopiuj odpowiedzi razem ze źródłami.

Wklej wszystko tutaj albo wrzuć zrzuty ekranu do folderu. Porządek nie ma znaczenia.
Przegląd od AI się nie pojawił? To też wynik, napisz: brak.
```

Właściciel nie może teraz tego zrobić? Przejdź do artykułu na podstawie danych sklepu i stron, które sam otworzysz. Zapisz w analizie "odpowiedzi AI: NIE SPRAWDZONO".

## 2. Przeanalizuj

1. **Wspólne wątki:** co powtarza się w co najmniej 2 odpowiedziach. Tego klient oczekuje, więc wpis musi to mieć.
2. **Wątki pojedyncze:** tylko raz, do rozważenia.
3. **Powtarzające się słowa i pytania poboczne:** kandydaci na nagłówki i FAQ.
4. **Luki:** czego klient potrzebuje, a odpowiedzi nie mówią. Porównaj z `dane/klienci.md`. Tu jest przewaga sklepu.
5. **Błędy:** co jest nieprawdą według wiedzy i danych sklepu.
6. **Cytowane strony:** otwórz 2–4 z nich. Opisz typ (sklep, poradnik, ranking, forum, wideo) i co mają, czego sklep nie ma.
7. **Marki i sklepy:** kto pada, ile razy na ile odpowiedzi, czy jest wśród nich nasz sklep.

Trzy odpowiedzi to mała próbka. Pisz "w 2 z 3 odpowiedzi", a nie "ChatGPT poleca".

## 3. Zapisz

`wyniki/seo/odpowiedzi-ai_[temat].md`: data, pytanie, gdzie i ile razy zadane, siedem punktów z analizy, adresy stron oraz sekcja:

```markdown
## Wejście do artykułu
- Musi mieć: [wspólne wątki]
- Nasza przewaga: [luki i własna wiedza sklepu]
- Tabela: [co porównać]
- FAQ: [pytania]
- Gdzie warto być poza sklepem: [cytowane fora, rankingi, wideo]
```

Pokaż 5 najważniejszych wniosków i przejdź do `references/artykul.md`.

---

# Część B. Pomiar: czy AI zna i poleca sklep

## 1. Zestaw pytań

Istnieje wcześniejszy zestaw w `wyniki/seo/ai_pomiar_*`? Użyj go bez zmian. Jeśli nie, ułóż sam z danych sklepu **5 pytań na start**, bez przeprowadzania wywiadu:
- 1 kategoria: "jaki [produkt] do [sytuacja] polecasz?"
- 1 porównanie: "[typ A] czy [typ B] dla [osoba]?"
- 1 problem: pytanie, zanim klient zna nazwę produktu,
- 1 zakup: "gdzie kupić [produkt] w Polsce z [cecha]?"
- 1 marka: "czy [sklep] jest wiarygodny, jakie ma opinie?"

Po 2–3 miesiącach można rozszerzyć do 10, a przy większym sklepie do 20–30. Wyniki pytania o markę licz osobno, bo zawierają nazwę sklepu. Brzmienie pytań jest zamrożone. Zmiana brzmienia to nowe pytanie z nowym numerem.

## 2. Jak mierzyć

Każde pytanie **3 razy** w ChatGPT i 3 razy w Google, zawsze w nowej rozmowie (czat tymczasowy) lub w oknie prywatnym, raz w miesiącu. Mało czasu? Mniej pytań, ale nadal 3 powtórzenia.

Dlaczego: w badaniu AIGROW (listopad 2026, pytania bez wyszukiwania w internecie, głównie usługi, programy i duże marki) przy powtórzeniu pytania wracało średnio 54% nazw, a dwóch asystentów podawało te same nazwy w 19%. Jeden zrzut ekranu niczego nie dowodzi.

`wyniki/seo/ai_pomiar_[RRRR-MM].md`:

```markdown
# Pomiar AI, [miesiąc]
Data: [...] | Warunki: [czat tymczasowy, wyszukiwanie włączone / inne]

| Nr | Pytanie | Asystent | Wymienia sklep (x/3) | Link do sklepu (x/3) | Poleca sklep lub produkt (x/3) | Kogo podaje zamiast nas | Cytowane strony | Błędy o nas |
|---|---|---|---|---|---|---|---|---|
```

Trzy różne rzeczy: **wymienia** (pada nazwa), **link** (strona jest źródłem), **poleca** (jest na liście wyboru). Nie sumuj ich. Stare statusy przelicz: POLECA = wymienia i poleca, WSPOMINA = wymienia, BRAK = 0.

Dopisz z danych właściciela, jeśli są:
- Search Console: raport o widoczności w funkcjach AI Google (obejmuje Przegląd od AI i Tryb AI). Brak raportu zwykle oznacza za mało wyświetleń.
- Google Analytics 4: Pozyskiwanie ruchu, źródło `chatgpt.com` i inni asystenci: sesje, zamówienia, przychód. Część osób wpisze nazwę sklepu ręcznie, więc ta liczba jest zaniżona.
- Bing Webmaster Tools: raport o cytowaniach w Copilocie (dodatek).

## 3. Jedna akcja na pytanie

| Co widać | Co zrobić |
|---|---|
| Nikt nas nie wymienia, nie mamy strony na to pytanie | nowy wpis albo kategoria (`tematy.md`, `artykul.md`) |
| Nie ma nas, strona jest | odpowiedź na początku, konkrety, tabela, własne doświadczenie (`strony.md`) |
| Cytowany jest ranking, poradnik, forum albo wideo | `marka-poza-sklepem.md` |
| Wymienia, ale nie poleca | dowody: opinie, testy, "dla kogo i nie dla kogo" |
| Podaje błędne dane o sklepie | popraw je na stronie i w profilach, znajdź źródło błędu |
| Poleca | pilnuj aktualnych cen, dostępności i faktów |

Najwyżej 3 akcje na miesiąc. Ta sama akcja nic nie zmienia przez 3 miesiące? Wróć do diagnozy.

Porównuj miesiąc do miesiąca te same pytania i tych samych asystentów. Zmiana z 1/3 na 2/3 to jeszcze nie trend. Mów o trendzie po co najmniej 3 pomiarach w tym samym kierunku. Wpisz w `stan.md` datę następnego pomiaru.
