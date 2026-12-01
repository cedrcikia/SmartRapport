# pfade.py - Wo die Dateien der App liegen

import os

# Alle Dateien liegen im Ordner daten/. Darum die App immer im
# Hauptordner des Projekts starten.
DATEN_ORDNER = "daten"
STUNDEN_DATEI = "daten/stunden.txt"
EINSTELLUNGEN_DATEI = "daten/einstellungen.txt"


def lege_daten_ordner_an():
    """Legt den Ordner daten/ an, falls es ihn noch nicht gibt."""
    # exist_ok=True: kein Fehler, wenn der Ordner schon da ist
    os.makedirs(DATEN_ORDNER, exist_ok=True)
