#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sadička - Program na pomoc so sadením v záhradke
"""

import json
import os
import webbrowser
from datetime import datetime
import requests
from bs4 import BeautifulSoup
import sys

# Pokus o import modulu pre šípky
HAS_KEYBOARD = False
try:
    import keyboard
    HAS_KEYBOARD = True
except ImportError:
    pass

# Cesty k súborom
POLOHA_FILE = "poloha.json"
DENNICEK_FILE = "dennicek.json"


def clear_screen():
    """Vyčistí obrazovku"""
    os.system('cls' if os.name == 'nt' else 'clear')


def nacitaj_polohu():
    """Načíta uloženú polohu"""
    if os.path.exists(POLOHA_FILE):
        with open(POLOHA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None


def uloz_polohu(mesto):
    """Uloží polohu do súboru"""
    data = {
        "mesto": mesto,
        "datum": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    with open(POLOHA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"\n✓ Poloha '{mesto}' bola uložená!")
    input("\nStlačte Enter pre pokračovanie...")


def rozbor_pocasia():
    """Vyhľadá informácie o aktuálnom počasí pre sadenie"""
    clear_screen()
    print("=" * 60)
    print("ROZBOR AKTUÁLNEHO POČASIA PRE SADIENIE")
    print("=" * 60)
    
    poloha = nacitaj_polohu()
    if poloha:
        mesto = poloha.get("mesto", "Slovensko")
        print(f"\nPoloha: {mesto}")
    else:
        mesto = "Slovensko"
        print("\nPoloha nie je nastavená. Používam všeobecné informácie.")
    
    print("\nVyhľadávam informácie o počasí...")
    
    # Vyhľadanie na internete pomocou Google
    query = f"počasie {mesto} sadenie záhrada"
    search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    
    print(f"\nOtváram vyhľadávanie: {search_url}")
    print("\nInformácie o počasí pre sadenie:")
    print("- Teplota by mala byť stabilná (nad 10°C pre väčšinu rastlín)")
    print("- Pôda by mala byť vlhká, ale nie premočená")
    print("- Vyhnite sa sadeniu pri silnom vetre alebo mraze")
    print("- Najlepší čas na sadenie je ráno alebo večer")
    
    try:
        webbrowser.open(search_url)
    except:
        pass
    
    input("\n\nStlačte Enter pre návrat do menu...")


def tipy_na_sadenie():
    """Vyhľadá aktuálne tipy na sadenie"""
    clear_screen()
    print("=" * 60)
    print("AKTUÁLNE TIPY NA SADIENIE")
    print("=" * 60)
    
    mesiac = datetime.now().strftime("%B")
    print(f"\nAktuálny mesiac: {mesiac}")
    print("\nVyhľadávam aktuálne tipy na sadenie...")
    
    # Vyhľadanie na internete
    query = f"sadenie {mesiac} tipy záhrada"
    search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    
    print(f"\nOtváram vyhľadávanie: {search_url}")
    print("\nVšeobecné tipy na sadenie:")
    print("- Pripravte pôdu pred sadením (kyprenie, hnojenie)")
    print("- Vyberte správne miesto pre každú rastlinu (slnečné/tieň)")
    print("- Dodržiavajte odporúčané rozostupy medzi rastlinami")
    print("- Pravidelne zalievajte, najmä počas prvých týždňov")
    print("- Chráňte mladé rastliny pred škůdcami")
    
    try:
        webbrowser.open(search_url)
    except:
        pass
    
    input("\n\nStlačte Enter pre návrat do menu...")


def zadaj_polohu():
    """Umožní používateľovi zadať a uložiť aktuálnu polohu"""
    clear_screen()
    print("=" * 60)
    print("ZADANIE AKTUÁLNEJ POLOHY")
    print("=" * 60)
    
    aktualna_poloha = nacitaj_polohu()
    if aktualna_poloha:
        print(f"\nAktuálna poloha: {aktualna_poloha.get('mesto', 'Nezadané')}")
        print(f"Dátum nastavenia: {aktualna_poloha.get('datum', 'Nezadaný')}")
    
    print("\nZadajte názov mesta alebo oblasti:")
    mesto = input("> ").strip()
    
    if mesto:
        uloz_polohu(mesto)
    else:
        print("\nPoloha nebola zadaná.")
        input("\nStlačte Enter pre návrat do menu...")


def dennicek():
    """Umožní používateľovi zadať a uložiť záznam do denníčka"""
    clear_screen()
    print("=" * 60)
    print("DENNÍČEK - ČO UŽ JE POSADENÉ")
    print("=" * 60)
    
    # Načítanie existujúcich záznamov
    záznamy = []
    if os.path.exists(DENNICEK_FILE):
        with open(DENNICEK_FILE, 'r', encoding='utf-8') as f:
            záznamy = json.load(f)
    
    # Zobrazenie existujúcich záznamov
    if záznamy:
        print("\nExistujúce záznamy:")
        print("-" * 60)
        for i, zaznam in enumerate(záznamy[-5:], 1):  # Zobrazí posledných 5
            print(f"{i}. {zaznam.get('datum', 'Nezadaný')} - {zaznam.get('text', '')}")
        print("-" * 60)
    else:
        print("\nZatiaľ žiadne záznamy.")
    
    print("\nZadajte nový záznam (čo ste dnes posadili):")
    text = input("> ").strip()
    
    if text:
        novy_zaznam = {
            "datum": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "text": text
        }
        záznamy.append(novy_zaznam)
        
        with open(DENNICEK_FILE, 'w', encoding='utf-8') as f:
            json.dump(záznamy, f, ensure_ascii=False, indent=2)
        
        print(f"\n✓ Záznam bol uložený!")
    else:
        print("\nZáznam nebol zadaný.")
    
    input("\nStlačte Enter pre návrat do menu...")


def zobraz_menu(vybrana_polozka):
    """Zobrazí hlavné menu"""
    clear_screen()
    print("=" * 60)
    print("Ahoj, ja som Sadička, budem Ti pomáhať so sadením.")
    print("=" * 60)
    print()
    
    polozky = [
        "1. Rozbor aktuálneho počasia pre sadenie",
        "2. Aktuálne tipy na sadenie",
        "3. Zadanie aktuálnej polohy",
        "4. Denníček čo už je posadené",
        "5. Ukončiť program"
    ]
    
    for i, polozka in enumerate(polozky, 1):
        if i == vybrana_polozka:
            print(f"  > {polozka} <")
        else:
            print(f"    {polozka}")
    
    print()
    print("=" * 60)
    print("Použite šípky ↑↓ na výber a Enter na potvrdenie")
    print("Alebo zadajte číslo položky (1-5)")


def hlavne_menu():
    """Hlavná funkcia menu"""
    vybrana_polozka = 1
    
    while True:
        zobraz_menu(vybrana_polozka)
        
        if HAS_KEYBOARD:
            # Použitie keyboard modulu pre šípky
            print("\nPoužite šípky ↑↓ na výber a Enter na potvrdenie")
            print("Alebo zadajte číslo (1-5) a stlačte Enter")
            
            potvrdene = False
            while not potvrdene:
                try:
                    event = keyboard.read_event(suppress=True)
                    if event.event_type == keyboard.KEY_DOWN:
                        if event.name == 'up':
                            vybrana_polozka = max(1, vybrana_polozka - 1)
                            # Obnovíme menu s novým výberom
                            zobraz_menu(vybrana_polozka)
                            print("\nPoužite šípky ↑↓ na výber a Enter na potvrdenie")
                            print("Alebo zadajte číslo (1-5) a stlačte Enter")
                        elif event.name == 'down':
                            vybrana_polozka = min(5, vybrana_polozka + 1)
                            # Obnovíme menu s novým výberom
                            zobraz_menu(vybrana_polozka)
                            print("\nPoužite šípky ↑↓ na výber a Enter na potvrdenie")
                            print("Alebo zadajte číslo (1-5) a stlačte Enter")
                        elif event.name == 'enter':
                            # Potvrdenie výberu
                            potvrdene = True
                            break
                        elif event.name.isdigit():
                            cislo = int(event.name)
                            if 1 <= cislo <= 5:
                                vybrana_polozka = cislo
                                # Obnovíme menu s novým výberom
                                zobraz_menu(vybrana_polozka)
                                print("\nPoužite šípky ↑↓ na výber a Enter na potvrdenie")
                                print("Alebo zadajte číslo (1-5) a stlačte Enter")
                                # Čakáme na Enter
                                keyboard.wait('enter')
                                potvrdene = True
                                break
                except Exception:
                    # Fallback na číselný vstup
                    potvrdene = True
                    break
        else:
            # Fallback na číselný vstup
            try:
                vstup = input("\nVyberte možnosť (1-5): ").strip()
                if vstup.isdigit():
                    vybrana_polozka = int(vstup)
                else:
                    continue
            except (KeyboardInterrupt, EOFError):
                vybrana_polozka = 5  # Ukončiť
            except:
                continue
        
        # Spracovanie výberu
        if vybrana_polozka == 1:
            rozbor_pocasia()
        elif vybrana_polozka == 2:
            tipy_na_sadenie()
        elif vybrana_polozka == 3:
            zadaj_polohu()
        elif vybrana_polozka == 4:
            dennicek()
        elif vybrana_polozka == 5:
            clear_screen()
            print("\nĎakujeme za použitie Sadičky! Tešíme sa na ďalšie sadenie! 🌱\n")
            break


if __name__ == "__main__":
    try:
        hlavne_menu()
    except KeyboardInterrupt:
        print("\n\nProgram bol ukončený.")
    except Exception as e:
        print(f"\nNastala chyba: {e}")
        input("\nStlačte Enter pre ukončenie...")
