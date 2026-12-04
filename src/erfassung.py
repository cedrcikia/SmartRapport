# erfassung.py - Person B - US-04 und US-05
# Arbeitstag und Pause erfassen

from src.hilfen import (berechne_arbeitszeit_min, frage_zahl,
                        hat_eintrag_fuer_datum,
                        ist_gueltige_uhrzeit, ist_gueltiges_datum,
                        ist_nur_ziffern, lies_eingabe,
                        wandle_minuten_in_text_um,
                        wandle_zeit_in_minuten_um)
from src.speicher import speichere_eintraege


def frage_datum(eintraege):
    """US-04: fragt Tag, Monat und Jahr einzeln, bis das Datum es gibt
    und noch frei ist. Gibt es als Text "TT.MM.JJJJ" zurück.
    """
    # while True läuft, bis return die Funktion beendet
    while True:
        tag = frage_zahl("Tag (1-31)", 1, 31)
        monat = frage_zahl("Monat (1-12)", 1, 12)
        jahr = frage_zahl("Jahr (z.B. 2026)", 2000, 2100)
        # :02d schreibt Tag und Monat immer mit 2 Stellen, z. B. 05
        datum = f"{tag:02d}.{monat:02d}.{jahr}"
        if not ist_gueltiges_datum(datum):
            # z. B. 31.02.: den Tag gibt es in diesem Monat nicht
            print("Dieses Datum gibt es nicht.")
        elif hat_eintrag_fuer_datum(eintraege, datum):
            # pro Datum ist nur ein Eintrag erlaubt
            print("Für dieses Datum gibt es schon einen Eintrag.")
        else:
            return datum


def frage_uhrzeit(frage):
    """US-04: fragt eine Uhrzeit, bis sie gültig ist."""
    while True:
        uhrzeit = lies_eingabe(frage)
        if ist_gueltige_uhrzeit(uhrzeit):
            return uhrzeit
        print("Ungültige Uhrzeit (HH:MM).")


def frage_pause(dauer_min):
    """US-05: fragt die Pause in Minuten. Sie muss kürzer sein als
    dauer_min (Zeit von Start bis Ende).
    """
    while True:
        eingabe = lies_eingabe("Pause in Minuten")
        # leer, -5, 4.5 und abc sind keine reinen Ziffern
        if not ist_nur_ziffern(eingabe):
            print("Ungültige Pause.")
        elif int(eingabe) >= dauer_min:
            print("Die Pause muss kürzer sein als die Zeit zwischen "
                  "Start und Ende.")
        else:
            return int(eingabe)


def frage_eintrag(eintraege):
    """US-04 und US-05: fragt Datum, Start, Ende und Pause und gibt den
    neuen Eintrag zurück. Wird auch beim Ändern (US-08) gebraucht.
    """
    datum = frage_datum(eintraege)
    start = frage_uhrzeit("Start (HH:MM)")
    ende = frage_uhrzeit("Ende (HH:MM)")

    # Liegt das Ende nicht nach dem Start, nur das Ende neu fragen
    start_min = wandle_zeit_in_minuten_um(start)
    while wandle_zeit_in_minuten_um(ende) <= start_min:
        print("Das Ende muss nach dem Start liegen.")
        ende = frage_uhrzeit("Ende (HH:MM)")

    dauer_min = wandle_zeit_in_minuten_um(ende) - start_min
    pause = frage_pause(dauer_min)

    # pause_min ist eine Zahl, die anderen Werte sind Text
    return {"datum": datum, "start": start, "ende": ende,
            "pause_min": pause}


def trage_arbeitstag_ein(eintraege):
    """US-04 und US-05: fragt einen Eintrag, speichert ihn."""
    eintrag = frage_eintrag(eintraege)
    arbeits_min = berechne_arbeitszeit_min(eintrag)
    print(f"Arbeitszeit: {wandle_minuten_in_text_um(arbeits_min)}")

    # an die Liste anhängen und sofort speichern (US-06)
    eintraege.append(eintrag)
    if speichere_eintraege(eintraege):
        print("Eintrag gespeichert")
