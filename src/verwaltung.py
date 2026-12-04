# verwaltung.py - Person C - US-07 und US-08
# Einträge anzeigen, ändern und löschen

from src.erfassung import frage_datum, frage_pause, frage_uhrzeit
from src.hilfen import (berechne_arbeitszeit_min, frage_ja_nein,
                        frage_menue, frage_monats_eintraege,
                        ist_nur_ziffern, lies_eingabe,
                        wandle_minuten_in_text_um,
                        wandle_zeit_in_minuten_um)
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
    monat, monats_eintraege = frage_monats_eintraege(eintraege)
    if len(monats_eintraege) > 0:
        zeige_liste(monats_eintraege)


def waehle_eintrag(monats_eintraege):
    """Fragt die Nummer eines Eintrags, bis sie gültig ist, und gibt
    den Eintrag zurück.
    """
    while True:
        eingabe = lies_eingabe("Nummer")
        # Erst auf Ziffern prüfen, dann int(): "abc" stürzt so nicht ab
        if (ist_nur_ziffern(eingabe)
                and 1 <= int(eingabe) <= len(monats_eintraege)):
            # Die Liste beginnt bei 0, die Anzeige bei 1
            return monats_eintraege[int(eingabe) - 1]
        print("Ungültige Nummer.")


def ist_arbeitszeit_gueltig(eintrag):
    """True, wenn das Ende nach dem Start liegt und die Pause kürzer
    ist als die Zeit dazwischen (es bleibt mehr als 0 Minuten Arbeit).
    """
    return berechne_arbeitszeit_min(eintrag) > 0


def frage_neuen_eintrag(eintraege, eintrag, wahl):
    """Fragt den einen Wert, den die Person ändern will (1 Datum,
    2 Start, 3 Ende, 4 Pause). Gibt eine Kopie des Eintrags mit dem
    neuen Wert zurück.
    """
    neuer_eintrag = eintrag.copy()
    if wahl == 1:
        # Ohne den Eintrag selbst, damit sein altes Datum erlaubt ist
        andere_eintraege = eintraege.copy()
        andere_eintraege.remove(eintrag)
        neuer_eintrag["datum"] = frage_datum(andere_eintraege)
    elif wahl == 2:
        neuer_eintrag["start"] = frage_uhrzeit("Start (HH:MM)")
    elif wahl == 3:
        neuer_eintrag["ende"] = frage_uhrzeit("Ende (HH:MM)")
    else:
        dauer_min = (wandle_zeit_in_minuten_um(eintrag["ende"])
                     - wandle_zeit_in_minuten_um(eintrag["start"]))
        neuer_eintrag["pause_min"] = frage_pause(dauer_min)
    return neuer_eintrag


def aendere_eintrag(eintraege, eintrag):
    """US-08: fragt, welcher Wert geändert wird, und speichert. Die
    Person kann nacheinander mehrere Werte ändern und beendet mit z.
    """
    while True:
        print(f"Eintrag: {eintrag['datum']}  {eintrag['start']}-"
              f"{eintrag['ende']}  Pause {eintrag['pause_min']} Min")
        print("Was möchtest du ändern?")
        wahl = frage_menue(["Datum", "Start", "Ende", "Pause"])
        neuer_eintrag = frage_neuen_eintrag(eintraege, eintrag, wahl)
        if not ist_arbeitszeit_gueltig(neuer_eintrag):
            print("Start, Ende und Pause passen nicht zusammen.")
            continue
        # Am gleichen Platz ersetzen und sofort speichern
        eintraege[eintraege.index(eintrag)] = neuer_eintrag
        eintrag = neuer_eintrag
        if speichere_eintraege(eintraege):
            print("Eintrag geändert")


def loesche_eintrag(eintraege, eintrag):
    """US-08: löscht den Eintrag nach Rückfrage."""
    if frage_ja_nein("Wirklich löschen? (j/n)"):
        eintraege.remove(eintrag)
        speichere_eintraege(eintraege)


def aendere_oder_loesche_eintrag(eintraege):
    """US-08: Monat und Eintrag wählen, dann ändern oder löschen."""
    monat, monats_eintraege = frage_monats_eintraege(eintraege)
    if len(monats_eintraege) == 0:
        return

    zeige_liste(monats_eintraege)
    eintrag = waehle_eintrag(monats_eintraege)
    wahl = frage_menue(["Ändern", "Löschen"])
    if wahl == 1:
        aendere_eintrag(eintraege, eintrag)
    else:
        loesche_eintrag(eintraege, eintrag)
