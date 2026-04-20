import requests
import time

TOKEN = "8555010571:AAGxCHZJBB23220W4Ojxw2anakEklyeu228"
CHAT_ID = "1747145866"
HEDEF_FIYAT = 120  # USD cinsinden alarm fiyatı
API_KEY = "6347fb4fc8ccd5ff0a958a9a01d3c84a"

def gumuz_fiyati_al():
    url = f"https://api.metalpriceapi.com/v1/latest?api_key={API_KEY}&base=XAG&currencies=TRY"
    response = requests.get(url)
    veri = response.json()
    ons_fiyat = veri["rates"]["TRY"]
    gram_fiyat = ons_fiyat / 31.1
    return gram_fiyat


def telegram_gonder(mesaj):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": mesaj})
while True:
    fiyat = gumuz_fiyati_al()
    print(f"Gümüş fiyatı: {fiyat} TL")
    if fiyat <= HEDEF_FIYAT:
        telegram_gonder(f"ALARM! Gümüş fiyatı {fiyat} TL'ye düştü!")
    time.sleep(60)
    