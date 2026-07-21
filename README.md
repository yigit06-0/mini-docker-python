# 🚀 Mini Dockerized Flask & PostgreSQL API

Bu proje, **Python (Flask)** kullanılarak geliştirilmiş ve **PostgreSQL** veritabanı ile entegre çalışacak şekilde **Docker** ortamına taşınmış bir RESTful API servisidir. 

Sistem, veritabanı konteyneri tamamen hazır olmadan uygulamanın çökmesini engelleyen esnek bir bağlantı mantığı (`retry logic`) içerir ve Docker Compose ile tek komutla tüm altyapıyı ayağa kaldırır.

---

## 🛠️ Kullanılan Teknolojiler

* **Python 3.10 / Flask** - REST API mimarisi
* **PostgreSQL 15** - İlişkisel Veritabanı
* **Psycopg2** - Python & PostgreSQL sürücüsü
* **Docker & Docker Compose** - Konteynerleştirme ve orkestrasyon
* **Git & GitHub** - Sürüm kontrol sistemi

---

## 🏗️ Mimari ve Öne Çıkan Özellikler

* **Konteyner Orkestrasyonu:** Application (`web`) ve Database (`db`) servisleri isolated Docker ağında haberleşir.
* **Veri Kalıcılığı (Data Persistence):** PostgreSQL verileri Docker `volume` üzerinde tutulur; konteyner kapansa dahi veriler kaybolmaz.
* **Resilient DB Connection:** `while True` döngüsü ve `try-except` bloğu ile veritabanının açılma sürecinde yaşanabilecek `OperationalError` hataları yönetilir ve güvenli bağlantı sağlanır.

---

## 🚀 Projeyi Çalıştırma

Projeyi kendi bilgisayarınızda çalıştırmak için **Docker Desktop**'ın yüklü ve aktif olması yeterlidir.

### 1. Depoyu Klonlayın
```bash
git clone [https://github.com/yigit06-0/mini-docker-python.git](https://github.com/yigit06-0/mini-docker-python.git)
cd mini-docker-python