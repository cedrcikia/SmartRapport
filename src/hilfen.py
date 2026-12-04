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
    # Für jeden Tag 1 bis 31 schauen, ob es einen Eintrag gibt.
    # So sind die Einträge automatisch nach Tag sortiert.
    monats_eintraege = []
    for tag in range(1, 32):
        datum = f"{tag:02d}.{monat}"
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

def lies_eingabe(frage, mit_zurueck=True):
    """Fragt mit input() und entfernt Leerzeichen am Rand. Bei jeder
    Frage steht "[z = zurück]": Mit z bricht die Person ab und kommt
    zurück ins Hauptmenü. Nur das Hauptmenü selbst hat kein z.
    """
    if not mit_zurueck:
        return input(frage + ": ").strip()
    eingabe = input(frage + " [z = zurück]: ").strip()
    if eingabe.lower() == "z":
        # raise bricht die laufende Funktion ab. main.py fängt den
        # Fehler auf und zeigt wieder das Menü
        raise ValueError("zurück ins Menü")
    return eingabe


def frage_ja_nein(frage):
    """Fragt, bis j oder n kommt (J und N gelten auch).
    Gibt True bei j zurück.
    """
    while True:
        antwort = lies_eingabe(frage).lower()
        if antwort == "j" or antwort == "n":
            return antwort == "j"
        print("Bitte j oder n eingeben.")


def frage_menue(optionen, mit_zurueck=True):
    """Zeigt die Optionen mit den Nummern 1, 2, 3 ... und fragt, bis
    eine gültige Nummer kommt. Gibt die Nummer als Zahl zurück.
    Mit mit_zurueck=False (Hauptmenü) gilt z nicht.
    """
    nummer = 0
    for text in optionen:
        nummer += 1
        print(f"{nummer}. {text}")
    while True:
        eingabe = lies_eingabe("Deine Wahl", mit_zurueck)
        # Erst auf Ziffern prüfen, dann int(): "abc" stürzt so nicht ab
        if ist_nur_ziffern(eingabe) and 1 <= int(eingabe) <= len(optionen):
            return int(eingabe)
        print("Ungültige Wahl.")


def frage_zahl(frage, minimum, maximum):
    """Fragt eine ganze Zahl von minimum bis maximum, bis sie gültig
    ist. "6" und "06" gelten beide.
    """
    while True:
        eingabe = lies_eingabe(frage)
        # Erst auf Ziffern prüfen, dann int(): "abc" stürzt so nicht ab
        if ist_nur_ziffern(eingabe) and minimum <= int(eingabe) <= maximum:
            return int(eingabe)
        print(f"Bitte eine ganze Zahl von {minimum} bis {maximum} "
              "eingeben.")


def frage_monat():
    """Fragt Monat und Jahr einzeln und gibt sie als "MM.JJJJ"
    zurück, z. B. "10.2026".
    """
    monat = frage_zahl("Monat (1-12)", 1, 12)
    jahr = frage_zahl("Jahr (z.B. 2026)", 2000, 2100)
    # :02d schreibt den Monat immer mit 2 Stellen, z. B. 06
    return f"{monat:02d}.{jahr}"


def frage_monats_eintraege(eintraege):
    """Fragt den Monat und gibt ihn zusammen mit den Einträgen dieses
    Monats zurück. Gibt es keine, erscheint eine Meldung.
    """
    monat = frage_monat()
    monats_eintraege = filtere_eintraege_nach_monat(eintraege, monat)
    if len(monats_eintraege) == 0:
        print(f"Keine Einträge für {monat}.")
    return monat, monats_eintraege
