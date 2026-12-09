# Szablony plików

## `wyniki/rentownosc/[ROK]-Q[N]/podsumowanie.md`

```markdown
# Rentowność: [kwartał] ([miesiąc 1], [miesiąc 2], [miesiąc 3])

Policzone: [data]. Arkusz: rentownosc-[ROK]-Q[N].xlsx. Kwoty netto, bez VAT.

## Drabina kwartału

| Piętro | [m1] | [m2] | [m3] | Kwartał | % przychodu |
|---|---|---|---|---|---|
| Przychód netto | | | | | 100% |
| Marża I stopnia | | | | | |
| Marża II stopnia przed reklamami (CM2) | | | | | |
| Reklamy płatne | | | | | |
| CM3, po reklamach | | | | | |
| Koszty stałe | | | | | |
| Zysk operacyjny (EBIT) | | | | | |

## Wskaźniki kwartału

AOV: … | Zwroty: …% zamówień | Konwersja: …% | MER: … | POAS: … | Max CPA: … zł | Próg ROAS netto: … | CAC: … zł | LTV : CAC: …

## Co z tego wynika
1. …
2. …
3. …

## Działania na następny kwartał
1. … (cel liczbowy, kto, do kiedy)
2. …
3. …

## Porównanie z poprzednim kwartałem
(tylko gdy istnieje: przychód, marża I %, CM2 %, CM3 %, marża netto %, POAS, AOV; strzałka w górę lub w dół)

## Braki i szacunki
- [pole]: [co brakuje albo jak oszacowano]
```

## `wyniki/rentownosc/README.md`

```markdown
# Rentowność sklepu: kwartały

| Kwartał | Przychód netto | Marża I % | CM2 % | CM3 % | Marża netto % | POAS | Plik |
|---|---|---|---|---|---|---|---|
| III kw. 2026 | | | | | | | 2026-Q3/rentownosc-2026-Q3.xlsx |

Pusty szablon na kolejny kwartał: szablon-rentownosci.xlsx
Następne liczenie: pierwsze dni po [koniec kolejnego kwartału].
```

## `dane/rentownosc.md` (po zgodzie)

Krótki plik dla innych umiejętności (`meta`, `black-week`). Tylko wskaźniki na zamówienie i procenty z ostatniego kwartału.

```markdown
# Rentowność: najważniejsze progi

Z kwartału: [kwartał], policzone [data]. Szczegóły: wyniki/rentownosc/[ROK]-Q[N]/podsumowanie.md

- Średni koszyk netto (AOV): … zł
- Marża I stopnia: …%
- Marża CM2 (po kosztach zamówienia, przed reklamami): …% przychodu, … zł na zamówienie
- Max CPA (średnio dla sklepu): … zł
- Próg ROAS netto: … (ROAS z panelu Meta przed porównaniem podziel przez 1,23)
- Zwroty: …% zamówień
- Marża netto (EBIT): …%
```

## Linia w `stan.md`

`- [data] Zrobione: rentowność [kwartał], marża netto X%, POAS Y. Szczegóły: wyniki/rentownosc/[ROK]-Q[N]/podsumowanie.md`

## Raport do społeczności (tylko procenty, bez kwot)

```text
Rentowność [kwartał]: marża I X% | CM2 X% | CM3 X% | marża netto X% | POAS X | zwroty X% | największy koszt po towarze: [nazwa] | działanie nr 1: [jedno zdanie]
```
