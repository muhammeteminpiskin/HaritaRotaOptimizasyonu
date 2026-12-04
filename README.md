# Harita Rota Optimizasyonu (Karınca Kolonisi Algoritması)

## Öğrenci Bilgileri
- **Ad Soyad:** Muhammet Emin Pişkin
- **Okul Numarası:** 2412721040
- **Senaryo:** Senaryo 0

## Proje Açıklaması
Bu proje, **Senaryo 0** kapsamında bir Sağlık Bakanlığı ekibinin **Isparta il merkezinden** çıkarak kırsaldaki **15 köyde** çocuklara aşı yapıp tekrar il merkezine dönmesi için en kısa rotayı **Karınca Kolonisi Algoritması (ACO)** ile belirler.

Lokasyonların gerçek koordinat ve adres bilgileri **Google Maps Geocoding API**, lokasyonlar arası gerçek karayolu sürüş mesafeleri (`driving distance`) ise **Google Maps Distance Matrix API** kullanılarak alınır. Sonuçlar **Streamlit** arayüzü üzerinden harita ve yakınsama grafiği ile görselleştirilir.

## Proje Klasör Yapısı
```text
HaritaRotaOptimizasyonu/
├── main.py
├── config.py
├── requirements.txt
├── .gitignore
├── README.md
├── HaritaRotaOptimizasyonu.ipynb
├── data/
│   └── coordinates.py
├── core/
│   ├── haversine.py
│   ├── matrix_utils.py
│   └── ant_algorithm.py
└── visual/
    └── plotting.py
```

## Kurulum

1. Depoyu klonlayın:
```bash
git clone https://github.com/muhammeteminpiskin/HaritaRotaOptimizasyonu.git
cd HaritaRotaOptimizasyonu
```

2. Sanal ortam oluşturun ve etkinleştirin:
```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

## Google Maps API Anahtarı Ayarı
Google Cloud Console üzerinden **Geocoding API** ve **Distance Matrix API** servislerini etkinleştirip aldığınız anahtarı aşağıdaki yöntemlerden biriyle ekleyin:

- **Yöntem 1 (`.env`):** Proje kök dizininde `.env` dosyası oluşturun:
```env
GOOGLE_MAPS_API_KEY=API_ANAHTARINIZ
```

- **Yöntem 2 (`.streamlit/secrets.toml`):** `.streamlit/secrets.toml` dosyası oluşturun:
```toml
GOOGLE_MAPS_API_KEY = "API_ANAHTARINIZ"
```

## Çalıştırma
```bash
streamlit run main.py
```

Uygulama açıldıktan sonra sol menüden karınca sayısı, iterasyon sayısı, `alpha`, `beta` ve buharlaşma oranı parametrelerini belirleyip **Algoritmayı Başlat** butonuna tıklayabilirsiniz.
