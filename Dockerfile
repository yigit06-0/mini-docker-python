From python:3.10-slim  AS builder
WORKDIR /app 
# Bağımlılıkları yükle
COPY requirements.txt .
# --user parametresi ile paketleri /root/.local klasörüne kuruyoruz
RUN pip install --no-cache-dir --user-r requirements.txt


# 2. AŞAMA: Runner (Çalıştırma / Production)
From python:3.10-slim AS runner
WORKDIR /app
# 1. Aşamadan sadece yüklenen Python paketlerini kopyala
copy --from=builder /root/.local /root/.local
# Uygulama kodlarını kopyala
copy . .
# Yüklenen paketlerin çalısabilmesi için PATH çevre değişkenini güncelle
ENV PATH=/root/.local/bin:$PATH
expose 5000
CMD ["python", "app.py"]