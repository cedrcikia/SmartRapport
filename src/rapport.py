# rapport.py - Person D - US-12
# Rapport als Textdatei speichern

import os

from src.berechnung import baue_uebersicht_zeilen, berechne_monat
from src.hilfen import (baue_rapport_dateiname, baue_rapport_pfad,
                        berechne_abgabetermin,
                        filtere_eintraege_nach_monat, frage_ja_nein,
                        frage_monat, schreibe_zeilen_in_datei)
from src.verwaltung import baue_eintragszeilen

TRENNLINIE = "-" * 40


def baue_rapport(monat, monats_eintraege, einstellungen):
    """Baut alle Zeilen des Rapports. Schreibt noch keine Datei."""
    ergebnis = berechne_monat(monats_eintraege, einstellungen)
    zeilen = [f"SMARTRAPPORT - RAPPORT {monat}",
              f"Abgabetermin: {berechne_abgabetermin(monat)}",
              TRENNLINIE]
    # extend hängt alle Zeilen der anderen Liste an
    zeilen.extend(baue_eintragszeilen(monats_eintraege))
    zeilen.append(TRENNLINIE)
    zeilen.extend(baue_uebersicht_zeilen(ergebnis, einstellungen))
    return zeilen


def speichere_rapport(eintraege, einstellungen):
    """US-12: Fragt den Monat und speichert den Rapport."""
    monat = frage_monat()
    monats_eintraege = filtere_eintraege_nach_monat(eintraege, monat)
    if len(monats_eintraege) == 0:
        print("Keine Einträge - Rapport nicht erstellt.")
        return

    pfad = baue_rapport_pfad(monat)
    # Eine vorhandene Datei nur nach Rückfrage überschreiben
    if os.path.exists(pfad):
        frage = "Datei existiert bereits. Überschreiben? (j/n)"
        if not frage_ja_nein(frage):
            print("Rapport nicht gespeichert.")
            return

    zeilen = baue_rapport(monat, monats_eintraege, einstellungen)
    if schreibe_zeilen_in_datei(pfad, zeilen):
        print(f"Rapport gespeichert als {baue_rapport_dateiname(monat)}")
