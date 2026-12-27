# Stage 1: Builder
FROM python:3.12-slim AS builder

WORKDIR /install

COPY app/requirements.txt .

RUN pip install --no-cache-dir --prefix=/install/deps -r requirements.txt

# Stage 2: Production
FROM python:3.12-slim

RUN useradd --create-home appuser

WORKDIR /home/appuser

COPY --from=builder /install/deps /usr/local

COPY app/ .

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
