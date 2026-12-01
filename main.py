# main.py - Person B - Hauptmenü von SmartRapport
# Start der App im Hauptordner: python main.py

from datetime import date

from src.berechnung import zeige_uebersicht
from src.einstellungen import (aendere_sollzeit, aendere_stundenlohn,
                               aendere_zuschlag_und_abzuege,
                               lade_einstellungen)
from src.erfassung import trage_arbeitstag_ein
from src.erinnerung import zeige_erinnerung
from src.hilfen import lies_eingabe
from src.pfade import lege_daten_ordner_an
from src.rapport import speichere_rapport
from src.speicher import lade_eintraege
from src.verwaltung import aendere_oder_loesche_eintrag, zeige_eintraege


def zeige_hauptmenue():
    """Zeigt das Hauptmenü."""
    print()
    print("[SMARTRAPPORT - HAUPTMENÜ]")
    print("1. Arbeitstag eintragen")
    print("2. Einträge anzeigen")
    print("3. Eintrag ändern oder löschen")
    print("4. Übersicht anzeigen")
    print("5. Rapport speichern")
    print("6. Stundenlohn ändern")
    print("7. Sollzeit ändern")
    print("8. Zuschlag und Abzüge ändern")
    print("9. Beenden")


def fuehre_menuepunkt_aus(wahl, eintraege, einstellungen):
    """Führt den Menüpunkt aus. False heisst: App beenden."""
    if wahl == "1":
        trage_arbeitstag_ein(eintraege)
    elif wahl == "2":
        zeige_eintraege(eintraege)
    elif wahl == "3":
        aendere_oder_loesche_eintrag(eintraege)
    elif wahl == "4":
        zeige_uebersicht(eintraege, einstellungen)
    elif wahl == "5":
        speichere_rapport(eintraege, einstellungen)
    elif wahl == "6":
        aendere_stundenlohn(einstellungen)
    elif wahl == "7":
        aendere_sollzeit(einstellungen)
    elif wahl == "8":
        aendere_zuschlag_und_abzuege(einstellungen)
    elif wahl == "9":
        print("Auf Wiedersehen!")
        return False
    else:
        print("Ungültige Wahl.")
    return True


def lade_startdaten():
    """Lädt beim Start die Einstellungen und Einträge und zeigt die
    Erinnerung an den Abgabetermin.
    """
    lege_daten_ordner_an()
    einstellungen = lade_einstellungen()
    eintraege = lade_eintraege()
    zeige_erinnerung(date.today())
    return einstellungen, eintraege


def starte_app():
    """Startet die App und zeigt das Menü, bis 9 gewählt wird."""
    einstellungen, eintraege = lade_startdaten()
    menue_laeuft = True
    # try/except: Strg+C oder Strg+Z beenden die App ohne Fehlertext.
    # Gespeichert ist schon alles, weil jede Änderung sofort gespeichert
    # wird.
    try:
        while menue_laeuft:
            zeige_hauptmenue()
            wahl = lies_eingabe("Deine Wahl: ")
            menue_laeuft = fuehre_menuepunkt_aus(wahl, eintraege,
                                                 einstellungen)
    except KeyboardInterrupt:
        print()
        print("Programm beendet.")
    except EOFError:
        print()
        print("Programm beendet.")


# Nur starten, wenn diese Datei direkt ausgeführt wird
if __name__ == "__main__":
    starte_app()
