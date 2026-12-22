import pandas as pd # tabloyu okumak icin
import joblib # modeli dosya olarak kaydetmek icin
from sklearn.model_selection import train_test_split # veriyi bolmek icin
from sklearn.linear_model import LinearRegression # 1. model: lineer regresyon
from sklearn.neighbors import KNeighborsRegressor # 2. model: knn
from sklearn.ensemble import RandomForestRegressor # 3. model: random forest
from sklearn.metrics import r2_score, mean_absolute_error # basari olcmek icin

veri = pd.read_csv("cars1.csv") # veri setini okuduk

# sadece kullanacagimiz sutunlari seciyoruz
veri = veri[["marka", "seri", "yil", "kilometre", "yakit_tipi", "vites_tipi", "fiyat"]]
veri = veri.dropna() # bos hucreleri attik

# giris bilgileri (X) ve fiyat (y)
X = veri[["marka", "seri", "yil", "kilometre", "yakit_tipi", "vites_tipi"]]
y = veri["fiyat"]

# yazilari 0 ve 1 sayilarina ceviriyoruz
X = pd.get_dummies(X)

# %80 egitim, %20 test diye bolduk
X_egitim, X_test, y_egitim, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# --- 1. MODEL: LINEAR REGRESSION ---
print("1. Linear Regression egitiliyor...")
model1 = LinearRegression() # modeli olusturduk
model1.fit(X_egitim, y_egitim) # egitim verisiyle egittik
tahmin1 = model1.predict(X_test) # test verisini tahmin ettirdik
print("Linear Regression R2 skoru:", r2_score(y_test, tahmin1)) # basari puani (1'e yakin iyi)
print("Linear Regression ortalama hata (TL):", mean_absolute_error(y_test, tahmin1)) # kac TL sasti
print("---------------------------------")

# --- 2. MODEL: KNN ---
print("2. KNN egitiliyor...")
model2 = KNeighborsRegressor(n_neighbors=5) # en yakin 5 araca bakarak tahmin etsin
model2.fit(X_egitim, y_egitim) # egittik
tahmin2 = model2.predict(X_test) # tahmin ettirdik
print("KNN R2 skoru:", r2_score(y_test, tahmin2))
print("KNN ortalama hata (TL):", mean_absolute_error(y_test, tahmin2))
print("---------------------------------")

# --- 3. MODEL: RANDOM FOREST ---
print("3. Random Forest egitiliyor (biraz surebilir)...")
model3 = RandomForestRegressor(n_estimators=30, max_depth=20, random_state=42) # 30 agacli orman
model3.fit(X_egitim, y_egitim) # egittik
tahmin3 = model3.predict(X_test) # tahmin ettirdik
print("Random Forest R2 skoru:", r2_score(y_test, tahmin3))
print("Random Forest ortalama hata (TL):", mean_absolute_error(y_test, tahmin3))
# en iyi sonucu Random Forest verdigi icin onu kaydediyoruz
joblib.dump(model3, "arac_modeli.pkl") # egitilmis modeli kaydettik
joblib.dump(X.columns.tolist(), "sutunlar.pkl") # 355 sutun ismini kaydettik
print("Model ve sutunlar kaydedildi.") # islem bitti mesaji