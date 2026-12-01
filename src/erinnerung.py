# erinnerung.py - Person B - US-09
# Erinnerung an den Abgabetermin

import os

from src.hilfen import baue_rapport_pfad, berechne_abgabetermin
from src.pfade import DATEN_ORDNER

# Januar steht an Stelle 0, darum später heute.month - 1
MONATSNAMEN = ["Januar", "Februar", "März", "April", "Mai", "Juni",
               "Juli", "August", "September", "Oktober", "November",
               "Dezember"]


def baue_erinnerung_text(heute, rapport_ordner=DATEN_ORDNER):
    """Gibt den Hinweistext zurück, oder "" wenn keiner nötig ist.
    heute ist ein Datum (date), so lässt sich jeder Tag testen.
    """
    # aktueller Monat als Text MM.JJJJ, z. B. "10.2026"
    monat = f"{heute.month:02d}.{heute.year}"
    termin = berechne_abgabetermin(monat)
    # termin[0:2] ist der Tag, z. B. "31"
    tage_bis_termin = int(termin[0:2]) - heute.day

    # Erinnern nur 3 Tage vorher bis und mit Abgabetag
    if tage_bis_termin > 3:
        return ""
    # Der Rapport ist schon gespeichert: keine Erinnerung
    if os.path.exists(baue_rapport_pfad(monat, rapport_ordner)):
        return ""

    if tage_bis_termin == 1:
        tage_text = "noch 1 Tag"
    else:
        tage_text = f"noch {tage_bis_termin} Tage"
    monatsname = MONATSNAMEN[heute.month - 1]
    return f"Rapport {monatsname} bis {termin} abgeben - {tage_text}"


def zeige_erinnerung(heute):
    """US-09: zeigt beim Start den Hinweis, falls es einen gibt."""
    text = baue_erinnerung_text(heute)
    if text != "":
        print(text)
