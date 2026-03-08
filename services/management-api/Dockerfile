FROM python:3.11-slim

WORKDIR /app

COPY services/management-api/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY services/management-api/server.py /app/server.py

CMD ["python", "/app/server.py"]
