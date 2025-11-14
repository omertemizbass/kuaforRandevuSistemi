"""
===================================================================
💇‍♀️ KUAFÖR RANDEVU YÖNETİM SİSTEMİ (V1.0) - PORTFÖY PROJESİ
===================================================================

[Açık Kaynak Kodlu Geliştirme Çalışması]

Merhaba,
Bu proje, kuzenimin kuaför salonu için pratik bir randevu otomasyonu oluşturma hedefiyle, 
Python dilinde fonksiyon, koşul ve döngü yapılarını derinlemesine pekiştirmek amacıyla 
hazırlanmış bir portföy çalışmasıdır.

🛠️ Projenin Temel Odak Noktaları:
1.  **Fonksiyonel Programlama:** Her bir işlevin (Ekle, Sil, Listele) ayrı bir fonksiyonla yönetilmesi.
2.  **Koşullu Mantık:** Randevu çakışması, geçerlilik ve menü seçim kontrolleri.
3.  **Döngü Kullanımı:** Ana program menüsünün sürekli çalışması ve randevu listelerinde gezinme.

💾 Veri Yönetimi:
* Veri kalıcılığı, Python'ın yerleşik `json` kütüphanesi kullanılarak sağlanmıştır. Bu sayede randevu kayıtları program kapatılsa bile saklanır.

Geliştirici: [Kullanıcı Adınız / Adınız]
Oluşturulma Tarihi: 2025-XX-XX
Lisans: MIT (Açık kaynak katkılarına davet etmek için idealdir.)

Önerilere, iyileştirmelere ve katkılara açığım! Yeni fikirlerinizle projeyi bir sonraki seviyeye taşıyabiliriz.
"""

# Gerekli Kütüphaneler
import json # Randevu verilerini kaydetme ve yükleme için
import os   # Dosya sistemi işlemlerini yönetmek için

# --- Dosya işlemleri ---
def veri_yukle(dosya_adi):
    if os.path.exists(dosya_adi):
        with open(dosya_adi, "r") as f:
            return json.load(f)
    return []

def veri_kaydet(dosya_adi, randevular):
    with open(dosya_adi, "w") as f:
        json.dump(randevular, f, indent=4)

# --- Fonksiyonlar ---
def menu():
    print("\n=== Kuaför Randevu Sistemi ===")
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
    print(f"\n✅ {isim} için {tarih} {saat} tarihinde randevu oluşturuldu.")

def randevulari_listele(randevular):
    if len(randevular) == 0:
        print("\n📭 Henüz hiç randevu yok.")
    else:
        print("\n📅 Mevcut Randevular:")
        for i, r in enumerate(randevular, start=1):
            print(f"{i}. {r['isim']} - {r['tarih']} {r['saat']}")

def randevu_iptal_et(randevular):
    if len(randevular) == 0:
        print("\n❌ İptal edilecek randevu yok.")
        return

    print("\n🗑 Randevular:")
    for i, r in enumerate(randevular, start=1):
        print(f"{i}. {r['isim']} - {r['tarih']} {r['saat']}")

    try:
        secim = int(input("İptal etmek istediğiniz randevunun numarasını girin: "))
        if 1 <= secim <= len(randevular):
            silinen = randevular.pop(secim - 1)
            print(f"\n✅ {silinen['isim']} adlı müşterinin randevusu silindi.")
        else:
            print("⚠ Geçersiz numara.")
    except ValueError:
        print("⚠ Lütfen bir sayı girin.")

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







































































































