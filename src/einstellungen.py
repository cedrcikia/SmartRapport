# einstellungen.py - Person A - US-01 bis US-03
# Stundenlohn, Sollzeit, Zuschlag und Abzüge laden, speichern, ändern

from src.hilfen import (ist_dezimalzahl, ist_nur_ziffern, lies_eingabe,
                        lese_zeilen_aus_datei, schreibe_zeilen_in_datei)
from src.pfade import EINSTELLUNGEN_DATEI

# Diese Werte gelten, solange nichts anderes gespeichert ist
STANDARD_EINSTELLUNGEN = {
    "stundenlohn": 30.0,
    "soll_min": 480,
    "zuschlag": 25.0,
    "ahv": 5.3,
    "alv": 1.1,
    "nbu": 3.74,
}


def uebernimm_einstellung_aus_zeile(einstellungen, zeile):
    """Liest eine Zeile wie "stundenlohn=32.50" und trägt den Wert in
    das Dictionary ein. Kaputte Zeilen werden übersprungen.
    """
    # split("=") teilt in Name und Wert
    teile = zeile.strip().split("=")
    if len(teile) != 2 or not ist_dezimalzahl(teile[1]):
        return
    schluessel = teile[0]
    wert = float(teile[1])
    # Die Sollzeit ist eine ganze Zahl (Minuten)
    if schluessel == "soll_min":
        einstellungen[schluessel] = int(wert)
    else:
        einstellungen[schluessel] = wert


def lade_einstellungen(dateiname=EINSTELLUNGEN_DATEI):
    """US-01: Liest die Einstellungen. Fehlt die Datei, wird sie mit
    den Standardwerten angelegt.
    """
    # copy(): so werden die Standardwerte selbst nie verändert
    einstellungen = STANDARD_EINSTELLUNGEN.copy()
    zeilen = lese_zeilen_aus_datei(dateiname)
    if zeilen is None:
        speichere_einstellungen(einstellungen, dateiname)
        return einstellungen
    for zeile in zeilen:
        uebernimm_einstellung_aus_zeile(einstellungen, zeile)
    return einstellungen


def wandle_prozent_in_text_um(wert):
    """Aus 25.0 wird "25", aus 5.3 wird "5.3"."""
    # Ganze Zahlen ohne ".0" schreiben, wie im README
    if wert == int(wert):
        return str(int(wert))
    return str(wert)


def speichere_einstellungen(einstellungen, dateiname=EINSTELLUNGEN_DATEI):
    """Schreibt jede Einstellung als Zeile name=wert in die Datei.
    Gibt True zurück, wenn es geklappt hat.
    """
    zeilen = []
    for schluessel, wert in einstellungen.items():
        if schluessel == "stundenlohn":
            zeilen.append(f"{schluessel}={wert:.2f}")
        elif schluessel == "soll_min":
            zeilen.append(f"{schluessel}={wert}")
        else:
            # alle anderen Werte sind Prozente
            prozent_text = wandle_prozent_in_text_um(wert)
            zeilen.append(f"{schluessel}={prozent_text}")
    return schreibe_zeilen_in_datei(dateiname, zeilen)


def aendere_stundenlohn(einstellungen):
    """US-01: fragt den Stundenlohn, bis er passt, und speichert."""
    eingabe = lies_eingabe("Stundenlohn: ")
    while not ist_dezimalzahl(eingabe) or float(eingabe) <= 0:
        print("Ungültiger Stundenlohn.")
        eingabe = lies_eingabe("Stundenlohn: ")
    stundenlohn = float(eingabe)
    einstellungen["stundenlohn"] = stundenlohn
    if speichere_einstellungen(einstellungen):
        print(f"Stundenlohn gespeichert: CHF {stundenlohn:.2f}")


def frage_sollzeit_stunden():
    """US-02: fragt die Stunden pro Tag (1 bis 24)."""
    eingabe = lies_eingabe("Stunden: ")
    # Reihenfolge wichtig: int() erst, wenn es sicher Ziffern sind
    while (not ist_nur_ziffern(eingabe)
           or int(eingabe) < 1 or int(eingabe) > 24):
        print("Ungültige Eingabe.")
        eingabe = lies_eingabe("Stunden: ")
    return int(eingabe)


def frage_sollzeit_minuten(stunden):
    """US-02: fragt die Minuten (0 bis 59). Bei 24 Stunden nur 0."""
    eingabe = lies_eingabe("Minuten: ")
    while (not ist_nur_ziffern(eingabe) or int(eingabe) > 59
           or (stunden == 24 and int(eingabe) > 0)):
        print("Ungültige Eingabe.")
        eingabe = lies_eingabe("Minuten: ")
    return int(eingabe)


def aendere_sollzeit(einstellungen):
    """US-02: fragt die Sollzeit pro Tag, speichert Minuten."""
    stunden = frage_sollzeit_stunden()
    minuten = frage_sollzeit_minuten(stunden)
    einstellungen["soll_min"] = stunden * 60 + minuten
    if speichere_einstellungen(einstellungen):
        print(f"Sollzeit gespeichert: {stunden} Std "
              f"{minuten:02d} Min pro Tag")


def frage_prozent(frage):
    """Fragt einen Prozentwert von 0 bis 100, bis er gültig ist."""
    eingabe = lies_eingabe(frage)
    # Minuszahlen sind keine Dezimalzahl, darum reicht die Grenze 100
    while not ist_dezimalzahl(eingabe) or float(eingabe) > 100:
        print("Ungültiger Prozentwert (0 bis 100).")
        eingabe = lies_eingabe(frage)
    return float(eingabe)


def aendere_zuschlag_und_abzuege(einstellungen):
    """US-03: fragt Zuschlag, AHV, ALV und NBU und speichert sie."""
    print("[EINSTELLUNGEN - ZUSCHLAG UND ABZÜGE]")
    einstellungen["zuschlag"] = frage_prozent("Überstunden-Zuschlag in %: ")
    einstellungen["ahv"] = frage_prozent("AHV-Abzug in %: ")
    einstellungen["alv"] = frage_prozent("ALV-Abzug in %: ")
    einstellungen["nbu"] = frage_prozent("NBU-Abzug in %: ")
    if speichere_einstellungen(einstellungen):
        print("Sätze gespeichert")
