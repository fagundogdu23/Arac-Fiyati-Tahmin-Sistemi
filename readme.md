# Araç Fiyatı Tahmin Sistemi

## 1. Projenin Amacı

Bu proje, makine öğrenmesi yöntemleri kullanılarak
araçların özelliklerine göre tahmini satış fiyatlarının
hesaplanması amacıyla geliştirilmiştir.

Sistem, araç verilerini analiz ederek eğitilmiş bir
makine öğrenmesi modeli aracılığıyla fiyat tahmini yapmayı amaçlamaktadır.

## 2. Kullanılan Teknolojiler

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib

## 3. Projenin Dosyaları

- `cars1.csv`: Araç veri seti
- `veriinceleme.py`: Veri inceleme ve analiz işlemleri
- `modelegitim.py`: Makine öğrenmesi modelinin eğitimi
- `arayuz.py`: Kullanıcı arayüzü
- `arac_modeli.pkl`: Eğitilmiş makine öğrenmesi modeli
- `sutunlar.pkl`: Modelin kullandığı sütun bilgileri
- `requirements.txt`: Gerekli Python kütüphaneleri

## 4. Makine Öğrenmesi Süreci

Proje genel olarak şu aşamalardan oluşmaktadır:

1. Veri setinin incelenmesi
2. Verilerin ön işlenmesi
3. Model eğitimi
4. Eğitilmiş modelin kaydedilmesi
5. Kullanıcıdan araç bilgilerinin alınması
6. Araç fiyatının tahmin edilmesi

## 5. Projenin Çalıştırılması

Projenin çalıştırılabilmesi için Python kurulu olmalıdır.

### 5.1 Gerekli Kütüphanelerin Kurulması

Terminalde proje klasörüne girildikten sonra:

```bash
python -m pip install -r requirements.txt
```

### 5.2 Uygulamanın Başlatılması

Gerekli kütüphaneler kurulduktan sonra:

```bash
python -m streamlit run arayuz.py
```

komutu çalıştırılır.

Uygulama tarayıcıda açılır.

### 5.3 Araç Fiyatı Tahmini

Kullanıcı, araç özelliklerini uygulamaya girerek
eğitilmiş makine öğrenmesi modeli üzerinden
tahmini araç fiyatını görüntüleyebilir.

## 6. Projenin Amacı ve Kullanım Alanları

Bu sistem, araç fiyatlarının tahmin edilmesi için
makine öğrenmesi tekniklerinin nasıl uygulanabileceğini
göstermek amacıyla hazırlanmıştır.

Proje eğitim amaçlıdır. Üretilen tahminler gerçek
piyasa satış fiyatını garanti etmez.
