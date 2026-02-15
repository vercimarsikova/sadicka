# Sadička

Program na pomoc so sadením v záhradke.

## Popis

Sadička je program v príkazovom riadku, ktorý pomáha ľuďom, ktorí sadia vo vlastnej záhradke. Program poskytuje:
- Rozbor aktuálneho počasia pre sadenie
- Aktuálne tipy na sadenie
- Možnosť uloženia aktuálnej polohy
- Denníček posadených rastlín

## Inštalácia

1. Uistite sa, že máte nainštalovaný Python 3.7 alebo novší
2. Nainštalujte potrebné závislosti:
```bash
pip install -r requirements.txt
```

**Poznámka:** Modul `keyboard` môže vyžadovať administrátorské práva na Windows. Ak šípky nefungujú, program automaticky použije číselný vstup.

## Použitie

Spustite program:
```bash
python sadicka.py
```

### Ovládanie menu:
- **Šípky ↑↓** - výber položky (ak je nainštalovaný modul `keyboard`)
- **Čísla 1-5** - priamy výber položky
- **Enter** - potvrdenie výberu

### Menu položky:
1. **Rozbor aktuálneho počasia pre sadenie** - vyhľadá informácie o počasí a poskytne rady
2. **Aktuálne tipy na sadenie** - vyhľadá aktuálne tipy na sadenie podľa mesiaca
3. **Zadanie aktuálnej polohy** - uloženie mesta/oblasti pre presnejšie informácie
4. **Denníček čo už je posadené** - záznamy o tom, čo ste posadili
5. **Ukončiť program**

## Štruktúra projektu

- `sadicka.py` - hlavný program
- `requirements.txt` - závislosti projektu
- `poloha.json` - uložená poloha používateľa (vytvorí sa automaticky)
- `dennicek.json` - záznamy denníčka (vytvorí sa automaticky)

## Budúce funkcie

- Pripojenie na internetové API pre presné informácie o počasí
- Integrácia s ChatGPT alebo inými AI nástrojmi
- Rozšírené funkcie denníčka
