import pandas as pd  # Tablo ve CSV işlemlerini yapan pandas kütüphanesini çağırıyoruz (kısaca 'pd' adını verdik)

df = pd.read_csv("cars1.csv")  # cars1.csv dosyasını okuyup 'df' adını verdiğimiz tabloya yüklüyoruz

print("Satır ve sütun sayısı:")  # Ekrana başlık yazdırır
print(df.shape)  # Tabloda toplam kaç satır (araç ilanı) ve kaç sütun (özellik) olduğunu gösterir

print("\nSütun isimleri:")  # Başındaki \n işareti ekranda bir satır boşluk bırakır
print(df.columns.tolist())  # Tablodaki tüm sütun başlıklarını liste halinde yazdırır

print("\nİlk 5 araç:")
print(df.head())  # Tablonun en başındaki ilk 5 satırı göstererek verinin yapısına bakmamızı sağlar

print("\nEksik (boş) veri sayıları:")
print(df.isnull().sum())  # Her sütunda kaç tane boş hücre olduğunu tek tek sayıp gösterir

print("\nVeri tipleri:")
print(df.dtypes)  # Her sütundaki bilginin sayı mı yoksa yazı mı olduğunu gösterir