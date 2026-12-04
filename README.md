# SmartRapport - Arbeitszeit-App für Temporäre (Konsole)

Gruppenprojekt im Modul **Grundlagen Programmieren**, FHNW, Herbstsemester 2026.

Mit unserer App können Temporärmitarbeitende ihre Arbeitsstunden erfassen, ihren Lohn ausrechnen lassen und am Ende einen Rapport als Textdatei erstellen. Alles läuft in der Konsole, ohne Website und ohne Zusatzprogramme.

---
## Motivation

Wer temporär arbeitet, hat oft wechselnde Arbeitszeiten und muss seine Stunden selbst festhalten und abgeben. Von Hand ist das mühsam: Pausen abziehen, Überstunden zählen, Abzüge rechnen und den Abgabetermin nicht vergessen. Ein Fehler kostet direkt Lohn.

Wir haben dieses Projekt gewählt, weil das Problem aus dem Alltag kommt, für alle verständlich ist und gut zu den Kursinhalten passt: Eingaben prüfen, rechnen und Dateien lesen und schreiben. Ausserdem lässt es sich klar auf vier Personen mit je drei User Stories aufteilen.

---
## Analyse

### Problem

Viele Temporärmitarbeitende schreiben ihre Arbeitsstunden von Hand auf, auf einem Zettel oder im Handy. Am Ende des Monats ist dann oft unklar, wie viele Stunden wirklich gearbeitet wurden, ob es Überstunden gibt und wie hoch der Lohn brutto und netto ungefähr ist. Wer sich verrechnet oder den Rapport zu spät abgibt, verursacht Fehler in der Lohnabrechnung, und der Lohn kommt später.

### Szenario

Ein Temporärer arbeitet in einem Betrieb. Nach jedem Arbeitstag öffnet er SmartRapport in der Konsole und trägt Datum, Start, Ende und Pause ein. Stundenlohn, tägliche Sollzeit, Zuschlag und Abzüge gibt er einmal ein und kann sie später ändern. Am Ende des Monats lässt er sich Stunden und Lohn ausrechnen und speichert den Rapport als Textdatei. Die App erinnert ihn rechtzeitig an den Abgabetermin. Gibt er den Rapport bis Ende Monat ab, wird der Lohn am 5. des Folgemonats ausbezahlt.

### User Roles

| Rolle | Beschreibung |
|---|---|
| **Temporärer** | Arbeitet über die Temporärfirma in einem Einsatzbetrieb. Trägt seine Stunden ein, prüft sie und will wissen, wie viel Lohn er bekommt. Bedient die App. |
| **Lohnbuchhaltung** | Zahlt den Lohn aus. Braucht einen vollständigen und nachvollziehbaren Rapport pro Monat. |

Die Konsole bedient immer der Temporäre. Die Lohnbuchhaltung hat Anforderungen an die App (nachvollziehbarer Rapport), bedient sie aber nicht selbst.

### Festlegungen für alle Stories

1. **Rapport:** Ein Rapport ist ein Kalendermonat. Ein Eintrag gehört zum Monat, der in seinem Datum steht (`05.10.2026` gehört zu `10.2026`).
2. **Arbeitszeit:** Arbeitszeit = Endzeit minus Startzeit minus Pause. Das Ende muss am selben Tag nach dem Start liegen. Nachtschichten über Mitternacht gibt es in dieser Version nicht. Pro Datum gibt es höchstens einen Eintrag.
3. **Überstunden:** Überstunden werden pro Tag gerechnet (ein Tag = ein Eintrag, siehe Festlegung 2). Ist die Arbeitszeit eines Tages länger als die tägliche Sollzeit, ist der Rest Überstunden. Alle anderen Stunden sind Normalstunden. Auf Überstunden gibt es einen Zuschlag.
4. **Lohn:** Bruttolohn = Normalstunden × Stundenlohn + Überstunden × Stundenlohn × (1 + Zuschlag in % / 100). Jeder Abzug ist ein Prozentsatz vom Bruttolohn. Nettolohn = Bruttolohn minus alle Abzüge. Der Nettolohn ist nur ein ungefährer Wert, weil weitere Abzüge wie BVG oder Quellensteuer nicht berücksichtigt werden.
5. **Geld:** Alle Beträge sind in CHF mit zwei Nachkommastellen. Zuerst wird der Bruttolohn auf zwei Stellen gerundet, dann wird jeder Abzug einzeln von diesem Betrag berechnet und gerundet. Als Dezimaltrennzeichen gilt nur der Punkt (`32.50`), ein Komma (`32,50`) ist ungültig.
6. **Abgabetermin:** Der Rapport eines Monats muss bis zum letzten Tag dieses Monats abgegeben werden (z.B. Rapport Oktober 2026 bis 31.10.2026, Rapport Februar 2026 bis 28.02.2026).
7. **Dateien:** Alle Dateien der App liegen im Ordner `daten/`, den die App beim Start selbst anlegt.
   * `stunden.txt`: eine Zeile pro Eintrag, `05.10.2026;07:30;17:00;45` (Datum, Start, Ende, Pause in Minuten).
   * `einstellungen.txt`: eine Zeile pro Wert als `schluessel=wert`: `stundenlohn`, `soll_min` (tägliche Sollzeit in Minuten), `zuschlag`, `ahv`, `alv`, `nbu`. Gibt es die Datei nicht (erster Start), fragt die App zuerst nach Stundenlohn und Sollzeit und legt die Datei an. Zuschlag und Abzüge starten mit Standardwerten (Zuschlag 25, AHV 5.3, ALV 1.1, NBU 3.74).
8. **Hauptmenü:** Nach dem Start zeigt die App dieses Menü:

   ```
   [SMARTRAPPORT - HAUPTMENÜ]
   1. Arbeitstag eintragen
   2. Einträge anzeigen
   3. Eintrag ändern oder löschen
   4. Übersicht anzeigen
   5. Rapport speichern
   6. Einstellungen ändern
   7. Beenden
   ```

   * Nach jeder Funktion wird das Hauptmenü wieder angezeigt.
   * Die Reihenfolge folgt der Benutzung: zuerst der Arbeitsalltag (1 bis 3), dann der Monatsabschluss (4 und 5), dann die Einstellungen (6) und zuletzt Beenden (7).
   * Wo es mehrere Möglichkeiten gibt (Einstellungen, Ändern oder Löschen, welcher Wert geändert wird), zeigt die App wieder ein Menü, statt alles abzufragen.
   * **`z` gilt überall:** Bei jeder Frage ausser im Hauptmenü steht `[z = zurück]`, z.B. `Tag (1-31) [z = zurück]: `. Gegeben `z` oder `Z` (auch mit Leerzeichen) wird eingegeben, dann erscheint `Zurück zum Hauptmenü.`, die laufende Eingabe wird verworfen, nichts wird geändert oder gespeichert und das Hauptmenü wird angezeigt. Es ist ein Buchstabe und keine Zahl, weil `0` zu einer gültigen Eingabe gehören kann (z.B. `06`).
   * Gegeben eine Eingabe ausser `1` bis `7` (z.B. `0`, `8`, `abc`, `z` oder leer), dann erscheint `Ungültige Wahl.` und die App fragt erneut nach der Nummer.
   * Gegeben die Eingabe `7`, dann erscheint `Auf Wiedersehen!` und das Programm endet. Alle Einträge und Einstellungen bleiben gespeichert.
   * In keinem Fall bricht das Programm mit einer Python-Fehlermeldung (Traceback) ab.

---

## User Stories

Jede Person im Team ist für 3 User Stories zuständig (siehe Aufgabenverteilung).

Beispielwerte: Stundenlohn CHF 32.50, Sollzeit 8 Std 00 Min pro Tag, Zuschlag 25 %, AHV 5.30 %, ALV 1.10 %, NBU 3.74 %.

### Einstellungen (Person A)

#### US-01: Stundenlohn eingeben
Als **Temporärer** möchte ich meinen Stundenlohn eingeben und ändern können, damit mein Lohn immer richtig berechnet wird.

**Akzeptanzkriterien**
* Der Stundenlohn wird in `einstellungen.txt` gespeichert und beim Start der App geladen.
* Beim ersten Start (es gibt noch keine `einstellungen.txt`) fragt die App noch vor dem Hauptmenü zuerst nach Stundenlohn und Sollzeit. Gegeben `z` wird eingegeben, dann erscheint `Die Standardwerte bleiben.` (Stundenlohn 30.00, Sollzeit 8 Std 00 Min) und das Hauptmenü folgt. Später ändert man ihn im Hauptmenü unter `Einstellungen ändern` (Punkt 6, dann `Stundenlohn`).
* Gegeben der Temporäre gibt `32.50` ein, wenn er bestätigt, dann erscheint `Stundenlohn gespeichert: CHF 32.50` und `einstellungen.txt` enthält `stundenlohn=32.50`.
* Gegeben `einstellungen.txt` enthält `stundenlohn=32.50`, wenn die App neu gestartet wird, dann wird CHF 32.50 verwendet.
* Gegeben die Eingabe `abc`, `32,50`, eine leere Eingabe, `0` oder `-5`, wenn er bestätigt, dann erscheint `Ungültiger Stundenlohn.`, nichts wird gespeichert und die App fragt erneut.

#### US-02: Tägliche Sollzeit eingeben
Als **Temporärer** möchte ich meine tägliche Sollzeit laut Vertrag eingeben, damit die App weiss, ab wann Überstunden zählen.

**Akzeptanzkriterien**
* Stunden und Minuten werden einzeln abgefragt. Stunden sind eine ganze Zahl von 1 bis 24, Minuten eine ganze Zahl von 0 bis 59. Die Sollzeit darf höchstens 24 Std 00 Min sein.
* Die Sollzeit wird in Minuten in `einstellungen.txt` gespeichert (`soll_min`).
* Beim ersten Start wird sie zusammen mit dem Stundenlohn abgefragt (siehe US-01), später über `Einstellungen ändern` (Punkt 6, dann `Sollzeit pro Tag`).
* Gegeben `8` Std und `0` Min, wenn er bestätigt, dann erscheint `Sollzeit gespeichert: 8 Std 00 Min pro Tag` und `einstellungen.txt` enthält `soll_min=480`.
* Gegeben Minuten `60`, Stunden `0`, Stunden `abc`, eine leere Eingabe oder `24` Std und `30` Min, dann erscheint `Ungültige Eingabe.` und die App fragt erneut.

#### US-03: Zuschlag und Abzüge eingeben
Als **Temporärer** möchte ich den Überstunden-Zuschlag und die Abzüge (AHV, ALV, NBU) in Prozent eingeben können, die mir von der Temporärfirma vorgegeben werden, damit mein Lohn nach denselben Sätzen berechnet wird.

**Mock-up (Konsolen-Dialog)**

```
[EINSTELLUNGEN]
1. Stundenlohn (CHF 32.50)
2. Sollzeit pro Tag (8 Std 00 Min)
3. Überstunden-Zuschlag (25.00 %)
4. AHV-Abzug (5.30 %)
5. ALV-Abzug (1.10 %)
6. NBU-Abzug (3.74 %)
Deine Wahl [z = zurück]: 4
AHV-Abzug in % [z = zurück]: 5.3
AHV-Abzug gespeichert: 5.3 %
```

**Akzeptanzkriterien**
* Das Menü `Einstellungen ändern` (Hauptmenü, Punkt 6) zeigt alle Einstellungen mit ihrem aktuellen Wert. Die Person wählt den Wert, den sie ändern will, und gibt nur diesen einen Wert ein. Danach erscheint das Menü wieder, bis sie `z` eingibt.
* Zuschlag, AHV, ALV und NBU sind je ein Prozentwert von 0 bis 100 (mit Nachkommastellen erlaubt) und werden in `einstellungen.txt` gespeichert.
* Gegeben Punkt `4` und der Wert `5.3`, wenn er bestätigt wird, dann erscheint `AHV-Abzug gespeichert: 5.3 %`, `einstellungen.txt` enthält `ahv=5.3` und alle anderen Werte bleiben unverändert. Für Zuschlag, ALV und NBU gilt dasselbe (`zuschlag=25`, `alv=1.1`, `nbu=3.74`).
* Gegeben der Wert `0`, dann wird er akzeptiert.
* Gegeben der Wert `101`, `-1`, `abc`, `5,3` oder eine leere Eingabe, dann erscheint `Ungültiger Prozentwert (0 bis 100).` und derselbe Wert wird erneut abgefragt.

### Stunden eintragen (US-04, US-05: Person B, US-06: Person C)

#### US-04: Arbeitstag eintragen
Als **Temporärer** möchte ich einen Arbeitstag mit Datum, Startzeit und Endzeit eintragen, damit meine Stunden festgehalten sind.

**Akzeptanzkriterien**
* Das Datum wird in drei Schritten abgefragt: Tag (1 bis 31), Monat (1 bis 12) und Jahr (2000 bis 2100). `5` und `05` gelten beide. Die App setzt daraus `05.10.2026` zusammen. Zeiten haben das Format `HH:MM` von `00:00` bis `23:59` (z.B. `07:30`).
* Gegeben Tag `5`, Monat `10`, Jahr `2026`, Start `07:30` und Ende `17:00`, wenn er bestätigt, dann werden die Werte akzeptiert und die App fragt nach der Pause (US-05).
* Gegeben Tag `0`, `32` oder `abc` (Monat `0`, `13` oder `abc`, Jahr `1999`, `2101` oder `abc`), dann erscheint `Bitte eine ganze Zahl von 1 bis 31 eingeben.` (bzw. `1 bis 12`, `2000 bis 2100`) und nur diese Angabe wird erneut abgefragt.
* Gegeben Tag `31`, Monat `2`, Jahr `2026`, dann erscheint `Dieses Datum gibt es nicht.` und Tag, Monat und Jahr werden erneut abgefragt.
* Gegeben die Zeit `7:30`, `24:00`, `25:00` oder `abc`, dann erscheint `Ungültige Uhrzeit (HH:MM).` und die Zeit wird erneut abgefragt.
* Gegeben Start `17:00` und Ende `07:30` oder Start `17:00` und Ende `17:00`, dann erscheint `Das Ende muss nach dem Start liegen.` und das Ende wird erneut abgefragt.
* Gegeben es gibt schon einen Eintrag am `05.10.2026`, wenn Tag `5`, Monat `10` und Jahr `2026` eingegeben werden, dann erscheint `Für dieses Datum gibt es schon einen Eintrag.` und das Datum wird erneut abgefragt.

#### US-05: Pause eingeben
Als **Temporärer** möchte ich meine Pause in Minuten eingeben, damit nur meine echte Arbeitszeit zählt.

**Akzeptanzkriterien**
* Die Pause wird direkt nach Start und Ende abgefragt, als ganze Zahl in Minuten.
* Danach zeigt die App die Arbeitszeit des Tages, z.B. `Arbeitszeit: 8 Std 45 Min`.
* Gegeben Start `07:30`, Ende `17:00` und Pause `45`, dann erscheint `Arbeitszeit: 8 Std 45 Min`.
* Gegeben Pause `0`, dann wird sie akzeptiert.
* Gegeben Pause `abc`, `-5`, `4.5` oder leer, dann erscheint `Ungültige Pause.` und die Pause wird erneut abgefragt.
* Gegeben Start `07:30`, Ende `17:00` (570 Min) und Pause `570` oder mehr, dann erscheint `Die Pause muss kürzer sein als die Zeit zwischen Start und Ende.` und die Pause wird erneut abgefragt.

#### US-06: Einträge speichern und laden
Als **Temporärer** möchte ich, dass meine Einträge automatisch gespeichert und beim nächsten Start wieder geladen werden, damit nichts verloren geht.

**Akzeptanzkriterien**
* Jeder Eintrag wird nach der Pause in `stunden.txt` gespeichert, eine Zeile pro Eintrag (siehe Festlegung 7). Beim Start werden alle gültigen Zeilen geladen. Eine Zeile ist gültig, wenn sie 4 Felder hat und diese gleich geprüft werden wie in US-04 und US-05.
* Gegeben Datum `05.10.2026`, Start `07:30`, Ende `17:00` und Pause `45`, dann steht `05.10.2026;07:30;17:00;45` in `stunden.txt` und es erscheint `Eintrag gespeichert`.
* Gegeben `stunden.txt` enthält 3 gültige Zeilen, wenn die App startet, dann sind 3 Einträge geladen.
* Gegeben Zeile 2 lautet `05.10.2026;07:30;abc;45`, wenn die App startet, dann erscheint `Zeile 2 übersprungen: 05.10.2026;07:30;abc;45`, die anderen Zeilen werden geladen und die App stürzt nicht ab.
* Gegeben Zeile 1 und Zeile 3 haben beide das Datum `05.10.2026`, wenn die App startet, dann wird Zeile 1 geladen und es erscheint `Zeile 3 übersprungen: Datum doppelt`.
* Gegeben `stunden.txt` existiert nicht, wenn die App startet, dann startet sie mit einer leeren Liste ohne Fehlermeldung.

### Einträge verwalten und Abgabetermin (US-07, US-08: Person C, US-09: Person B)

#### US-07: Einträge anzeigen
Als **Temporärer** möchte ich alle Einträge eines Monats sehen, damit ich weiss, was ich gearbeitet habe.

**Akzeptanzkriterien**
* Der Monat wird in zwei Schritten abgefragt: Monat (1 bis 12) und Jahr (2000 bis 2100), z.B. `10` und `2026`. Die App setzt daraus `10.2026` zusammen.
* Die Einträge dieses Monats werden nach Datum sortiert und ab 1 nummeriert angezeigt, z.B. `1. 05.10.2026  07:30-17:00  Pause 45 Min  8 Std 45 Min`.
* Unter der Liste steht das Total der Arbeitszeit des Monats.
* Gegeben Einträge am 05.10.2026 (8 Std 45 Min), 06.10.2026 (7 Std 30 Min) und 12.11.2026, wenn `10.2026` gewählt wird, dann werden 2 Einträge als 1 und 2 angezeigt und das Total ist `16 Std 15 Min`.
* Gegeben es gibt keine Einträge in diesem Monat, dann erscheint `Keine Einträge für 10.2026.`
* Gegeben Monat `0`, `13` oder `abc` (Jahr `1999`, `2101` oder `abc`), dann erscheint `Bitte eine ganze Zahl von 1 bis 12 eingeben.` (bzw. `2000 bis 2100`) und diese Angabe wird erneut abgefragt.

#### US-08: Eintrag ändern oder löschen
Als **Temporärer** möchte ich einen falschen Eintrag ändern oder löschen können, damit meine Stunden stimmen.

**Akzeptanzkriterien**
* Die App zeigt die Liste des gewählten Monats (wie in US-07). Der Eintrag wird über seine Nummer gewählt. Danach zeigt die App ein Menü mit `Ändern` und `Löschen`. Mit `z` kommt man bei jeder dieser Fragen zurück ins Hauptmenü.
* Beim Ändern fragt die App zuerst, welcher Wert geändert wird (`Datum`, `Start`, `Ende` oder `Pause`), und fragt nur diesen neu ab. Die Prüfungen sind dieselben wie in US-04 und US-05. Es lassen sich nacheinander mehrere Werte ändern, mit `z` beendet man das Ändern.
* Gegeben Start, Ende und Pause passen nach der Änderung nicht zusammen (Ende nicht nach dem Start oder Pause zu lang), dann erscheint `Start, Ende und Pause passen nicht zusammen.` und der Eintrag bleibt unverändert.
* Nach jeder Änderung und jedem Löschen wird `stunden.txt` neu geschrieben.
* Gegeben eine Liste mit 3 Einträgen, wenn Nummer `2`, dann `1` (Ändern), dann `3` (Ende) gewählt und `16:30` eingegeben wird, dann zeigt die Liste das neue Ende und `stunden.txt` enthält die Änderung.
* Gegeben das Datum wird beim Ändern auf einen anderen Monat geändert (z.B. `03.11.2026`), dann erscheint der Eintrag danach in der Liste dieses Monats (siehe Festlegung 1).
* Gegeben beim Ändern wird ein Datum eingegeben, für das es schon einen anderen Eintrag gibt, dann erscheint `Für dieses Datum gibt es schon einen Eintrag.` und das Datum wird erneut abgefragt. Das bisherige Datum des gewählten Eintrags ist erlaubt.
* Gegeben Nummer `2` und danach `2` (löschen), wenn die App `Wirklich löschen? (j/n)` fragt und `j` eingegeben wird, dann ist der Eintrag weg und `stunden.txt` hat eine Zeile weniger.
* Gegeben die Rückfrage wird mit `n` beantwortet, dann bleibt der Eintrag unverändert.
* Gültig ist eine ganze Zahl von 1 bis zur Anzahl Einträge des Monats.
* Gegeben eine Liste mit 3 Einträgen, wenn `4` oder `abc` eingegeben wird, dann erscheint `Ungültige Nummer.` und die Nummer wird erneut abgefragt.
* Gegeben im Menü `Ändern`, `Löschen` wird `3`, `abc` oder nichts eingegeben, dann erscheint `Ungültige Wahl.` und die App fragt erneut.
* Gegeben der gewählte Monat hat keine Einträge, dann erscheint `Keine Einträge für 10.2026.` und die App kehrt ins Hauptmenü zurück.

#### US-09: Erinnerung an den Abgabetermin
Als **Temporärer** möchte ich beim Starten der App an den Abgabetermin erinnert werden, damit ich den Rapport nicht vergesse.

**Akzeptanzkriterien**
* Der Abgabetermin ist der letzte Tag des Monats (siehe Festlegung 6). Die Erinnerung erscheint beim Start in den letzten 4 Tagen des Monats (3 Tage vorher bis und mit Abgabetag), und nur wenn die Datei `rapport_MM_JJJJ.txt` für diesen Monat noch nicht existiert.
* Gegeben das heutige Datum ist `28.10.2026` und `rapport_10_2026.txt` existiert nicht, dann erscheint `Rapport Oktober bis 31.10.2026 abgeben - noch 3 Tage`.
* Gegeben das heutige Datum ist `30.10.2026`, dann lautet der Hinweis `... - noch 1 Tag`.
* Gegeben das heutige Datum ist `31.10.2026`, dann lautet der Hinweis `... - noch 0 Tage`.
* Gegeben das heutige Datum ist `25.02.2026` und `rapport_02_2026.txt` existiert nicht, dann erscheint `Rapport Februar bis 28.02.2026 abgeben - noch 3 Tage`.
* Gegeben das heutige Datum ist `27.10.2026` oder `01.11.2026`, dann erscheint keine Erinnerung für Oktober.
* Gegeben das heutige Datum ist `28.10.2026` und `rapport_10_2026.txt` existiert, dann erscheint keine Erinnerung.

### Berechnung und Rapport (Person D)

#### US-10: Überstunden ausrechnen
Als **Temporärer** möchte ich, dass die App meine Überstunden selbst ausrechnet, damit ich das nicht von Hand machen muss.

**Akzeptanzkriterien**
* Für jeden Tag (= jeden Eintrag) des gewählten Monats werden Normalstunden und Überstunden berechnet (Regel siehe Festlegung 3). Danach wird über den Monat summiert.

| Sollzeit | Arbeitszeit des Tages | Normalstunden | Überstunden |
|---|---|---|---|
| 8 Std 00 Min | 10 Std 00 Min | 8 Std 00 Min | 2 Std 00 Min |
| 8 Std 00 Min | 8 Std 00 Min | 8 Std 00 Min | 0 Std 00 Min |
| 8 Std 00 Min | 7 Std 30 Min | 7 Std 30 Min | 0 Std 00 Min |

* Gegeben Sollzeit 8 Std 00 Min und zwei Einträge mit 8 Std 45 Min und 7 Std 30 Min, wenn der Monat berechnet wird, dann sind die Normalstunden `15 Std 30 Min` und die Überstunden `0 Std 45 Min`.
* Gegeben ein Monat ohne Einträge, dann sind beide Werte `0 Std 00 Min`.

#### US-11: Übersicht anzeigen
Als **Temporärer** möchte ich eine Übersicht über meine Stunden und meinen Lohn sehen, damit ich weiss, was ich ungefähr verdiene.

**Akzeptanzkriterien**
* Die Übersicht wird für einen gewählten Monat angezeigt: Normalstunden, Überstunden, Bruttolohn, jeder Abzug einzeln und Nettolohn (Regeln siehe Festlegung 4 und 5).
* Gegeben Stundenlohn 32.50, Zuschlag 25 %, AHV 5.30 %, ALV 1.10 %, NBU 3.74 % und die Stunden aus US-10 (15 Std 30 Min normal, 0 Std 45 Min Überstunden), dann erscheint:

```
Normalstunden:     15 Std 30 Min
Überstunden:        0 Std 45 Min
Brutto:            CHF 534.22
AHV (5.30 %):      -CHF 28.31
ALV (1.10 %):      -CHF 5.88
NBU (3.74 %):      -CHF 19.98
Netto:             CHF 480.05
```

* Gegeben alle Abzüge sind 0 %, dann ist der Nettolohn gleich dem Bruttolohn.
* Gegeben der Monat hat keine Einträge, dann erscheint `Keine Einträge für 10.2026.` und es wird nichts berechnet.

#### US-12: Rapport als Datei speichern
Als **Lohnbuchhaltung** möchte ich vom Temporären einen Rapport als Textdatei erhalten, damit ich seine Stunden prüfen und mit der Lohnabrechnung vergleichen kann.

**Akzeptanzkriterien**
* Der Temporäre wählt den Monat, die App speichert den Rapport als `rapport_<MM>_<JJJJ>.txt`, z.B. `rapport_10_2026.txt`.
* Die Datei enthält den Monat, den Abgabetermin (`Abgabetermin: 31.10.2026`), alle Einträge (wie in US-07) und die Lohnübersicht (wie in US-11). Die Beträge sind identisch mit denen der Übersicht. Beispiel:

```
SMARTRAPPORT - RAPPORT 10.2026
Abgabetermin: 31.10.2026
----------------------------------------
1. 05.10.2026  07:30-17:00  Pause 45 Min  8 Std 45 Min
2. 06.10.2026  08:00-16:00  Pause 30 Min  7 Std 30 Min
Total: 16 Std 15 Min
----------------------------------------
Normalstunden:     15 Std 30 Min
Überstunden:        0 Std 45 Min
Brutto:            CHF 534.22
AHV (5.30 %):      -CHF 28.31
ALV (1.10 %):      -CHF 5.88
NBU (3.74 %):      -CHF 19.98
Netto:             CHF 480.05
```

* Gegeben der Monat `10.2026` mit Einträgen, wenn der Rapport gespeichert wird, dann erscheint `Rapport gespeichert als rapport_10_2026.txt` und die Datei existiert.
* Gegeben `rapport_10_2026.txt` existiert schon, dann fragt die App `Datei existiert bereits. Überschreiben? (j/n)`. Bei `j` wird sie überschrieben. Bei `n` bleibt sie unverändert und es erscheint `Rapport nicht gespeichert.`
* Gegeben der Monat hat keine Einträge, dann erscheint `Keine Einträge für 10.2026.` und es wird keine Datei angelegt.

---

## Project Requirements

Jede App muss drei Kriterien erfüllen, damit sie akzeptiert wird (Projektrichtlinien, Kapitel 2). SmartRapport erfüllt alle drei:

| Kriterium | Wo in der App | Stories |
|---|---|---|
| **Interaktive App** (Eingabe über die Konsole) | Hauptmenü und Fragen mit `input()` | alle |
| **Datenvalidierung** (Eingaben prüfen) | Prüffunktionen in `src/hilfen.py`, Fragen in `src/erfassung.py`, `src/einstellungen.py`, `src/verwaltung.py` | US-01 bis US-08 |
| **Dateiverarbeitung** (Lesen und Schreiben) | `stunden.txt`, `einstellungen.txt` und der Rapport im Ordner `daten/` | US-01 bis US-03, US-06, US-12 |

### 1. Interaktive App (Konsole)

Die App läuft in einer Schleife. Sie zeigt das Hauptmenü, fragt die Nummer eines Menüpunkts ab, führt ihn aus und zeigt das Menü wieder (`starte_app` in `main.py`). Alle Eingaben laufen über `lies_eingabe`, die Leerzeichen am Rand entfernt. Mit `7` (Beenden) beendet man die App. Wo es mehrere Möglichkeiten gibt (Einstellungen, Ändern oder Löschen), zeigt die App ein Untermenü (`frage_menue` in `src/hilfen.py`). Bei jeder Frage steht `[z = zurück]`: Mit `z` kommt man jederzeit zurück ins Hauptmenü, ohne etwas zu ändern. Strg+C und Strg+Z (Eingabe-Ende) beenden sie ebenfalls ohne Fehlermeldung.

Ein Arbeitstag wird so eingetragen:

```
Deine Wahl: 1
Tag (1-31) [z = zurück]: 5
Monat (1-12) [z = zurück]: 10
Jahr (z.B. 2026) [z = zurück]: 2026
Start (HH:MM) [z = zurück]: 07:30
Ende (HH:MM) [z = zurück]: 17:00
Pause in Minuten [z = zurück]: 45
Arbeitszeit: 8 Std 45 Min
Eintrag gespeichert
```

Die Person kann ausserdem Einträge anzeigen, ändern und löschen, ihre Einstellungen ändern, sich die Übersicht mit Lohn anzeigen lassen und den Rapport speichern.

### 2. Datenvalidierung

Jede Eingabe wird geprüft, bevor sie verwendet wird. Bei einem Fehler zeigt die App eine Meldung und fragt dieselbe Eingabe nochmals ab, das Programm stürzt nicht ab. Das Muster ist immer gleich: eine `while`-Schleife, die erst endet, wenn die Eingabe gültig ist. Erst danach wird mit `int()` oder `float()` umgewandelt.

| Eingabe | Prüfung | Funktion | Meldung |
|---|---|---|---|
| Menüwahl | nur Nummern, die im Menü stehen (Hauptmenü `1` bis `7`) | `frage_menue` | `Ungültige Wahl.` |
| Abbruch | `z` oder `Z` bei jeder Frage ausser im Hauptmenü | `lies_eingabe` (`raise ValueError`), aufgefangen in `starte_app` | `Zurück zum Hauptmenü.` |
| Datum | Tag `1` bis `31`, Monat `1` bis `12`, Jahr `2000` bis `2100`, einzeln abgefragt. Danach: das Datum existiert (`31.02.` ist ungültig), noch kein Eintrag | `frage_zahl`, `ist_gueltiges_datum`, `hat_eintrag_fuer_datum` in `frage_datum` | `Bitte eine ganze Zahl von 1 bis 31 eingeben.` und `Dieses Datum gibt es nicht.` |
| Uhrzeit | Format `HH:MM`, `00:00` bis `23:59` | `ist_gueltige_uhrzeit` in `frage_uhrzeit` | `Ungültige Uhrzeit (HH:MM).` |
| Ende | muss nach dem Start liegen | `frage_eintrag` | `Das Ende muss nach dem Start liegen.` |
| Start, Ende und Pause beim Ändern | die Arbeitszeit bleibt grösser als 0 | `ist_arbeitszeit_gueltig` in `aendere_eintrag` | `Start, Ende und Pause passen nicht zusammen.` |
| Pause | ganze Zahl, kürzer als die Arbeitszeit | `ist_nur_ziffern` in `frage_pause` | `Ungültige Pause.` |
| Monat | Monat `1` bis `12`, Jahr `2000` bis `2100`, einzeln abgefragt | `frage_zahl` in `frage_monat` | `Bitte eine ganze Zahl von 1 bis 12 eingeben.` |
| Stundenlohn | Zahl grösser 0, nur Punkt als Dezimaltrennzeichen | `ist_dezimalzahl` in `frage_stundenlohn` | `Ungültiger Stundenlohn.` |
| Sollzeit | Stunden `1` bis `24`, Minuten `0` bis `59` | `frage_sollzeit_stunden`, `frage_sollzeit_minuten` | `Ungültige Eingabe.` |
| Zuschlag und Abzüge | Zahl von `0` bis `100` | `frage_prozent` | `Ungültiger Prozentwert (0 bis 100).` |
| Nummer eines Eintrags | kommt in der Liste vor | `waehle_eintrag` | `Ungültige Nummer.` |
| Ja oder Nein | `j` oder `n` (auch `J` und `N`) | `frage_ja_nein` | `Bitte j oder n eingeben.` |
| Zeilen in `stunden.txt` | 4 Felder, gleiche Prüfungen wie beim Eintragen, Datum nicht doppelt | `ist_gueltige_zeile` | `Zeile 2 übersprungen: ...` |

So sieht die Prüfung der Pause aus (`src/erfassung.py`):

```python
def frage_pause(dauer_min):
    while True:
        eingabe = lies_eingabe("Pause in Minuten")
        if not ist_nur_ziffern(eingabe):
            print("Ungültige Pause.")
        elif int(eingabe) >= dauer_min:
            print("Die Pause muss kürzer sein als die Zeit zwischen "
                  "Start und Ende.")
        else:
            return int(eingabe)
```

Die Eingabe wird zuerst als Text geprüft (`ist_nur_ziffern`). So führen `abc`, `4.5`, `-5` oder eine leere Eingabe nicht zu einem Absturz bei `int()`.

### 3. Dateiverarbeitung

Die App liest und schreibt drei Arten von Textdateien im Ordner `daten/`:

| Datei | Richtung | Inhalt | Beispiel |
|---|---|---|---|
| `stunden.txt` | lesen beim Start, schreiben nach jeder Änderung | alle Einträge, eine Zeile pro Tag | `05.10.2026;07:30;17:00;45` |
| `einstellungen.txt` | lesen beim Start, schreiben nach jeder Änderung | Stundenlohn, Sollzeit, Zuschlag, Abzüge | `stundenlohn=32.50` |
| `rapport_MM_JJJJ.txt` | schreiben | Rapport eines Monats mit Einträgen und Lohnübersicht | `rapport_10_2026.txt` |

Der Rapport sieht so aus:

```
SMARTRAPPORT - RAPPORT 10.2026
Abgabetermin: 31.10.2026
----------------------------------------
1. 05.10.2026  07:30-17:00  Pause 45 Min  8 Std 45 Min
2. 06.10.2026  08:00-16:00  Pause 30 Min  7 Std 30 Min
Total: 16 Std 15 Min
----------------------------------------
Normalstunden:     15 Std 30 Min
Überstunden:        0 Std 45 Min
Brutto:            CHF 534.22
AHV (5.30 %):      -CHF 28.31
ALV (1.10 %):      -CHF 5.88
NBU (3.74 %):      -CHF 19.98
Netto:             CHF 480.05
```

Der Zugriff auf Dateien steckt an genau zwei Stellen in `src/hilfen.py` (`lese_zeilen_aus_datei` und `schreibe_zeilen_in_datei`). Dort fängt ein `try`/`except` mit konkreten Fehlern ab, was schiefgehen kann:

```python
try:
    with open(pfad, "r", encoding="utf-8-sig",
              errors="ignore") as datei:
        return datei.readlines()
except FileNotFoundError:
    return None
except PermissionError:
    print(f"Datei kann nicht gelesen werden: {pfad}")
    return None
```

| Was schiefgeht | Was die App macht |
|---|---|
| `stunden.txt` fehlt oder wurde gelöscht | startet mit einer leeren Liste, die Datei wird beim nächsten Speichern neu angelegt |
| `einstellungen.txt` fehlt (erster Start) | die App fragt Stundenlohn und Sollzeit, für Zuschlag und Abzüge gelten die Standardwerte und die Datei wird neu angelegt |
| Der Ordner `daten/` fehlt | er wird beim Start und beim Speichern neu angelegt |
| Die Datei ist schreibgeschützt | die App zeigt `Speichern nicht möglich: ...` und läuft weiter |
| Eine Zeile ist kaputt oder das Datum doppelt | die Zeile wird mit `Zeile 2 übersprungen: ...` gemeldet, die anderen werden geladen |
| Unlesbare Zeichen in der Datei | sie werden weggelassen. Ist eine Zeile dadurch ungültig, wird sie übersprungen |

---

## Aufgabenverteilung

| Person | Name | Stories | Eigene Dateien |
|---|---|---|---|
| **A** | Cédric Kialunda | US-01 Stundenlohn, US-02 Sollzeit, US-03 Zuschlag und Abzüge | `src/einstellungen.py`, `src/hilfen.py`, `src/pfade.py` |
| **B** | Leonard Qelaj | US-04 Arbeitstag, US-05 Pause, US-09 Erinnerung, Hauptmenü (Festlegung 8) | `src/erfassung.py`, `src/erinnerung.py`, `main.py` |
| **C** | Bledi Isufi | US-06 Speichern und Laden, US-07 Einträge anzeigen, US-08 Ändern und Löschen | `src/speicher.py`, `src/verwaltung.py` |
| **D** | Rafaa El Sherkasi | US-10 Überstunden, US-11 Übersicht, US-12 Rapport-Datei | `src/berechnung.py`, `src/rapport.py` |

**Warum so:**
* A schreibt dreimal dasselbe Muster (fragen, prüfen, speichern). Dazu kommt `src/hilfen.py`, eine Sammlung kleiner Funktionen, die alle brauchen.
* B prüft Eingaben (Datum, Uhrzeit, Pause) und baut das Hauptmenü.
* C arbeitet mit Listen und Dictionaries: Dateien lesen und schreiben, sortieren, nummerieren, ändern, löschen.
* D rechnet: Überstunden pro Tag, Lohn, Abzüge, Rundung, und schreibt die Rapport-Datei.

---

## Projektmanagement

**So haben wir gearbeitet**
* Zuerst haben wir die User Stories mit Akzeptanzkriterien geschrieben, dann jeder Person drei Stories und eigene Dateien zugeteilt.
* Jede Person arbeitet in ihren eigenen Dateien, damit parallel gearbeitet werden kann. Gemeinsame Funktionen liegen in `src/hilfen.py`.
* Den Code teilen wir über ein öffentliches GitHub-Repository. Der interne Plan steht in `docs/teamplan.md`.

**Herausforderungen und Lösungen**

| Herausforderung | Lösung |
|---|---|
| Wir sind Programmier-Anfänger, der erste Umfang war zu gross und zu kompliziert | Umfang reduziert (keine Datenbank, nur Textdateien) und den Code auf Kursniveau vereinfacht |
| Merge-Konflikte, wenn zwei Personen dieselbe Datei ändern | Eigene Dateien pro Person, vor dem Arbeiten `git pull` |
| Nicht alle waren gleich schnell, spätere Stories brauchen frühere | Aufbau der Daten und Funktionsnamen vorher im Teamplan festgelegt |
| Uneinheitliche und unklare Namen | Regel: jede Funktion beginnt mit einem Verb, danach ein gemeinsames Aufräumen |
| Rückmeldung: Menüführung umständlich und Code doppelt | Untermenüs, `z` zum Zurückgehen, Datum in drei Schritten, doppelte Teile in gemeinsame Funktionen |

---

## Implementation

### Technologie
* Python 3.x, nur die Standardbibliothek (`os`, `datetime`). Keine externen Bibliotheken.
* Konsolenanwendung, ohne Website und ohne Zusatzprogramme.

### Projektstruktur

```
SmartRapport/
├── main.py                 # Start der App und Hauptmenü
├── README.md
├── src/                    # der ganze Programmcode
│   ├── berechnung.py       # Überstunden, Lohn, Übersicht (US-10, US-11)
│   ├── einstellungen.py    # Stundenlohn, Sollzeit, Zuschlag, Abzüge (US-01 bis US-03)
│   ├── erfassung.py        # Arbeitstag und Pause eintragen (US-04, US-05)
│   ├── erinnerung.py       # Erinnerung an den Abgabetermin (US-09)
│   ├── hilfen.py           # gemeinsame Hilfsfunktionen
│   ├── pfade.py            # Speicherorte der Dateien
│   ├── rapport.py          # Rapport als Textdatei (US-12)
│   ├── speicher.py         # Einträge speichern und laden (US-06)
│   └── verwaltung.py       # Einträge anzeigen, ändern, löschen (US-07, US-08)
├── beispieldaten/          # Demodaten für die Vorführung (stunden.txt, einstellungen.txt)
├── daten/                  # wird von der App angelegt: stunden.txt, einstellungen.txt, Rapporte
└── docs/teamplan.md        # interner Teamplan
```

### Ablaufskizze

So läuft die App ab, von oben nach unten:

```
Start
  → lade_startdaten()                 Ordner daten/, Einstellungen (erster Start: fragen), Einträge laden, Erinnerung
  → Menü-Schleife:
        frage_hauptmenue()            Menü zeigen und Nummer fragen
        fuehre_menuepunkt_aus()       1 bis 6: Menüpunkt ausführen, danach wieder das Menü
                                      7: "Auf Wiedersehen!" → Schleife endet
  → Ende
```

Strg+C oder Strg+Z beenden die Schleife ebenfalls (`try`/`except` in `starte_app`). Gespeichert wird schon bei jeder Änderung, es geht nichts verloren. Gibt jemand bei einer Frage `z` ein, löst `lies_eingabe` mit `raise` einen `ValueError` aus. Er bricht die laufende Funktion ab, `starte_app` fängt ihn auf, zeigt `Zurück zum Hauptmenü.` und danach wieder das Menü.

### Funktionsbaum

Wer welche Funktion aufruft (die Datei steht rechts):

```
starte_app()                                                   main.py
├── lade_startdaten()
│   ├── lege_daten_ordner_an()                                 pfade.py
│   ├── lade_einstellungen()                                   einstellungen.py
│   │   ├── lese_zeilen_aus_datei()                            hilfen.py
│   │   └── uebernimm_einstellung_aus_zeile()
│   ├── frage_erste_einstellungen()                            einstellungen.py
│   │   └── aendere_stundenlohn(), aendere_sollzeit()          (nur beim ersten Start)
│   ├── lade_eintraege()                                       speicher.py
│   │   ├── lese_zeilen_aus_datei()
│   │   └── wandle_zeile_in_eintrag_um() → ist_gueltige_zeile()
│   └── zeige_erinnerung()                                     erinnerung.py
│       └── baue_erinnerung_text() → berechne_abgabetermin(), baue_rapport_pfad()
└── Menü-Schleife
    ├── frage_hauptmenue() → frage_menue()                     hilfen.py
    └── fuehre_menuepunkt_aus()
        ├── 1  trage_arbeitstag_ein()                          erfassung.py
        │      ├── frage_eintrag() → frage_datum(), frage_uhrzeit(), frage_pause()
        │      ├── berechne_arbeitszeit_min()                  hilfen.py
        │      └── speichere_eintraege()                       speicher.py
        │          └── schreibe_zeilen_in_datei()              hilfen.py
        ├── 2  zeige_eintraege()                               verwaltung.py
        │      ├── frage_monats_eintraege()                    hilfen.py
        │      └── zeige_liste() → baue_eintragszeilen()
        ├── 3  aendere_oder_loesche_eintrag()                  verwaltung.py
        │      ├── frage_monats_eintraege(), waehle_eintrag(), frage_menue()
        │      ├── aendere_eintrag() → frage_menue(), frage_neuen_eintrag(),
        │      │                       ist_arbeitszeit_gueltig(), speichere_eintraege()
        │      └── loesche_eintrag() → frage_ja_nein(), speichere_eintraege()
        ├── 4  zeige_uebersicht()                              berechnung.py
        │      ├── frage_monats_eintraege()                    hilfen.py
        │      ├── berechne_monat() → berechne_ueberstunden()
        │      └── baue_uebersicht_zeilen()
        ├── 5  speichere_rapport()                             rapport.py
        │      ├── frage_monats_eintraege()                    hilfen.py
        │      ├── baue_rapport() → berechne_monat(), baue_eintragszeilen(),
        │      │                    baue_uebersicht_zeilen()
        │      └── schreibe_zeilen_in_datei()                  hilfen.py
        ├── 6  aendere_einstellungen()                         einstellungen.py
        │      ├── baue_einstellungs_menue(), frage_menue()
        │      ├── aendere_stundenlohn() → frage_stundenlohn()
        │      ├── aendere_sollzeit() → frage_sollzeit_stunden(), frage_sollzeit_minuten()
        │      └── aendere_prozentsatz() → frage_prozent()
        └── 7  Beenden
```

### Input, Processing, Output

Jede Funktion gehört zu einer der drei Gruppen (Empfehlung für das Programmdesign). Die Funktionen für die Verarbeitung (Processing) geben nur ein Ergebnis zurück. Sie lesen nichts ein, zeigen nichts an und schreiben keine Dateien.

| Gruppe | Aufgabe | Funktionen (Beispiele) |
|---|---|---|
| **Input** | Eingaben und Dateien lesen | `lies_eingabe`, `frage_menue`, `frage_hauptmenue`, `frage_monats_eintraege`, `frage_datum`, `frage_zahl`, `frage_uhrzeit`, `frage_pause`, `frage_monat`, `frage_ja_nein`, `frage_prozent`, `waehle_eintrag`, `lese_zeilen_aus_datei`, `lade_einstellungen`, `lade_eintraege` |
| **Processing** | prüfen, umwandeln, rechnen | `ist_gueltiges_datum`, `ist_gueltige_uhrzeit`, `ist_nur_ziffern`, `ist_dezimalzahl`, `wandle_zeit_in_minuten_um`, `wandle_minuten_in_text_um`, `berechne_arbeitszeit_min`, `berechne_ueberstunden`, `berechne_monat`, `berechne_abgabetermin`, `filtere_eintraege_nach_monat`, `baue_uebersicht_zeilen`, `baue_eintragszeilen`, `baue_rapport` |
| **Output** | anzeigen und speichern | `zeige_eintraege`, `zeige_liste`, `zeige_uebersicht`, `zeige_erinnerung`, `speichere_eintraege`, `speichere_einstellungen`, `speichere_rapport`, `schreibe_zeilen_in_datei` |
| **Ablauf** | Input, Processing und Output verbinden | `starte_app`, `fuehre_menuepunkt_aus`, `trage_arbeitstag_ein`, `aendere_eintrag`, `loesche_eintrag`, `aendere_stundenlohn` |

### Starten
Immer im Hauptordner des Projekts starten, sonst findet die App den Ordner `daten/` nicht:

```
python main.py
```

Beim ersten Start legt die App den Ordner `daten/` an und fragt nach Stundenlohn und Sollzeit. Danach legt sie `einstellungen.txt` an (Zuschlag und Abzüge mit Standardwerten).

### Demo mit Beispieldaten
Im Ordner `beispieldaten/` liegen fertige Daten für die Vorführung: 89 Arbeitstage von August bis November 2026 (kurze und lange Tage, Wochenenden, eine Ferienwoche) und die Einstellungen (Stundenlohn 32.50, Sollzeit 8 Std 00 Min). Damit sind Anzeigen, Übersicht und Rapport sofort sichtbar, ohne etwas einzugeben.

Windows (PowerShell), im Hauptordner:

```
New-Item -ItemType Directory -Force daten
Copy-Item beispieldaten\* daten
python main.py
```

Mac und Linux, im Hauptordner:

```
mkdir -p daten
cp beispieldaten/* daten/
python3 main.py
```

Zum Ausprobieren: Punkt `4` mit Monat `10` und Jahr `2026` zeigt die Stunden, Überstunden und den Lohn aus 25 Arbeitstagen. Punkt `5` speichert den Rapport. Den Ordner `daten/` kann man jederzeit löschen, die App legt ihn wieder an.

### Dateien und Bibliotheken
* `daten/stunden.txt`: alle Einträge, eine Zeile pro Tag (`05.10.2026;07:30;17:00;45`).
* `daten/einstellungen.txt`: Stundenlohn, Sollzeit, Zuschlag und Abzüge (`schluessel=wert`).
* `daten/rapport_MM_JJJJ.txt`: der gespeicherte Rapport eines Monats.
* `os`: legt den Ordner `daten/` an und prüft, ob eine Datei existiert. `datetime`: liefert das heutige Datum für die Erinnerung.
