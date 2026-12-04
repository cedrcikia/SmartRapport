# einstellungen.py - Person A - US-01 bis US-03
# Stundenlohn, Sollzeit, Zuschlag und Abzüge laden, speichern, ändern

from src.hilfen import (frage_menue, frage_zahl, ist_dezimalzahl,
                        lese_zeilen_aus_datei, lies_eingabe,
                        schreibe_zeilen_in_datei,
                        wandle_minuten_in_text_um)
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


# ---------- Laden und speichern ----------

def uebernimm_einstellung_aus_zeile(einstellungen, zeile):
    """Liest eine Zeile wie "stundenlohn=32.50" ins Dictionary.
    Kaputte Zeilen werden übersprungen.
    """
    # "stundenlohn=32.50" wird zu ["stundenlohn", "32.50"]
    teile = zeile.strip().split("=")
    if len(teile) != 2 or not ist_dezimalzahl(teile[1]):
        return
    name = teile[0]
    wert = float(teile[1])
    # Die Sollzeit sind ganze Minuten
    if name == "soll_min":
        wert = int(wert)
    einstellungen[name] = wert


def lade_einstellungen(dateiname=EINSTELLUNGEN_DATEI):
    """US-01: Liest die Einstellungen aus der Datei. Fehlt die Datei,
    wird sie mit den Standardwerten angelegt.
    """
    # copy(): die Standardwerte selbst bleiben so immer gleich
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
    if wert == int(wert):
        return str(int(wert))
    return str(wert)


def speichere_einstellungen(einstellungen, dateiname=EINSTELLUNGEN_DATEI):
    """Schreibt jede Einstellung als Zeile name=wert in die Datei.
    Gibt True zurück, wenn es geklappt hat.
    """
    zeilen = [f"stundenlohn={einstellungen['stundenlohn']:.2f}",
              f"soll_min={einstellungen['soll_min']}"]
    # Die vier Prozentwerte werden alle gleich geschrieben
    for name in ["zuschlag", "ahv", "alv", "nbu"]:
        prozent_text = wandle_prozent_in_text_um(einstellungen[name])
        zeilen.append(f"{name}={prozent_text}")
    return schreibe_zeilen_in_datei(dateiname, zeilen)


# ---------- US-01 Stundenlohn ----------

def aendere_stundenlohn(einstellungen):
    """US-01: fragt den Stundenlohn, bis er gültig ist, und speichert."""
    while True:
        eingabe = lies_eingabe("Stundenlohn")
        if ist_dezimalzahl(eingabe) and float(eingabe) > 0:
            break
        print("Ungültiger Stundenlohn.")
    einstellungen["stundenlohn"] = float(eingabe)
    if speichere_einstellungen(einstellungen):
        print(f"Stundenlohn gespeichert: CHF {float(eingabe):.2f}")


# ---------- US-02 Sollzeit ----------

def aendere_sollzeit(einstellungen):
    """US-02: fragt Stunden und Minuten pro Tag, speichert Minuten."""
    stunden = frage_zahl("Stunden (1-24)", 1, 24)
    if stunden == 24:
        # mehr als 24 Stunden hat ein Tag nicht
        minuten = 0
    else:
        minuten = frage_zahl("Minuten (0-59)", 0, 59)
    einstellungen["soll_min"] = stunden * 60 + minuten
    if speichere_einstellungen(einstellungen):
        print(f"Sollzeit gespeichert: {stunden} Std "
              f"{minuten:02d} Min pro Tag")


# ---------- US-03 Zuschlag und Abzüge ----------

def aendere_prozentsatz(einstellungen, schluessel, name):
    """US-03: fragt einen Prozentwert von 0 bis 100 (Zuschlag, AHV,
    ALV oder NBU) und speichert ihn.
    """
    while True:
        eingabe = lies_eingabe(f"{name} in %")
        # Minuszahlen sind keine Dezimalzahl, nur 100 prüfen
        if ist_dezimalzahl(eingabe) and float(eingabe) <= 100:
            break
        print("Ungültiger Prozentwert (0 bis 100).")
    einstellungen[schluessel] = float(eingabe)
    if speichere_einstellungen(einstellungen):
        prozent_text = wandle_prozent_in_text_um(float(eingabe))
        print(f"{name} gespeichert: {prozent_text} %")


# ---------- Menü ----------

def aendere_einstellungen(einstellungen):
    """US-01 bis US-03: zeigt die Einstellungen als Menü. Man wählt,
    was man ändern will. Mit z geht es zurück ins Hauptmenü.
    """
    while True:
        soll_text = wandle_minuten_in_text_um(einstellungen["soll_min"])
        print()
        print("[EINSTELLUNGEN]")
        wahl = frage_menue([
            f"Stundenlohn (CHF {einstellungen['stundenlohn']:.2f})",
            f"Sollzeit pro Tag ({soll_text})",
            f"Überstunden-Zuschlag ({einstellungen['zuschlag']:.2f} %)",
            f"AHV-Abzug ({einstellungen['ahv']:.2f} %)",
            f"ALV-Abzug ({einstellungen['alv']:.2f} %)",
            f"NBU-Abzug ({einstellungen['nbu']:.2f} %)"])
        if wahl == 1:
            aendere_stundenlohn(einstellungen)
        elif wahl == 2:
            aendere_sollzeit(einstellungen)
        elif wahl == 3:
            aendere_prozentsatz(einstellungen, "zuschlag",
                                "Überstunden-Zuschlag")
        elif wahl == 4:
            aendere_prozentsatz(einstellungen, "ahv", "AHV-Abzug")
        elif wahl == 5:
            aendere_prozentsatz(einstellungen, "alv", "ALV-Abzug")
        else:
            aendere_prozentsatz(einstellungen, "nbu", "NBU-Abzug")


def frage_erste_einstellungen(einstellungen):
    """Beim ersten Start: fragt Stundenlohn und Sollzeit, weil jede
    Berechnung sie braucht. Mit z bleiben die Standardwerte.
    """
    print("Willkommen bei SmartRapport! Zuerst brauche ich zwei Angaben.")
    try:
        aendere_stundenlohn(einstellungen)
        aendere_sollzeit(einstellungen)
    except ValueError:
        # kommt von lies_eingabe, wenn jemand z eingibt
        print("Die Standardwerte bleiben.")
    print("Alle Werte ändern kannst du unter \"Einstellungen ändern\".")
