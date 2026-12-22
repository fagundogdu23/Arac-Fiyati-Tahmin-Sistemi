import streamlit as st # web arayuzu yapmak icin
import pandas as pd # tablo islemleri icin
import joblib # kaydettigimiz modeli geri yuklemek icin

# kaydettigimiz modeli ve 355 sutun listesini okuyoruz
model = joblib.load("arac_modeli.pkl")
sutunlar = joblib.load("sutunlar.pkl")

# acilir menulerdeki secenekleri almak icin csv dosyasini okuyoruz
veri = pd.read_csv("cars1.csv")
veri = veri[["marka", "seri", "yil", "kilometre", "yakit_tipi", "vites_tipi"]].dropna()

# sayfa basligi ve kisa aciklama
st.title("Arac Fiyati Tahmin Sistemi")
st.write("Aracin ozelliklerini secip butona basin, tahmini fiyati gorun.")

# 1. Marka secimi (alfabetik siralayarak getiriyoruz)
markalar = sorted(veri["marka"].unique())
marka = st.selectbox("Marka", markalar)

# 2. Seri secimi (sadece secilen markaya ait serileri filtreliyoruz)
markaya_gore = veri[veri["marka"] == marka]
seriler = sorted(markaya_gore["seri"].unique())
seri = st.selectbox("Seri / Model", seriler)

# 3. Yil ve Kilometre girisi (kullanici sayi yazsin diye number_input)
yil = st.number_input("Model Yili", min_value=1990, max_value=2026, value=2018)
kilometre = st.number_input("Kilometre", min_value=0, max_value=1000000, value=100000, step=5000)

# 4. Yakit ve Vites secimi
yakitlar = sorted(veri["yakit_tipi"].unique())
yakit = st.selectbox("Yakit Tipi", yakitlar)

vitesler = sorted(veri["vites_tipi"].unique())
vites = st.selectbox("Vites Tipi", vitesler)

# butona basildiginda calisacak kisim
if st.button("Fiyat Tahmin Et"):
    # kullanicinin sectigi bilgileri tek satirlik tabloya ceviriyoruz
    girdi = pd.DataFrame({
        "marka": [marka],
        "seri": [seri],
        "yil": [yil],
        "kilometre": [kilometre],
        "yakit_tipi": [yakit],
        "vites_tipi": [vites]
    })

    # yazilari 0 ve 1'e ceviriyoruz
    girdi = pd.get_dummies(girdi)

    # eksik kalan sutunlari 0 yaparak 355 sutuna tamamliyoruz
    girdi = girdi.reindex(columns=sutunlar, fill_value=0)

    # modelden tahmini aliyoruz ([0] ilk ve tek sonucu almak icin)
    tahmin = model.predict(girdi)[0]

    # fiyati tam sayi yapip binlik ayiracla (nokta ile) ekrana basiyoruz
    fiyat_yazisi = f"{int(tahmin):,}".replace(",", ".")
    st.success(f"Tahmini Arac Fiyati: {fiyat_yazisi} TL")