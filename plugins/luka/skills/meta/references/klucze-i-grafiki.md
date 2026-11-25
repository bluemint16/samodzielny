# Plik kluczy i generator grafik OpenAI

Procedura podłączenia narzędzi do grafik. Korzysta z niej `maszynareklam` (Etap 1) i `meta` (grafiki reklam).

## Zasady bezpieczeństwa (zawsze)

1. **Klucze i tokeny nigdy w rozmowie.** Gdy właściciel wklei klucz do rozmowy: nie zapisuj go, nie używaj, poradź unieważnienie i utworzenie nowego (OpenAI: platform.openai.com → API keys; Meta: nowy token użytkownika systemowego).
2. **Klucze nigdy w folderze sklepu** ani w żadnym pliku w `dane/` i `wyniki/`. Jedyne miejsce: plik kluczy poza folderem, `~/.luka/klucze.env`.
3. **Nigdy nie pokazuj wartości.** Nie używaj `cat`, `env`, `printenv`, `echo $KLUCZ`, `curl -v` ani `set -x`. Sprawdzasz tylko „ustawiony / brak”.
4. Odpowiedzi API zapisuj do pliku tymczasowego i czytaj z nich tylko potrzebne pola.

## Plik kluczy

Ten sam plik służy wszystkim umiejętnościom Luki (OpenAI, Meta, Zernio, Gemini).

**1. Utwórz plik i otwórz go właścicielowi w edytorze** (po jego zgodzie):

macOS:
```bash
mkdir -p ~/.luka && chmod 700 ~/.luka; F=~/.luka/klucze.env; [ -f "$F" ] || printf 'OPENAI_API_KEY=\nMETA_ACCESS_TOKEN=\n' > "$F"; for K in OPENAI_API_KEY META_ACCESS_TOKEN; do grep -q "^$K=" "$F" || printf '%s=\n' "$K" >> "$F"; done; chmod 600 "$F"; open -e "$F"
```
Windows (Git Bash w Claude Code):
```bash
mkdir -p ~/.luka; F=~/.luka/klucze.env; [ -f "$F" ] || printf 'OPENAI_API_KEY=\nMETA_ACCESS_TOKEN=\n' > "$F"; for K in OPENAI_API_KEY META_ACCESS_TOKEN; do grep -q "^$K=" "$F" || printf '%s=\n' "$K" >> "$F"; done; notepad "$(cygpath -w "$F")" &
```

**2. Powiedz dokładnie, co zrobić:** „Otworzyłem plik z kluczami w edytorze. Skopiuj klucz z menedżera haseł i wklej go zaraz po znaku = w linii `OPENAI_API_KEY=`, bez spacji i cudzysłowów. Zapisz plik (Cmd+S albo Ctrl+S) i zamknij. Napisz »gotowe«.” Przy tokenie Meta to samo dla linii `META_ACCESS_TOKEN=`.

**3. Wczytaj klucze na początku każdego polecenia, które ich potrzebuje** (każde polecenie to osobna powłoka):
```bash
L="$HOME/.luka/klucze.env"; [ -f "$L" ] && while IFS='=' read -r k v || [ -n "$k" ]; do k=$(printf '%s' "$k" | tr -d "\r\"' "); v=$(printf '%s' "$v" | tr -d "\r\"' "); case "$k" in OPENAI_API_KEY|META_ACCESS_TOKEN|ZERNIO_API_KEY|GEMINI_API_KEY) [ -n "$v" ] && export "$k=$v";; esac; done < "$L"
```
Klucz ustawiony wcześniej w systemie zostaje, gdy w pliku linia jest pusta.

**4. Sprawdź obecność bez wartości:**
```bash
for K in OPENAI_API_KEY META_ACCESS_TOKEN; do eval "V=\${$K}"; [ -n "$V" ] && echo "$K: ustawiony" || echo "$K: brak"; done; unset V
```

## OpenAI: sprawdzenie klucza i obraz testowy

1. **Klucz działa?** (po wczytaniu pliku):
   ```bash
   curl -sS -o /dev/null -w '%{http_code}\n' --max-time 20 https://api.openai.com/v1/models -H "Authorization: Bearer $OPENAI_API_KEY"
   ```
   200 = działa. 401 = zły albo unieważniony klucz (sprawdź, czy wklejony w całości). 429 = brak środków albo limit.
2. **Który model obrazów:** nazwy modeli często się zmieniają. Pobierz listę i wybierz najnowszy model obrazów, który nie jest wycofywany (sprawdź w dokumentacji: developers.openai.com/api/docs/guides/image-generation):
   ```bash
   curl -sS --max-time 20 https://api.openai.com/v1/models -H "Authorization: Bearer $OPENAI_API_KEY" | grep -o '"id": *"gpt-image[^"]*"'
   ```
3. **Obraz testowy w najniższej jakości** (koszt rzędu 0,01 USD, powiedz to przed wywołaniem):
   ```bash
   curl -sS --max-time 120 https://api.openai.com/v1/images/generations -H "Authorization: Bearer $OPENAI_API_KEY" -H "Content-Type: application/json" -d '{"model":"MODEL","prompt":"A ceramic mug on a wooden table in soft daylight. No extra text, no logo, no watermark.","size":"1024x1024","quality":"low","n":1}' > /tmp/luka-odp.json; grep -o '"b64_json": *"[^"]*"' /tmp/luka-odp.json | sed 's/.*"b64_json": *"//; s/"$//; s#\\/#/#g' | base64 --decode > test-openai.png; ls -lh test-openai.png; grep -o '"message": *"[^"]*"' /tmp/luka-odp.json; rm -f /tmp/luka-odp.json
   ```
   Zapisz obraz w `wyniki/maszyna-reklam/grafiki/` i obejrzyj go. Plik 0 bajtów = błąd: przeczytaj komunikat.
4. **Komunikaty po ludzku:**
   - „organization must be verified”, 403 przy modelu obrazów: OpenAI wymaga weryfikacji organizacji (platform.openai.com → Settings → Organization → Verify). Dopisz do listy na przerwę. Po weryfikacji dostęp potrafi pojawić się dopiero po kilkunastu minutach.
   - „insufficient_quota”, „billing”: trzeba doładować konto (Settings → Billing). Dopisz do listy na przerwę.
   - 401: klucz źle wklejony.
   Gdy generator nie działa, mów: „dam Ci do wklejenia” i przygotuj gotowy prompt do ChatGPT z dokładnym formatem.

## Grafika reklamy: zasady

1. **Format do feedu 4:5** (np. 1080 × 1350). Do relacji i rolek osobno 9:16.
2. **Hasło na grafice: najwyżej 6 słów**, nakładane w układzie HTML (droga A z `${CLAUDE_PLUGIN_ROOT}/skills/socialmedia/references/grafika-narzedzia.md`), żeby polskie znaki i kolory marki były dokładne. Model AI nie pisze tekstu.
3. **Każdy prompt grafiki kończysz zdaniem:** `No extra text, no logo, no watermark.`
4. **Sprzedawany produkt tylko z prawdziwego zdjęcia.** AI tworzy scenę, tło albo kontekst użycia. Produkt nakładasz ze zdjęcia w układzie HTML. Klient musi dostać to, co widział w reklamie.
5. **Pionowy rozmiar z AI:** gdy model przyjmuje boki będące wielokrotnością 16, użyj `1088x1360` i przytnij do 1080 × 1350. Gdy przyjmuje tylko stałe rozmiary, użyj pionowego (np. `1024x1536`) i przytnij do 4:5 w układzie HTML.
6. **Ile grafik:** dokładnie tyle, ile prosi właściciel albo prompt warsztatu. Każda dodatkowa płatna grafika po osobnym „OK”. Licz próby i koszt.
7. Gotową grafikę sprawdź według bramek z `${CLAUDE_PLUGIN_ROOT}/skills/socialmedia/references/bramki-kreacji.md` i zasad z `skuteczne-reklamy-2026.md`. Realistyczny obraz z AI, który można wziąć za prawdziwe zdjęcie, oznacz (art. 50 AI Act).
8. Pliki: `wyniki/meta-ads/kampanie/<nazwa>/grafiki/` (w warsztacie przed kampanią: `wyniki/maszyna-reklam/grafiki/`).
