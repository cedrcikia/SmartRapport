# hilfen.py - Person A - Funktionen, die mehrere Dateien brauchen

from src.pfade import DATEN_ORDNER, lege_daten_ordner_an


# ---------- Eingaben prüfen ----------

def ist_nur_ziffern(text):
    """True, wenn der Text nur aus Ziffern besteht (nicht leer)."""
    # isdecimal() ist bei leerem Text, "-5" und "4.5" False
    return text.isdecimal()


def ist_dezimalzahl(text):
    """True bei Zahlen wie "32.50" oder "5". Ein Komma ist ungültig."""
    # Höchstens EINEN Punkt entfernen, danach dürfen nur Ziffern
    # übrig sein: "32.50" wird "3250", "1.2.3" wird "12.3" (ungültig)
    ohne_punkt = text.replace(".", "", 1)
    return ist_nur_ziffern(ohne_punkt)


def ist_gueltiges_datum(datum_text):
    """True bei einem Datum TT.MM.JJJJ, das es wirklich gibt."""
    # Zuerst die Form: 10 Zeichen mit Punkten an Stelle 2 und 5
    if len(datum_text) != 10:
        return False
    if datum_text[2] != "." or datum_text[5] != ".":
        return False
    # Alle anderen Zeichen müssen Ziffern sein
    if not ist_nur_ziffern(datum_text[0:2] + datum_text[3:5]
                           + datum_text[6:10]):
        return False
    # Erst jetzt ist int() sicher
    tag = int(datum_text[0:2])
    monat_nummer = int(datum_text[3:5])
    jahr = int(datum_text[6:10])
    if monat_nummer < 1 or monat_nummer > 12:
        return False
    return 1 <= tag <= zaehle_tage_im_monat(monat_nummer, jahr)


def ist_gueltige_uhrzeit(uhrzeit_text):
    """True bei einer Uhrzeit HH:MM von 00:00 bis 23:59."""
    if len(uhrzeit_text) != 5 or uhrzeit_text[2] != ":":
        return False
    if not ist_nur_ziffern(uhrzeit_text[0:2] + uhrzeit_text[3:5]):
        return False
    stunden = int(uhrzeit_text[0:2])
    minuten = int(uhrzeit_text[3:5])
    return stunden <= 23 and minuten <= 59


def ist_gueltiger_monat(monat_text):
    """True bei einem Monat MM.JJJJ mit MM von 01 bis 12."""
    if len(monat_text) != 7 or monat_text[2] != ".":
        return False
    if not ist_nur_ziffern(monat_text[0:2] + monat_text[3:7]):
        return False
    monat_nummer = int(monat_text[0:2])
    return 1 <= monat_nummer <= 12


# ---------- Rechnen und umwandeln ----------

def zaehle_tage_im_monat(monat_nummer, jahr):
    """Anzahl Tage eines Monats (Februar im Schaltjahr: 29)."""
    if monat_nummer == 2:
        # Schaltjahr: durch 4 teilbar, aber nicht durch 100,
        # ausser es ist auch durch 400 teilbar
        if jahr % 4 == 0 and (jahr % 100 != 0 or jahr % 400 == 0):
            return 29
        return 28
    if monat_nummer in (4, 6, 9, 11):
        return 30
    return 31


def wandle_zeit_in_minuten_um(uhrzeit):
    """Minuten seit Mitternacht: "07:30" wird 7 * 60 + 30 = 450."""
    stunden = int(uhrzeit[0:2])
    minuten = int(uhrzeit[3:5])
    return stunden * 60 + minuten


def wandle_minuten_in_text_um(gesamt_min):
    """Aus 525 Minuten wird der Text "8 Std 45 Min"."""
    stunden = gesamt_min // 60
    rest_minuten = gesamt_min % 60
    # :02d schreibt die Zahl immer mit 2 Stellen, z. B. 05
    return f"{stunden} Std {rest_minuten:02d} Min"


def berechne_arbeitszeit_min(eintrag):
    """Arbeitszeit in Minuten: Ende minus Start minus Pause."""
    start_min = wandle_zeit_in_minuten_um(eintrag["start"])
    ende_min = wandle_zeit_in_minuten_um(eintrag["ende"])
    return ende_min - start_min - eintrag["pause_min"]


# ---------- Einträge ----------

def filtere_eintraege_nach_monat(eintraege, monat):
    """Alle Einträge eines Monats, nach Datum sortiert."""
    # Schritt 1: Daten des Monats sammeln. datum[3:] schneidet den
    # Tag weg: aus "05.10.2026" wird "10.2026"
    datumsliste = []
    for eintrag in eintraege:
        if eintrag["datum"][3:] == monat:
            datumsliste.append(eintrag["datum"])

    # Schritt 2: sortieren. Als Text klappt das, weil Monat und Jahr
    # gleich sind und der Tag immer 2 Stellen hat
    datumsliste.sort()

    # Schritt 3: zu jedem Datum den Eintrag holen (pro Datum nur einer)
    monats_eintraege = []
    for datum in datumsliste:
        for eintrag in eintraege:
            if eintrag["datum"] == datum:
                monats_eintraege.append(eintrag)
    return monats_eintraege


def hat_eintrag_fuer_datum(eintraege, datum):
    """True, wenn es für dieses Datum schon einen Eintrag gibt."""
    for eintrag in eintraege:
        if eintrag["datum"] == datum:
            return True
    return False


# ---------- Rapport: Termin und Dateiname ----------

def berechne_abgabetermin(monat):
    """Letzter Tag des Monats: aus "10.2026" wird "31.10.2026"."""
    monat_nummer = int(monat[0:2])
    jahr = int(monat[3:7])
    letzter_tag = zaehle_tage_im_monat(monat_nummer, jahr)
    return f"{letzter_tag:02d}.{monat}"


def baue_rapport_dateiname(monat):
    """Aus "10.2026" wird "rapport_10_2026.txt"."""
    return "rapport_" + monat[0:2] + "_" + monat[3:7] + ".txt"


def baue_rapport_pfad(monat, ordner=DATEN_ORDNER):
    """Ordner und Dateiname, z. B. "daten/rapport_10_2026.txt"."""
    return ordner + "/" + baue_rapport_dateiname(monat)


# ---------- Dateien lesen und schreiben ----------

def lese_zeilen_aus_datei(pfad):
    """Gibt die Zeilen einer Textdatei als Liste zurück. Gibt None
    zurück, wenn die Datei fehlt oder nicht gelesen werden darf.
    """
    try:
        # utf-8-sig: auch Dateien aus dem Windows-Editor funktionieren
        # errors="ignore": unlesbare Zeichen werden weggelassen
        with open(pfad, "r", encoding="utf-8-sig",
                  errors="ignore") as datei:
            return datei.readlines()
    except FileNotFoundError:
        return None
    except PermissionError:
        print(f"Datei kann nicht gelesen werden: {pfad}")
        return None


def schreibe_zeilen_in_datei(pfad, zeilen):
    """Schreibt die Zeilen in die Datei. Gibt True zurück, wenn es
    geklappt hat, sonst False.
    """
    # Falls jemand den Ordner daten/ gelöscht hat: neu anlegen
    lege_daten_ordner_an()
    try:
        # "w" überschreibt den alten Inhalt der Datei
        with open(pfad, "w", encoding="utf-8") as datei:
            for zeile in zeilen:
                datei.write(zeile + "\n")
    except OSError:
        # OSError ist der Oberbegriff für Datei-Fehler,
        # z. B. wenn die Datei schreibgeschützt ist
        print(f"Speichern nicht möglich: {pfad}")
        return False
    return True


# ---------- Fragen ----------

def lies_eingabe(frage):
    """Fragt mit input() und entfernt Leerzeichen am Anfang und Ende."""
    return input(frage).strip()


def frage_ja_nein(frage):
    """Fragt, bis j oder n kommt (J und N gelten auch).
    Gibt True bei j zurück.
    """
    while True:
        antwort = lies_eingabe(frage + " ").lower()
        if antwort == "j" or antwort == "n":
            return antwort == "j"
        print("Bitte j oder n eingeben.")


def frage_monat():
    """Fragt den Monat, bis er gültig ist, und gibt ihn zurück."""
    while True:
        monat = lies_eingabe("Monat (MM.JJJJ): ")
        if ist_gueltiger_monat(monat):
            return monat
        print("Ungültiger Monat (MM.JJJJ).")
