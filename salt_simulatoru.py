import hashlib
import os
import json
from datetime import datetime

OGRENCI_NO_SON_IKI_HANE = 21
SALT_UZUNLUGU = (OGRENCI_NO_SON_IKI_HANE % 16) + 16


def salt_uret(uzunluk):
    rastgele_baytlar = os.urandom(uzunluk)
    return rastgele_baytlar.hex()


def hash_hesapla(parola, salt_hex):
    birlesik_veri = (parola + salt_hex).encode("utf-8")
    sha256_nesnesi = hashlib.sha256(birlesik_veri)
    return sha256_nesnesi.hexdigest()


def parola_dogrula(girilen_parola, kayitli_salt, kayitli_hash):
    hesaplanan_hash = hash_hesapla(girilen_parola, kayitli_salt)
    return hesaplanan_hash == kayitli_hash


def analiz_ve_rapor_olustur(parola):
    salt_1 = salt_uret(SALT_UZUNLUGU)
    hash_1 = hash_hesapla(parola, salt_1)

    salt_2 = salt_uret(SALT_UZUNLUGU)
    hash_2 = hash_hesapla(parola, salt_2)

    dogrulama_basarili = parola_dogrula(parola, salt_1, hash_1)
    dogrulama_hatali = parola_dogrula(parola + "1", salt_1, hash_1)

    bulgular = []

    if len(parola) < 8:
        bulgular.append({
            "bulgu_adi": "Zayif Parola Uzunlugu",
            "detay": "Parola 8 karakterden kisa oldugu icin kaba kuvvet saldirilarina aciktir.",
            "severity": "High",
            "oneri": "Parola uzunlugunu en az 12 karakter yapin ve buyuk/kucuk harf ile rakam ekleyin."
        })
    else:
        bulgular.append({
            "bulgu_adi": "Yeterli Parola Uzunlugu",
            "detay": "Parola uzunlugu temel guvenlik esigini karsiliyor.",
            "severity": "Low",
            "oneri": "Mevcut parola politikasini koruyun."
        })

    if hash_1 != hash_2 and salt_1 != salt_2:
        bulgular.append({
            "bulgu_adi": "Dinamik Tuzlama (Salting) Basarili",
            "detay": "Ayni parola icin iki farkli calistirmada benzersiz salt ve SHA256 ozetleri uretildi.",
            "severity": "Low",
            "oneri": "Gokkusagi tablosu (Rainbow Table) saldirilarina karsi her kullanici icin benzersiz salt uretmeye devam edin."
        })
    else:
        bulgular.append({
            "bulgu_adi": "Statik veya Tekrarlayan Salt Riski",
            "detay": "Ayni salt degeri tekrar kullanildi.",
            "severity": "Critical",
            "oneri": "Kriptografik olarak guvenli rastgele sayi ureticisi (os.urandom) kullanin."
        })

    rapor = {
        "proje": "Salt (Tuzlama) Simulatoru",
        "zaman_damgasi": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "parametre_salt_byte": SALT_UZUNLUGU,
        "islem_kayitlari": {
            "calistirma_1": {
                "uretilen_salt": salt_1,
                "uretilen_sha256_hash": hash_1
            },
            "calistirma_2": {
                "uretilen_salt": salt_2,
                "uretilen_sha256_hash": hash_2
            },
            "dogrulama_dogru_parola_sonucu": dogrulama_basarili,
            "dogrulama_yanlis_parola_sonucu": dogrulama_hatali
        },
        "bulgular": bulgular
    }

    with open("salt_rapor.json", "w", encoding="utf-8") as dosya:
        json.dump(rapor, dosya, indent=4, ensure_ascii=False)


def main():
    ornek_parola = input("Test edilecek parolayi girin: ")
    analiz_ve_rapor_olustur(ornek_parola)


if __name__ == "__main__":
    main()

