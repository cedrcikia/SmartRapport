# verwaltung.py - Person C - US-07 und US-08
# Einträge anzeigen, ändern und löschen

from src.erfassung import frage_eintrag
from src.hilfen import (berechne_arbeitszeit_min,
                        filtere_eintraege_nach_monat, frage_ja_nein,
                        frage_monat, ist_nur_ziffern, lies_eingabe,
                        wandle_minuten_in_text_um)
from src.speicher import speichere_eintraege


def baue_eintragszeilen(monats_eintraege):
    """Baut für jeden Eintrag eine nummerierte Zeile und am Schluss
    das Total. Die Liste (US-07) und der Rapport (US-12) nutzen sie.
    """
    zeilen = []
    laufnummer = 0
    total_min = 0
    for eintrag in monats_eintraege:
        laufnummer += 1
        arbeits_min = berechne_arbeitszeit_min(eintrag)
        total_min += arbeits_min
        zeilen.append(f"{laufnummer}. {eintrag['datum']}  "
                      f"{eintrag['start']}-{eintrag['ende']}  "
                      f"Pause {eintrag['pause_min']} Min  "
                      f"{wandle_minuten_in_text_um(arbeits_min)}")
    zeilen.append(f"Total: {wandle_minuten_in_text_um(total_min)}")
    return zeilen


def zeige_liste(monats_eintraege):
    """Gibt die Zeilen der Einträge auf dem Bildschirm aus."""
    for zeile in baue_eintragszeilen(monats_eintraege):
        print(zeile)


def zeige_eintraege(eintraege):
    """US-07: fragt den Monat und zeigt dessen Einträge."""
    monat = frage_monat()
    monats_eintraege = filtere_eintraege_nach_monat(eintraege, monat)
    if len(monats_eintraege) == 0:
        print(f"Keine Einträge für {monat}.")
    else:
        zeige_liste(monats_eintraege)


def waehle_eintrag(monats_eintraege):
    """Fragt die Nummer eines Eintrags, bis sie gültig ist, und gibt
    den Eintrag zurück.
    """
    anzahl = len(monats_eintraege)
    eingabe = lies_eingabe("Nummer: ")
    # Erst auf Ziffern prüfen, dann int(): "abc" stürzt so nicht ab
    while (not ist_nur_ziffern(eingabe)
           or int(eingabe) < 1 or int(eingabe) > anzahl):
        print("Ungültige Nummer.")
        eingabe = lies_eingabe("Nummer: ")
    # Die Liste beginnt bei 0, die Anzeige bei 1
    return monats_eintraege[int(eingabe) - 1]


def frage_aendern_oder_loeschen():
    """Fragt "1" (ändern) oder "2" (löschen), bis die Wahl passt."""
    wahl = lies_eingabe("1 = ändern, 2 = löschen: ")
    while wahl != "1" and wahl != "2":
        print("Ungültige Wahl.")
        wahl = lies_eingabe("1 = ändern, 2 = löschen: ")
    return wahl


def aendere_eintrag(eintraege, eintrag):
    """US-08: ersetzt den Eintrag durch neue Werte."""
    # Zuerst entfernen, damit sein Datum wieder frei ist
    eintraege.remove(eintrag)
    neuer_eintrag = frage_eintrag(eintraege)
    eintraege.append(neuer_eintrag)
    speichere_eintraege(eintraege)


def loesche_eintrag(eintraege, eintrag):
    """US-08: löscht den Eintrag nach Rückfrage."""
    if frage_ja_nein("Wirklich löschen? (j/n)"):
        eintraege.remove(eintrag)
        speichere_eintraege(eintraege)


def aendere_oder_loesche_eintrag(eintraege):
    """US-08: Monat und Eintrag wählen, dann ändern oder löschen."""
    monat = frage_monat()
    monats_eintraege = filtere_eintraege_nach_monat(eintraege, monat)
    if len(monats_eintraege) == 0:
        print(f"Keine Einträge für {monat}.")
        return

    zeige_liste(monats_eintraege)
    eintrag = waehle_eintrag(monats_eintraege)
    if frage_aendern_oder_loeschen() == "1":
        aendere_eintrag(eintraege, eintrag)
    else:
        loesche_eintrag(eintraege, eintrag)
