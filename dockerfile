# ---- Base image ----
FROM python:3.10-slim

# ---- Sistem bağımlılıkları (OpenCV için gerekli) ----
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
 && rm -rf /var/lib/apt/lists/*

# ---- Çalışma dizini ----
WORKDIR /app

# ---- Gereksinimler ----
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip \
 && pip install --no-cache-dir -r /app/requirements.txt

# ---- Proje kaynaklarını kopyala ----
COPY src /app/src

# ---- Python ortam değişkenleri ----
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app/src

# ---- Port aç ----
EXPOSE 7001

# ---- FastAPI servis başlat ----
CMD ["uvicorn", "src.app.app:app", "--host", "0.0.0.0", "--port", "7001"]
