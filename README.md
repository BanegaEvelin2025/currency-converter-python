# Währungsrechner mit Python und API

Eine konsolenbasierte Anwendung zur Umrechnung von Währungen mit aktuellen Wechselkursen aus einer externen API.

## Funktionen

- Geldbeträge zwischen verschiedenen Währungen umrechnen
- Aktuelle Wechselkurse über eine REST-API abrufen
- Währungscodes automatisch in Großbuchstaben umwandeln
- Positive Geldbeträge validieren
- Ungültige Währungscodes erkennen
- Fehler bei fehlender Internetverbindung behandeln
- Mehrere Umrechnungen nacheinander durchführen
- Datum des verwendeten Wechselkurses anzeigen

## Beispiele für Währungscodes

- `EUR` – Euro
- `USD` – US-Dollar
- `GBP` – Britisches Pfund
- `CHF` – Schweizer Franken
- `JPY` – Japanischer Yen
- `ARS` – Argentinischer Peso

## Verwendete Technologien

- Python 3
- Frankfurter REST API
- JSON
- HTTP-Anfragen
- Visual Studio Code
- GitHub

## Verwendete API

Dieses Projekt verwendet die kostenlose Frankfurter API:

```text
https://api.frankfurter.dev
```

Für die Nutzung ist kein API-Schlüssel erforderlich.

## Projektstruktur

```text
currency-converter-python/
├── currency_converter.py
└── README.md
```

## Ausführung

1. Das Repository herunterladen.
2. Ein Terminal im Projektordner öffnen.
3. Das Programm starten:

```bash
python currency_converter.py
```

Eine aktive Internetverbindung ist erforderlich.

## Beispiel

```text
=== Währungsrechner ===

--- Neue Umrechnung ---
Betrag: 100
Von Währung (z. B. EUR): EUR
In Währung (z. B. USD): USD

100.00 EUR = 115.96 USD
Wechselkurs: 1 EUR = 1.1596 USD
Kursdatum: 2026-08-19
```

Der angezeigte Wechselkurs kann sich abhängig vom Kursdatum verändern.

## Lernziele

Mit diesem Projekt habe ich folgende Kenntnisse angewendet:

- Abrufen von Daten über eine REST-API
- Verarbeitung von JSON-Daten
- Durchführung von HTTP-Anfragen
- Verwendung von Funktionen
- Schleifen und Bedingungen
- Validierung von Benutzereingaben
- Behandlung von HTTP- und Verbindungsfehlern
- Strukturierung eines Python-Programms

## Autorin

Evelin Banega