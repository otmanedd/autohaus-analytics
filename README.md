# Autohaus Analytics ETL & Dashboard

Dieses Projekt demonstriert ein **End-to-End Data Warehouse und BI Dashboard** für ein Autohaus-Beispiel. Es umfasst den **Datenimport**, **ETL-Prozess**, **Datenmodellierung** und ein **interaktives Dashboard** in Tableau Public.

---

## Projektübersicht

**Technologien:**
- Python 3.11
- pandas, SQLAlchemy
- SQLite (lokale Datenbank)
- Tableau Public
- Git & GitHub

**Hauptbestandteile:**
1. **ETL-Pipeline**
   - Erstellen von Dimension- und Faktentabellen:
     - `dim_customer`
     - `dim_vehicle`
     - `dim_date`
     - `fact_sales`
     - `fact_service`
   - Laden von CSV-Daten in SQLite
   - Daten-Transformationen (z. B. E-Mail Normalisierung, Datumstabelle)

2. **Dashboard**
   - Interaktive Visualisierungen:
     - Umsatz pro Stadt (Bar Chart)
     - Verkäufe pro Fahrzeugmodell (Bar Chart)
     - Service-Kosten pro Monat (Line Chart)
   - Filter: City, Vehicle Model
   - Tableau Public Dashboard

---

## Installation & Setup

1. **Repository klonen**
```bash
git clone https://github.com/otmanedd/autohaus-analytics.git
cd autohaus-analytics
```

## Virtuelle Umgebung erstellen
```
python3 -m venv venv
source venv/bin/activate

```
## Python-Abhängigkeiten installieren
```
pip install -r requirements.txt

```
## ETL-Pipeline ausführen
```
python simple_etl_sqlite.py
```
## Dashboard in Tableau Public
CSVs aus SQLite exportieren (falls Tableau Public keine SQLite-Verbindung unterstützt):
```
sqlite3 autohaus.db
.mode csv
.headers on
.once dim_customer.csv
SELECT * FROM dim_customer;
-- Wiederhole für alle Tabellen --
.quit

```

## Projektstruktur
```
autohaus-analytics/
├─ data/                   # CSV-Dateien (customers.csv, sales.csv, vehicles.csv, service.csv)
├─ simple_etl_sqlite.py    # Python ETL-Skript
├─ requirements.txt        # Python-Abhängigkeiten
├─ README.md               # Projektbeschreibung
└─ venv/                   # Virtuelle Umgebung (nicht auf GitHub)


```
## Ergebnis
SQLite Datenbank: autohaus.db
Interaktives Tableau Dashboard
End-to-End Projekt

## Autor
Otmane Dyaf

## Lizenz
Dieses Projekt ist frei nutzbar
