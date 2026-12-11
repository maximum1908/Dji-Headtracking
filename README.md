# Dji-Headtracking
Dji Headtracking over SBUS

Die DJI Goggles 3 liefern Kopfbewegungen über die O4 Air Unit Pro an den ESP32-S3. Die Bridge steuert den C-20T-Gimbal und stellt die Bedienoberfläche im Browser bereit. Die Bilder zeigen die Verkabelung und die Bedienseite mit Beispieldaten.

## Aktueller Gimbal-Stand · WLAN R6

**Neu: Klopfstärke einstellen.** Auf der Startseite regelt ein Schieberegler die benötigte Klopfstärke von **1 (leicht)** bis **10 (kräftig)**. **Stufe 5** entspricht der bisherigen Erkennung. Nach **Speichern** bleibt der Wert auch nach dem Ausschalten erhalten. Beim Update bestehender Einstellungen wird automatisch Stufe 5 übernommen. Der Regler wirkt nur beim Kopfschalter; die Prüfung auf Doppelklopfer bleibt aktiv.

Die Firmware basiert auf v10-K2 mit dem Zwei-Positionen-Kopfschalter und beidseitig bis zu 160° Gier-Sollwinkel. Direkt auf der **Startseite** und unter **Firmware & WLAN** können bis zu fünf 2,4-GHz-WLANs dauerhaft gespeichert, ausgewählt und gelöscht werden. Ist das gewählte WLAN nicht erreichbar, versucht der ESP32 die anderen gespeicherten Netzwerke.

**WLANs suchen** zeigt die vom ESP32 empfangenen 2,4-GHz-Netze nach Signalstärke an. Netzwerk auswählen, Passwort eingeben und **Speichern & verbinden** anklicken. Ein WLAN-Name kann auch von Hand eingegeben werden.

Der ESP32 prüft GitHub beim Verbinden und alle zwölf Stunden, sobald All-Zero aktiv ist. Ein verfügbares Update wird angezeigt. Erst **Update installieren** bestätigt den Download und die Installation. Es sind weder eine Anmeldung noch ein manueller Dateidownload nötig. Modell vorher abstellen, Antrieb ausschalten, Aufnahme beenden und All-Zero halten. Signatur, Flashprofil und Prüfsumme werden geprüft.

Zur Einrichtung mit **C20T-Gimbal** verbinden und **http://192.168.4.1/** öffnen. Nach dem Verbinden zeigt die Oberfläche zusätzlich die Adresse im Heim-WLAN. Gespeicherte Zugangsdaten bleiben nach dem Ausschalten erhalten. Personen mit Zugriff auf das Modell- oder Heim-WLAN können die Oberfläche bedienen.

[WLAN R6 für Mac, DIO und OPI herunterladen](https://github.com/maximum1908/Dji-Headtracking/releases/tag/wlan-r6)

WLAN R6 wurde für DIO und OPI gebaut und mit aufgezeichneten Kopfbewegungen sowie zusätzlichen Tests für Klopfstärke und gespeicherte Einstellungen geprüft. Der neue Regler wurde noch nicht am echten Gimbal erprobt.

## Verkabelung

![Signalplan der DJI O4 Air Unit Pro, des PWM-Eingangs, des ESP32-S3 und des C-20T-Gimbals](docs/bilder/verkabelung.png)

Der S.Bus-Ausgang der O4 führt zu GPIO 4, das PWM-Signal zu GPIO 5. GPIO 7 (TX) geht an UART_RX des Gimbals, GPIO 6 (RX) an UART_TX. Die Geräte teilen sich GND.

## Schaltquelle wählen

![Geräteoberfläche mit der Auswahl PWM-Schalter oder Kopfschalter, der Modusanzeige und den Klopfzählern](docs/bilder/kopfschalter.png)

In der früheren Reihe ab 1.12.6 verwendet „Kopfschalter (Einzelklopfer)“ die festen Werte aus v10. Ein bestätigter Einzelklopfer wechselt nach dem 420-ms-Doppelklopferfenster einmal zwischen Gimbal aktiv und All-Zero. Beim Zwei-Positionen-PWM-Schalter gilt unten für Gimbal aktiv und oben für All-Zero.

## Bedienoberfläche der früheren Reihe 1.12

![WLAN-Einrichtung, Verbindungsstatus und angebotenes Firmware-Update mit der Schaltfläche Update installieren](docs/bilder/wlan-updates.png)

Das WLAN und die angebotene Version 1.12.1 sind Beispieldaten. Der ESP prüft automatisch auf neue Versionen. Erst der Klick auf „Update installieren“ startet den Firmware-Download.
