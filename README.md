# Dji-Headtracking
Dji Headtracking over SBUS

Die DJI Goggles 3 liefern Kopfbewegungen über die O4 Air Unit Pro an den ESP32-S3. Die Bridge steuert den C-20T-Gimbal und stellt die Bedienoberfläche im Browser bereit. Die Bilder zeigen die Verkabelung und die Bedienseite der Firmware 1.12.0.

[Signierte Firmware und Versionshinweise](https://github.com/maximum1908/Dji-Headtracking/releases/latest)

## Verkabelung

![Signalplan der DJI O4 Air Unit Pro, des PWM-Eingangs, des ESP32-S3 und des C-20T-Gimbals](docs/bilder/verkabelung.png)

Der S.Bus-Ausgang der O4 führt zu GPIO 4, das PWM-Signal zu GPIO 5. GPIO 7 (TX) geht an UART_RX des Gimbals, GPIO 6 (RX) an UART_TX. Die Geräte teilen sich GND.

## Schaltquelle und Klopfempfindlichkeit

![Geräteoberfläche mit der Auswahl PWM-Schalter oder Kopfschalter, der Modusanzeige und den drei Klopfeinstellungen](docs/bilder/kopfschalter.png)

Die beiden Ausschnitte zeigen die Geräteoberfläche mit simulierten Signalen. Bei „Kopfschalter (Einzelklopfer)“ lassen sich Empfindlichkeit, Bewegungstoleranz und die Wartezeit auf einen zweiten Klopfer anpassen.

## WLAN und Firmware-Updates

![WLAN-Einrichtung, Verbindungsstatus und angebotenes Firmware-Update mit der Schaltfläche Update installieren](docs/bilder/wlan-updates.png)

Das WLAN und die angebotene Version 1.12.1 sind Beispieldaten. Der ESP prüft automatisch auf neue Versionen. Erst der Klick auf „Update installieren“ startet den Firmware-Download.
