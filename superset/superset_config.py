# Mounted into the container at /app/pythonpath/superset_config.py, which Superset loads on
# startup. Edits apply on `docker compose restart superset` (no rebuild needed).
import os

# Signs session cookies and encrypts the database passwords Superset stores. Changing it
# later makes saved database connections unreadable, so set it once.
SECRET_KEY = os.environ["SUPERSET_SECRET_KEY"]

# Superset's own metadata (dashboards, charts, users) lives in a `superset` database on the
# same Postgres server as Airflow's metadata; superset-init creates it.
SQLALCHEMY_DATABASE_URI = os.environ["SUPERSET_DATABASE_URI"]

# No Redis/Celery for now: in-process caching, no async queries or scheduled reports.
CACHE_CONFIG = {"CACHE_TYPE": "SimpleCache", "CACHE_DEFAULT_TIMEOUT": 300}
DATA_CACHE_CONFIG = CACHE_CONFIG
