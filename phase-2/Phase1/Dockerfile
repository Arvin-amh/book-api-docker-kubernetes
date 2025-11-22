FROM python:3.11-slim

LABEL org.opencontainers.image.title="Library Management API" \
      org.opencontainers.image.description="FastAPI service for managing books with MySQL backend" \
      org.opencontainers.image.version="1.0.0" \
      org.opencontainers.image.authors="Arvin Amirhosseini" \
      org.opencontainers.image.licenses="MIT"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN addgroup --system app && adduser --system --ingroup app app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

USER app

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]