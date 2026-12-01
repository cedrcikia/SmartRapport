# berechnung.py - Person D - US-10 und US-11
# Überstunden und Lohn eines Monats

from src.hilfen import (berechne_arbeitszeit_min,
                        filtere_eintraege_nach_monat, frage_monat,
                        wandle_minuten_in_text_um)

# So breit sind die Spalten in der Übersicht
BEZEICHNUNG_BREITE = 19
STUNDEN_BREITE = 13


def berechne_ueberstunden(monats_eintraege, soll_min):
    """US-10: Summiert Normalstunden und Überstunden (in Minuten) über
    alle Tage. Gibt beide Werte zurück.
    """
    normal_min = 0
    ueber_min = 0
    for eintrag in monats_eintraege:
        arbeits_min = berechne_arbeitszeit_min(eintrag)
        if arbeits_min > soll_min:
            # Bis zur Sollzeit normal, der Rest sind Überstunden
            normal_min += soll_min
            ueber_min += arbeits_min - soll_min
        else:
            normal_min += arbeits_min
    return normal_min, ueber_min


def berechne_monat(monats_eintraege, einstellungen):
    """Berechnet Stunden, Brutto, Abzüge und Netto eines Monats."""
    normal_min, ueber_min = berechne_ueberstunden(
        monats_eintraege, einstellungen["soll_min"])
    # Minuten durch 60 ergibt Stunden
    normal_lohn = normal_min / 60 * einstellungen["stundenlohn"]
    ueber_lohn = (ueber_min / 60 * einstellungen["stundenlohn"]
                  * (1 + einstellungen["zuschlag"] / 100))
    # Zuerst das Brutto runden, die Abzüge rechnen mit diesem Wert
    brutto = round(normal_lohn + ueber_lohn, 2)

    abzuege = {}
    netto = brutto
    for name in ("ahv", "alv", "nbu"):
        abzuege[name] = round(brutto * einstellungen[name] / 100, 2)
        netto -= abzuege[name]
    netto = round(netto, 2)

    return {"normal_min": normal_min, "ueber_min": ueber_min,
            "brutto": brutto, "abzuege": abzuege, "netto": netto}


def richte_rechts_aus(text, breite):
    """Setzt Leerzeichen vor den Text, bis er so breit ist."""
    while len(text) < breite:
        text = " " + text
    return text


def baue_zeile(bezeichnung, wert):
    """Eine Zeile der Übersicht: Bezeichnung, Leerzeichen, Wert."""
    while len(bezeichnung) < BEZEICHNUNG_BREITE:
        bezeichnung = bezeichnung + " "
    return bezeichnung + wert


def baue_uebersicht_zeilen(ergebnis, einstellungen):
    """Baut die Zeilen der Lohnübersicht für US-11 und US-12."""
    normal_text = wandle_minuten_in_text_um(ergebnis["normal_min"])
    ueber_text = wandle_minuten_in_text_um(ergebnis["ueber_min"])
    normal_text = richte_rechts_aus(normal_text, STUNDEN_BREITE)
    ueber_text = richte_rechts_aus(ueber_text, STUNDEN_BREITE)

    zeilen = []
    zeilen.append(baue_zeile("Normalstunden:", normal_text))
    zeilen.append(baue_zeile("Überstunden:", ueber_text))
    zeilen.append(baue_zeile("Brutto:", f"CHF {ergebnis['brutto']:.2f}"))
    for name in ("ahv", "alv", "nbu"):
        # z. B. "AHV (5.30 %):" mit dem Satz aus den Einstellungen
        bezeichnung = f"{name.upper()} ({einstellungen[name]:.2f} %):"
        betrag = ergebnis["abzuege"][name]
        zeilen.append(baue_zeile(bezeichnung, f"-CHF {betrag:.2f}"))
    zeilen.append(baue_zeile("Netto:", f"CHF {ergebnis['netto']:.2f}"))
    return zeilen


def zeige_uebersicht(eintraege, einstellungen):
    """US-11: Fragt den Monat und zeigt Stunden und Lohn."""
    monat = frage_monat()
    monats_eintraege = filtere_eintraege_nach_monat(eintraege, monat)
    # Ohne Einträge gibt es nichts zu rechnen
    if len(monats_eintraege) == 0:
        print(f"Keine Einträge für {monat}.")
        return
    ergebnis = berechne_monat(monats_eintraege, einstellungen)
    for zeile in baue_uebersicht_zeilen(ergebnis, einstellungen):
        print(zeile)
