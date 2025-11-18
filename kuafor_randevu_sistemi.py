import json
import os


def veri_yukle(dosya_adi):
    if os.path.exists(dosya_adi):
        with open(dosya_adi, "r") as f:
            return json.load(f)
    return []

def veri_kaydet(dosya_adi, randevular):
    with open(dosya_adi, "w") as f:
        json.dump(randevular, f, indent=4)

def menu():
    print("=== Kuaför Randevu Sistemi ===")
    print("1. Randevu Oluştur")
    print("2. Randevuları Görüntüle")
    print("3. Randevu İptal Et")
    print("4. Çıkış")

def randevu_olustur(randevular):
    isim = input("Müşteri adı: ")
    tarih = input("Tarih (örnek: 19.11.2025): ")
    saat = input("Saat (örnek: 15:30): ")

    randevu = {"isim": isim, "tarih": tarih, "saat": saat}
    randevular.append(randevu)
    print(f" {isim} için {tarih} {saat} tarihinde randevu oluşturuldu.")

def randevulari_listele(randevular):
    if len(randevular) == 0:
        print(" Henüz hiç randevu yok.")
    else:
        print(" Mevcut Randevular:")
        for i, r in enumerate(randevular, start=1):
            print(f"{i}. {r['isim']} - {r['tarih']} {r['saat']}")

def randevu_iptal_et(randevular):
    if len(randevular) == 0:
        print(" İptal edilecek randevu yok.")
        return

    print(" Randevular:")
    for i, r in enumerate(randevular, start=1):
        print(f"{i}. {r['isim']} - {r['tarih']} {r['saat']}")

    try:
        secim = int(input("İptal etmek istediğiniz randevunun numarasını girin: "))
        if 1 <= secim <= len(randevular):
            silinen = randevular.pop(secim - 1)
            print(f" {silinen['isim']} adlı müşterinin randevusu silindi.")
        else:
            print(" Geçersiz numara.")
    except ValueError:
        print(" Lütfen bir sayı girin.")

# --- Ana program ---
dosya = "randevular.json"
randevular = veri_yukle(dosya)

while True:
    menu()
    secim = input("Seçiminiz: ")

    if secim == "1":
        randevu_olustur(randevular)
    elif secim == "2":
        randevulari_listele(randevular)
    elif secim == "3":
        randevu_iptal_et(randevular)
    elif secim == "4":
        veri_kaydet(dosya, randevular)
        print("Programdan çıkılıyor...")
        break
    else:
        print("⚠ Hatalı seçim, tekrar deneyin.")

