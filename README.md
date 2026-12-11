# Dji-Headtracking
Dji Headtracking over SBUS

Die DJI Goggles 3 liefern Kopfbewegungen über die O4 Air Unit Pro an den ESP32-S3. Die Bridge steuert den C-20T-Gimbal und stellt die Bedienoberfläche im Browser bereit. Die Bilder zeigen die Verkabelung und die Bedienseite mit Beispieldaten.

## Aktueller Gimbal-Stand · WLAN R3

Die Firmware basiert auf v10-K2 mit dem Zwei-Positionen-Kopfschalter und beidseitig bis zu 160° Gier-Sollwinkel. Vor dem Einbau den Mac-Installer einmal per USB ausführen und den persönlichen Update-Code sichern. Spätere Revisionen lassen sich direkt im offenen Modell-WLAN **C20T-Gimbal** installieren. Das passende Paket vorher herunterladen, die Steuerung auf All-Zero schalten und die Aufnahme beenden. Im Browser **192.168.4.1 → Firmware → Update installieren** wählen. Das funktioniert auch ohne angeschlossenen PWM-Schalter.

[WLAN R3 für Mac, DIO und OPI herunterladen](https://github.com/maximum1908/Dji-Headtracking/releases/tag/wlan-r3)

![Firmwareseite von WLAN R3 mit DIO als Beispielprofil](docs/bilder/firmware-r3.png)

## Verkabelung

![Signalplan der DJI O4 Air Unit Pro, des PWM-Eingangs, des ESP32-S3 und des C-20T-Gimbals](docs/bilder/verkabelung.png)

Der S.Bus-Ausgang der O4 führt zu GPIO 4, das PWM-Signal zu GPIO 5. GPIO 7 (TX) geht an UART_RX des Gimbals, GPIO 6 (RX) an UART_TX. Die Geräte teilen sich GND.

## Schaltquelle wählen

![Geräteoberfläche mit der Auswahl PWM-Schalter oder Kopfschalter, der Modusanzeige und den Klopfzählern](docs/bilder/kopfschalter.png)

In der früheren Reihe ab 1.12.6 verwendet „Kopfschalter (Einzelklopfer)“ die festen Werte aus v10. Ein bestätigter Einzelklopfer wechselt nach dem 420-ms-Doppelklopferfenster einmal zwischen Gimbal aktiv und All-Zero. Beim Zwei-Positionen-PWM-Schalter gilt unten für Gimbal aktiv und oben für All-Zero.

## Bedienoberfläche der früheren Reihe 1.12

![WLAN-Einrichtung, Verbindungsstatus und angebotenes Firmware-Update mit der Schaltfläche Update installieren](docs/bilder/wlan-updates.png)

Das WLAN und die angebotene Version 1.12.1 sind Beispieldaten. Der ESP prüft automatisch auf neue Versionen. Erst der Klick auf „Update installieren“ startet den Firmware-Download.
