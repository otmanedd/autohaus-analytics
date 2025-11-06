Autohaus-Analytics - Quick start (Mac)

Dateien:
  - data/customers.csv
  - data/sales.csv
  - data/vehicles.csv
  - data/service.csv
  - simple_etl.py
  - requirements.txt

1) Voraussetzungen installieren (auf macOS):
   - Homebrew (falls nicht installiert):
     /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   - Python 3 (via brew):
     brew install python
   - Git:
     brew install git
   - VSCode (optional):
     brew install --cask visual-studio-code
   - Docker Desktop (für Mac):
     https://www.docker.com/products/docker-desktop (Installiere und starte Docker)

2) Projektordner öffnen:
   cd /path/to/where/you/want
   git clone <or just copy> /mnt/data/autohaus-analytics
   cd autohaus-analytics

3) Virtuelle Umgebung & Abhängigkeiten:
   python3 -m venv venv
   source venv/bin/activate
   pip install --upgrade pip
   pip install -r requirements.txt

4) Postgres lokal mit Docker starten:
   docker run --name autohaus-postgres -e POSTGRES_USER=user -e POSTGRES_PASSWORD=password -e POSTGRES_DB=autohaus -p 5432:5432 -d postgres:14

5) ETL ausführen (schreibt in Postgres):
   source venv/bin/activate
   python simple_etl.py --db postgresql://user:password@localhost:5432/autohaus

   Oder ohne Postgres (sqlite lokal):
   python simple_etl.py
   -> erstellt autohaus.db im Projektordner

6) Überprüfen (mit psql oder DB-Tool wie DBeaver):
   psql -h localhost -U user -d autohaus -c "SELECT count(*) FROM fact_sales;"
   Passwort: password

7) Nächste Schritte:
   - Power BI: Power BI Desktop läuft nicht nativ auf macOS; nutze Tableau Public (Mac) oder Power BI Web.
   - Optional: Airflow via Docker Compose (ich kann dir die docker-compose.yml geben).

Dateien wurden in: /mnt/data/autohaus-analytics
