FROM python:3.12-slim

WORKDIR /app
RUN pip install --no-cache-dir gunicorn==23.0.0 \
    && mkdir /data \
    && chown 10001:10001 /data
COPY servidor.py ./
COPY site/ ./site/
RUN chmod -R a+rX /app

ENV VESTULIA_DB=/data/presets.sqlite3
USER 10001:10001
EXPOSE 3000
CMD ["sh", "-c", "exec gunicorn --bind 0.0.0.0:${PORT:-3000} --threads 4 'servidor:create_app()'"]
