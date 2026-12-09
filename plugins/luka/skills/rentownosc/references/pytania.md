# Pytania na każde piętro

Zasady: jedno piętro w jednej wiadomości, przy każdej pozycji trzy liczby (po jednej na miesiąc), wszystkie kwoty netto. Przy każdej pozycji krótka podpowiedź, skąd ją wziąć. Gdy właściciel wybrał raporty z plików (droga a), najpierw sam przeczytaj pliki z `dane/finanse/`, wyciągnij sumy, pokaż je i zapytaj, czy się zgadzają. Pytaj tylko o to, czego w plikach nie ma.

Klucze w nawiasach to nazwy pól w `dane.json` (`references/arkusz.md`).

## Skąd brać liczby (ogólnie)

- **Panel sklepu** (Shoper, Shopify, WooCommerce, IdoSell, PrestaShop i inne): raporty albo statystyki sprzedaży, zamówień, klientów, zwrotów. Nazwy menu różnią się między platformami i wersjami. Gdy właściciel nie może znaleźć raportu, poproś o zrzut ekranu panelu i wskaż miejsce na zrzucie, zamiast zgadywać ścieżkę.
- **Marketplace:** raporty sprzedaży i faktury za prowizje i reklamy.
- **Integrator zamówień** (np. BaseLinker), jeśli sklep go używa: zbiorcze raporty zamówień ze wszystkich kanałów.
- **Księgowa albo program księgowy:** zestawienie kosztów według kategorii za każdy miesiąc. Najszybsza droga do pięter 3 i 5. Podpowiedz właścicielowi gotową prośbę: „Poproszę zestawienie kosztów netto za [miesiące], podzielone na: towar, kurierzy, opakowania, prowizje, reklamy, wynagrodzenia, najem, abonamenty, usługi.”
- **Panele reklamowe:** sekcje płatności albo rozliczeń (kwoty netto z faktur).
- **Google Analytics 4:** liczba użytkowników.
- Plik z listą zamówień zawiera zwykle dane osobowe klientów: używasz tylko kolumn z kwotami i datami (zasada 3 w `SKILL.md`).

## Piętro 1. Przychód netto

1. Sprzedaż produktów netto w każdym miesiącu, ze wszystkich kanałów (`sprzedaz`). Najpierw zapytaj, czy liczba z panelu jest z VAT.
2. Rabaty i kody rabatowe (`rabaty`). Gdy raport podaje sprzedaż już po rabatach, wpisz 0.
3. Ile klienci zapłacili za dostawę (`dostawa_klient`).
4. Wartość zwrotów, czyli oddane pieniądze (`zwroty_wartosc`).

Po piętrze: przychód netto w miesiącach i w kwartale, zmiana miesiąc do miesiąca.

## Piętro 2. Koszt towaru

1. Koszt zakupu albo wytworzenia sprzedanych towarów netto (`cogs`). Gdy właściciel nie wie: zaproponuj szacunek z średniej marży (`dane/sklep.md` albo pytanie o nią) i zapisz w źródle „szacunek: przychód × (1 − marża X%)”.

Po piętrze: marża I w złotówkach i w procentach, ocena według progów z `metodyka.md`.

## Piętro 3. Koszty każdego zamówienia

Zadaj w jednej wiadomości, ale w trzech blokach:
- **Realizacja:** faktury kurierów i paczkomatów (`kurier`), opakowania (`pakowanie`), magazyn zewnętrzny za zamówienia (`fulfillment`).
- **Prowizje:** operatorzy płatności (`prowizje_platnosci`), marketplace (`prowizje_marketplace`), opłaty transakcyjne platformy sklepu (`oplaty_platformy`).
- **Zwroty:** przesyłki zwrotne (`zwroty_wysylka`), czas obsługi zwrotów (`zwroty_obsluga`), towar, którego nie sprzedasz jako nowy (`zwroty_utrata`).

Gdy właściciel zna tylko stawkę (np. „prowizja płatności ok. 1,5%”, „kurier ok. 12 zł za paczkę”), policz z niej kwotę (stawka × sprzedaż albo × liczba paczek) i oznacz „szacunek ze stawki”. Liczbę zamówień zapisz od razu w `zamowienia` (przyda się na piętrze 6).

Po piętrze: CM2 w złotówkach i w procentach, dopłata do dostawy (kurier − dostawa od klientów) i który z trzech bloków kosztuje najwięcej.

## Piętro 4. Reklamy płatne

Meta (`meta`), Google (`google`), TikTok (`tiktok`), reklamy na marketplace (`marketplace_ads`), influencerzy i afiliacja (`influencerzy`), inne (`reklamy_inne`). Tylko płatne reklamy. Stałą obsługę (agencja, SEO, treści) i narzędzia pytasz na piętrze 5.

Gdy konto Meta jest podłączone do Luki (sekcja „Połączenie z kontem” w `wyniki/meta-ads/README.md`), możesz odczytać wydatki z konta za każdy miesiąc według `skills/meta/references/polaczenie-meta.md` (tylko odczyt). Zapytaj właściciela, czy faktury za reklamy są bez VAT (firmy z polskim NIP-em dostają je zwykle bez VAT, ale niech sprawdzi na fakturze).

Po piętrze: CM3 w złotówkach i procentach i czy reklamy się opłacają (POAS).

## Piętro 5. Koszty stałe

Wynagrodzenia zespołu z kosztami pracodawcy (`wynagrodzenia`), **wynagrodzenie właściciela** (`wlasciciel`, zawsze zapytaj osobno), najem (`najem`), oprogramowanie i abonamenty (`oprogramowanie`), księgowość (`ksiegowosc`), agencja, SEO i treści (`agencja`), narzędzia marketingowe (`narzedzia_marketing`), inne: ZUS właściciela, media, leasing (`stale_inne`).

Koszt roczny albo kwartalny dziel po równo na miesiące.

Po piętrze: EBIT i marża netto, ocena według progów.

## Piętro 6. Klienci

Liczba zamówień (`zamowienia`, jeśli jeszcze nie ma), zamówienia ze zwrotem lub reklamacją (`zamowienia_zwrot`), nowi klienci (`nowi_klienci`), użytkownicy sklepu z GA4 (`uzytkownicy`), średnia liczba zamówień jednego klienta w 12 miesięcy (`zam_na_klienta`, jedna liczba; gdy panel jej nie podaje, można ją policzyć: zamówienia z 12 miesięcy / klienci, którzy kupili w tych 12 miesiącach).

Po piętrze: AOV, odsetek zwrotów, konwersja, MER, POAS, Max CPA, próg ROAS, CAC, wynik pierwszego zamówienia, LTV i LTV : CAC, każdy z jednym zdaniem interpretacji.
