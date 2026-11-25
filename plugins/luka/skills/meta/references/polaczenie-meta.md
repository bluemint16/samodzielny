# Podłączenie konta reklamowego Meta i praca na koncie

Procedura podłączenia reklam Meta. Korzysta z niej `maszynareklam` (Etap 3) i `meta` (każda praca na koncie).

## Twarde granice (zawsze, także gdy właściciel się spieszy)

1. **Niczego nie włączasz i nie wydajesz pieniędzy.** Kampanię, zestaw i reklamę tworzysz zawsze jako **wyłączone** (`status: PAUSED`) i zawsze po „OK” właściciela na konkretny plan. Włączenie robi właściciel w Menedżerze reklam.
2. **Zabronione:** `status: ACTIVE`, narzędzie `ads_activate_entity`, zmiana budżetu, stawki albo statusu działających kampanii, wyłączanie, archiwizowanie i usuwanie istniejących obiektów, zmiany odbiorców niestandardowych.
3. **Istniejące reklamy zostają nietknięte.** Nowe budujesz obok. Wyjątek: właściciel sam prosi „wstrzymaj tę reklamę”. Wstrzymanie wykonujesz po potwierdzeniu nazwy, bo nic nie kosztuje.
4. **Odczyt jest wolny:** konta, kampanie, wyniki, grafiki, strony. Bez pytania o zgodę.
5. **Token nigdy w rozmowie i w plikach sklepu** (`klucze-i-grafiki.md`). Odpowiedzi Meta zapisuj do pliku tymczasowego i czytaj tylko potrzebne pola. Przy liście stron zawsze podawaj pola (`fields=id,name,tasks`), bo bez tego Meta zwraca tokeny stron.
6. Zawsze mów, w jakim trybie jesteś: **„zrobię sam”**, gdy połączenie działa, albo **„dam Ci do wklejenia”**, gdy nie działa (gotowa instrukcja i dokładne miejsce w Menedżerze reklam).

## Najpierw sprawdź, co już jest

Przeczytaj notatkę z przygotowania (`wyniki/maszyna-reklam/przygotowanie.md` albo inny plik z numerami konta reklamowego, aplikacji i strony) i sekcję „Połączenie z kontem” w `wyniki/meta-ads/README.md`. Niczego nie zakładaj drugi raz.

Sprawdź po kolei:
1. narzędzia serwera Meta w tej sesji (nazwy zaczynające się od `ads_`, np. `ads_get_ad_accounts`) → **Droga A**,
2. token w pliku kluczy (`META_ACCESS_TOKEN`, sprawdzenie bez wartości) → **Droga B**,
3. nic z tego → poprowadź przez Drogę B, jeśli właściciel ma przygotowaną aplikację i użytkownika systemowego, w przeciwnym razie przez Drogę A.

## Droga A. Oficjalny serwer Meta dla agentów AI (logowanie, bez tokenu w pliku)

Meta udostępnia serwer MCP do reklam: `https://mcp.facebook.com/ads`. Obiekty tworzone przez ten serwer powstają jako wyłączone. Meta dodaje dostęp do narzędzi stopniowo, więc zawsze sprawdź, które narzędzia są dostępne.

Podłączenie w Claude Code (po zgodzie właściciela, w folderze sklepu):
```bash
claude mcp add --transport http --client-id ID_APLIKACJI meta-ads https://mcp.facebook.com/ads
```
W aplikacji Meta (developers.facebook.com/apps) musi być dodany przypadek użycia „Create & manage ads with ads MCP server”. Właściciel otwiera Terminal w folderze sklepu, wpisuje `claude`, potem `/mcp`, wybiera `meta-ads` i loguje się w przeglądarce. Potem nowa rozmowa. Dokumentacja: developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started. Uwaga: tokeny użytkownika systemowego z rolą administratora nie działają z tym serwerem.

Narzędzia do odczytu: `ads_get_ad_accounts`, `ads_get_ad_account_pages`, `ads_get_ig_accounts`, `ads_get_ad_entities` (wyniki), `ads_get_creatives`, `ads_get_ad_images`, `ads_get_ad_preview`. Tworzenie: `ads_create_campaign`, `ads_create_ad_set`, `ads_create_creative`, `ads_create_ad`. **Nigdy:** `ads_activate_entity`, `ads_boost_ig_post`, narzędzia zmieniające odbiorców.

Poleć właścicielowi regułę w ustawieniach Business Suite, która zabrania agentowi włączania reklam i zmian budżetu. To zabezpieczenie po stronie Meta, niezależne od Luki.

## Droga B. Token użytkownika systemowego (przygotowany przed warsztatem)

Wartości z notatki: ID konta reklamowego (`act_...`), ID aplikacji, ID strony, Instagram. Token w pliku kluczy jako `META_ACCESS_TOKEN` (zapis według `klucze-i-grafiki.md`). Właściciel kopiuje z menedżera haseł **token użytkownika systemowego** (długi ciąg zaczynający się zwykle od `EAA`), nie klucz tajny aplikacji.

Wersja API: najnowsza z developers.facebook.com/docs/graph-api/changelog (w listopadzie 2026: `v26.0`). Każde wywołanie poprzedź wczytaniem pliku kluczy.

```bash
G=https://graph.facebook.com/v26.0; T="$META_ACCESS_TOKEN"
curl -sS --max-time 20 -G "$G/me" --data-urlencode "fields=id,name" --data-urlencode "access_token=$T"
```

### Sprawdzenie połączenia i uprawnień

1. **Połączenie:** `GET /me` (wyżej) zwraca użytkownika systemowego.
2. **Uprawnienia tokenu:** `GET /debug_token` z `input_token` i `access_token` równymi tokenowi. Odczytaj tylko: `is_valid`, `type`, `expires_at` (0 = bez wygaśnięcia), `scopes`.
   ```bash
   curl -sS --max-time 20 -G "$G/debug_token" --data-urlencode "input_token=$T" --data-urlencode "access_token=$T" > /tmp/luka-meta.json; grep -o '"is_valid":[a-z]*\|"type":"[A-Z_]*"\|"expires_at":[0-9]*\|"scopes":\[[^]]*\]' /tmp/luka-meta.json; rm -f /tmp/luka-meta.json
   ```
   Do odczytu potrzebne `ads_read`. Do tworzenia reklam `ads_management`. Do reklam z grafiką publikowanych jako strona `pages_manage_ads`, `pages_read_engagement` i `pages_show_list`, a dla Instagrama `instagram_basic`. Do numerów firmy `business_management`.
3. **Konta reklamowe:** `GET /me/adaccounts` z `fields=id,name,account_status,currency,disable_reason`. `account_status` 1 = aktywne. Sprawdź, czy jest konto z notatki.
4. **Strona przypisana do użytkownika systemowego:** `GET /me/accounts` z `fields=id,name,tasks`. Strona z notatki musi być na liście, a `tasks` musi zawierać `ADVERTISE`. Instagram strony: `GET /ID_STRONY` z `fields=instagram_business_account{id,username}`.
5. **Tryb aplikacji:** API tego nie pokazuje. Poproś o zrzut górnego paska panelu aplikacji (developers.facebook.com/apps → aplikacja): przełącznik „Tryb aplikacji” ma być na „Na żywo” (Live). W trybie deweloperskim reklama z grafiką kończy się błędem „created by an app that is in development mode”.

Przy każdym punkcie zapisz: **jest** albo **brakuje**. Każdy brak dopisz do listy na przerwę z krokami w panelu Meta:
- brak uprawnienia: Ustawienia firmy (business.facebook.com/settings) → Użytkownicy → Użytkownicy systemowi → wybierz użytkownika → Wygeneruj nowy token → zaznacz brakujące uprawnienia → zapisz nowy token w menedżerze haseł i w pliku kluczy,
- strona nieprzypisana: ten sam użytkownik systemowy → Przypisz zasoby → Strony → strona sklepu → uprawnienie do reklam,
- konto reklamowe nieprzypisane: Przypisz zasoby → Konta reklamowe → konto → Zarządzaj kampaniami,
- tryb deweloperski: panel aplikacji → przełącznik trybu → Na żywo (wymaga adresu polityki prywatności w ustawieniach podstawowych aplikacji).

**Jedno zdanie o możliwościach**, np.: „Widzę konto Różowa Ćma i mogę czytać wyniki oraz tworzyć wyłączone kampanie. Niczego nie włączę i nie wydam pieniędzy.” Albo: „Mogę tylko czytać wyniki, bo token nie ma uprawnienia do zarządzania reklamami.”

### Odczyt wyników (tylko odczyt)

Reklamy i posty promowane z ostatnich 90 dni, także zakończone:
```bash
curl -sS --max-time 60 -G "$G/act_ID/insights" --data-urlencode "level=ad" --data-urlencode "date_preset=last_90d" --data-urlencode "fields=campaign_name,adset_name,ad_name,objective,spend,impressions,reach,clicks,actions,cost_per_action_type,purchase_roas" --data-urlencode 'filtering=[{"field":"ad.effective_status","operator":"IN","value":["ACTIVE","PAUSED","CAMPAIGN_PAUSED","ADSET_PAUSED","ARCHIVED","DELETED","WITH_ISSUES"]}]' --data-urlencode "limit=200" --data-urlencode "access_token=$T" > /tmp/luka-wyniki.json
```
Przeczytaj plik, przy `paging.next` pobierz kolejną stronę, potem usuń plik. Posty promowane przyciskiem „Promuj” zwykle są w koncie jako osobne kampanie. Gdy ich nie widać, powiedz to.

Tabela dla właściciela: nazwa, cel (po ludzku), wydano (zł), co z tego wyszło (zakupy, kliknięcia albo wyświetlenia, zależnie od celu), koszt jednego wyniku. Najlepsza i najgorsza reklama z powodem. Porównuj reklamy o tym samym celu. Liczby to obserwacja z datą odczytu. Ocena według `tryb-analiza.md`, `mechanizmy.md` i `rentownosc.md`.

### Tworzenie (po „OK” na plan, zawsze wyłączone)

Kolejność: kampania → zestaw reklam → grafika → kreacja → reklama. Po każdym kroku zapisz identyfikator w `stan.md` kampanii. Gdy Meta zwróci błąd, przetłumacz go jednym zdaniem i sprawdź pola w aktualnej dokumentacji (developers.facebook.com/docs/marketing-api). Nie ponawiaj w kółko: po dwóch nieudanych próbach przejdź na „dam Ci do wklejenia”.

1. **Kampania** `POST /act_ID/campaigns`: `name`, `objective` (np. `OUTCOME_SALES`, `OUTCOME_TRAFFIC`), `status=PAUSED`, `special_ad_categories=[]`. Budżet na poziomie zestawu: dodaj `is_adset_budget_sharing_enabled=false` (wymagane od v24).
2. **Zestaw reklam** `POST /act_ID/adsets`: `campaign_id`, `name`, `daily_budget` w groszach (50 zł = 5000), `billing_event=IMPRESSIONS`, `optimization_goal` według tabeli „Za co płacimy” z `plan-i-ustawienie.md` (przy zakupach `promoted_object` z `pixel_id` i `custom_event_type=PURCHASE`), `targeting` (kraj `PL`, wiek, wykluczenie kupujących, automatyczne umiejscowienia), `start_time` w przyszłości, `status=PAUSED`. Przy kierowaniu na Unię Europejską Meta wymaga `dsa_beneficiary` i `dsa_payor` (nazwa firmy z `dane/sklep.md`).
3. **Grafika** `POST /act_ID/adimages` z plikiem: `curl -sS -F "filename=@ścieżka.jpg" -F "access_token=$T" "$G/act_ID/adimages"`. Zapisz zwrócony `hash`.
4. **Kreacja** `POST /act_ID/adcreatives`: `object_story_spec` z `page_id`, `instagram_user_id` (od v22 zamiast `instagram_actor_id`) i `link_data` (`image_hash`, `link` do konkretnego produktu, `message`, `name`, `call_to_action` np. `SHOP_NOW`). Tekst według zasad z `tryb-zasady.md`.
5. **Reklama** `POST /act_ID/ads`: `name`, `adset_id`, `creative={"creative_id":"..."}`, `status=PAUSED`.
6. **Odczyt kontrolny:** pobierz kampanię, zestaw i reklamę z polem `effective_status`. Wszystko musi być wyłączone (`PAUSED`). Pokaż podgląd: `GET /ID_REKLAMY/previews` z `ad_format=MOBILE_FEED_STANDARD` (link do podglądu).
7. Po tworzeniu sprawdź w Menedżerze reklam ulepszenia Advantage+ dla kreacji i wyłącz te, które zmieniają wygląd produktu (`skuteczne-reklamy-2026.md`).

Na koniec powiedz: „Kampania jest gotowa i wyłączona. Sprawdź podgląd. Włączasz ją Ty w Menedżerze reklam: od tej chwili wyda najwyżej [kwota] dziennie.”

## Gdy połączenie nie działa

Spróbuj naprawić raz (wczytanie pliku, zły token, brak uprawnienia). Gdy dalej nie działa, powiedz jednym zdaniem: „Połączymy to w przerwie, do tego czasu klikasz Ty”, dopisz brak do listy na przerwę i pracuj w trybie „dam Ci do wklejenia”. Po przerwie sprawdź połączenie jeszcze raz i wróć do pracy na koncie.

**Brak konta reklamowego:** kampanię zrobimy przyciskiem „Promuj” przy poście na Instagramie albo Facebooku. Daj instrukcję krok po kroku (cel, odbiorcy, budżet, czas), a Luka przygotuje post i tekst.

## Zapis

Sekcja „Połączenie z kontem” w `wyniki/meta-ads/README.md` (szablon w `szablony.md`): droga (A, B albo brak), konto reklamowe, strona, Instagram, co Luka może (odczyt / tworzenie wyłączonych), braki, data sprawdzenia. Bez tokenu.
