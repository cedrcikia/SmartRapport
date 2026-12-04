# main.py - Person B - Hauptmenü von SmartRapport
# Start der App im Hauptordner: python main.py

import os
from datetime import date

from src.berechnung import zeige_uebersicht
from src.einstellungen import (aendere_einstellungen,
                               frage_erste_einstellungen,
                               lade_einstellungen)
from src.erfassung import trage_arbeitstag_ein
from src.erinnerung import zeige_erinnerung
from src.hilfen import frage_menue
from src.pfade import EINSTELLUNGEN_DATEI, lege_daten_ordner_an
from src.rapport import speichere_rapport
from src.speicher import lade_eintraege
from src.verwaltung import aendere_oder_loesche_eintrag, zeige_eintraege


def frage_hauptmenue():
    """Zeigt das Hauptmenü und gibt die gewählte Nummer zurück."""
    print()
    print("[SMARTRAPPORT - HAUPTMENÜ]")
    return frage_menue(["Arbeitstag eintragen",
                        "Einträge anzeigen",
                        "Eintrag ändern oder löschen",
                        "Übersicht anzeigen",
                        "Rapport speichern",
                        "Einstellungen ändern",
                        "Beenden"], False)


def fuehre_menuepunkt_aus(wahl, eintraege, einstellungen):
    """Führt den Menüpunkt aus. False heisst: App beenden."""
    if wahl == 1:
        trage_arbeitstag_ein(eintraege)
    elif wahl == 2:
        zeige_eintraege(eintraege)
    elif wahl == 3:
        aendere_oder_loesche_eintrag(eintraege)
    elif wahl == 4:
        zeige_uebersicht(eintraege, einstellungen)
    elif wahl == 5:
        speichere_rapport(eintraege, einstellungen)
    elif wahl == 6:
        aendere_einstellungen(einstellungen)
    else:
        print("Auf Wiedersehen!")
        return False
    return True


def lade_startdaten():
    """Lädt beim Start die Einstellungen und Einträge und zeigt die
    Erinnerung an den Abgabetermin. Beim ersten Start fragt sie
    zuerst Stundenlohn und Sollzeit.
    """
    lege_daten_ordner_an()
    # Gibt es die Einstellungen noch nicht, ist es der erste Start
    erster_start = not os.path.exists(EINSTELLUNGEN_DATEI)
    einstellungen = lade_einstellungen()
    if erster_start:
        frage_erste_einstellungen(einstellungen)
    eintraege = lade_eintraege()
    zeige_erinnerung(date.today())
    return einstellungen, eintraege


def starte_app():
    """Startet die App und zeigt das Menü, bis Beenden gewählt wird."""
    # try/except: Strg+C oder Strg+Z beenden die App ohne Fehlertext.
    # Gespeichert ist schon alles, weil jede Änderung sofort gespeichert
    # wird. Eine Zeile reicht für beide Fehlerarten.
    try:
        einstellungen, eintraege = lade_startdaten()
        menue_laeuft = True
        while menue_laeuft:
            try:
                wahl = frage_hauptmenue()
                menue_laeuft = fuehre_menuepunkt_aus(wahl, eintraege,
                                                     einstellungen)
            except ValueError:
                # ausgelöst von lies_eingabe, wenn jemand z eingibt
                print("Zurück zum Hauptmenü.")
    except (KeyboardInterrupt, EOFError):
        print()
        print("Programm beendet.")


# Nur starten, wenn diese Datei direkt ausgeführt wird
if __name__ == "__main__":
    starte_app()
