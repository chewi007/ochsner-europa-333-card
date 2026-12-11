# Einrichtung (Deutsch)

1. JavaScript wie im README installieren; alte doppelte Ressourcen entfernen.
2. Karte `custom:europa-333-control` hinzufügen, Editor öffnen und tatsächliche Sensoren zuordnen. Beispielnamen sind keine automatische Geräteerkennung.
3. Sprache und Sektionen auswählen. Optionale Sensoren leer lassen, wenn nicht vorhanden. Konfigurationsprüfung beachten.
4. Recorder und Energie-Statistiken prüfen. Betriebszeiten sind beobachtete Zeiten des gewählten Binärsensors.
5. Schreibsteuerung zunächst deaktiviert lassen. Erst nach Prüfung von Hardware, Skalierung, Register und zulässigen Grenzen eine echte Number-Entität zuordnen. Die auskommentierte Modbus-Vorlage ist keine Herstellerfreigabe. Bei der ersten Änderung den Rücklesesensor und das Gerät prüfen.
6. Bei Problemen vorherige JS-Version wiederherstellen und Ressourcen-URL ändern. Bestehende YAML sichern.
