FROM python:3.11-slim

WORKDIR /app

COPY services/dashboard/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY services/dashboard/server.py /app/server.py
COPY services/dashboard/static /app/static

CMD ["python", "/app/server.py"]
