ARG SUPERSET_VERSION=6.1.0
FROM apache/superset:${SUPERSET_VERSION}-py311

# The official image ships without database drivers. psycopg2 covers both Superset's own
# metadata DB (in the `postgres` container) and the business DB it charts.
USER root
RUN uv pip install --python /app/.venv/bin/python --no-cache psycopg2-binary
USER superset
