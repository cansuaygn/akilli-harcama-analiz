harcamalar = []

aylar = ("Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran",
         "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık")


def menu_goster():
    print("\n1 - Harcama ekle")
    print("2 - Tüm harcamaları listele")
    print("3 - Kategoriye göre filtrele")
    print("4 - Toplam harcama")
    print("5 - En pahalı harcama")
    print("6 - Harcama sil (ID ile)")
    print("7 - Çıkış")


def yeni_id_uret():
    if len(harcamalar) == 0:
        return 1

    son_id = harcamalar[-1]["id"]
    return son_id + 1


def tarih_kontrol(tarih):
    # Beklenen format: YYYY-AA-GG  (ör: 2025-01-05)
    if len(tarih) != 10:
        return False

    if tarih[4] != "-" or tarih[7] != "-":
        return False

    yil = tarih[0:4]
    ay = tarih[5:7]
    gun = tarih[8:10]

    if not (yil.isdigit() and ay.isdigit() and gun.isdigit()):
        return False

    ay_sayi = int(ay)
    gun_sayi = int(gun)

    if ay_sayi < 1 or ay_sayi > 12:
        return False

    if gun_sayi < 1 or gun_sayi > 31:
        return False

    return True


def harcama_ekle():
    aciklama = input("Açıklama: ").strip()

    kategori = input("Kategori: ").strip().lower()

    tutar_yazi = input("Tutar: ").strip().replace(",", ".")
    try:
        tutar = float(tutar_yazi)
    except ValueError:
        print("Hata: tutar sayı olmalı.")
        return

    ay = input("Ay (Ocak, Şubat...): ").strip().capitalize()
    if ay not in aylar:
        print("Hata: ay yanlış girildi.")
        return

    tarih = input("Tarih (YYYY-AA-GG): ").strip()
    if tarih_kontrol(tarih) == False:
        print("Hata: tarih formatı yanlış.")
        return

    harcama = {
        "id": yeni_id_uret(),
        "kategori": kategori,
        "tutar": tutar,
        "aciklama": aciklama,
        "ay": ay,
        "tarih": tarih
    }

    harcamalar.append(harcama)
    print("Harcama eklendi.")


def harcamalari_listele():
    if len(harcamalar) == 0:
        print("Henüz harcama yok.")
        return

    print("\n--- Tüm Harcamalar ---")

    for i in range(len(harcamalar)):
        h = harcamalar[i]

        # slicing örneği: açıklamayı kısaltma
        aciklama_kisa = h["aciklama"]
        if len(aciklama_kisa) > 20:
            aciklama_kisa = aciklama_kisa[0:20] + "..."

        print(
            f"{i+1}) ID:{h['id']} | {h['kategori']} | {h['tutar']} TL | "
            f"{aciklama_kisa} | {h['ay']} | {h['tarih']}"
        )


def kategoriye_gore_filtrele():
    if len(harcamalar) == 0:
        print("Henüz harcama yok.")
        return

    secim = input("Kategori gir: ").strip().lower()

    filtreli = [h for h in harcamalar if h["kategori"] == secim]

    if len(filtreli) == 0:
        print("Bu kategoride harcama bulunamadı.")
        return

    print(f"\n--- {secim} kategorisi ---")
    for h in filtreli:
        print(f"ID:{h['id']} | {h['tutar']} TL | {h['aciklama']} | {h['tarih']}")


def toplam_harcama():
    if len(harcamalar) == 0:
        print("Henüz harcama yok.")
        return

    toplam = 0.0
    for h in harcamalar:
        toplam = toplam + h["tutar"]

    print(f"Toplam harcama: {toplam:.2f} TL")


def en_pahali_harcama():
    if len(harcamalar) == 0:
        print("Henüz harcama yok.")
        return

    en_pahali = harcamalar[0]
    for h in harcamalar:
        if h["tutar"] > en_pahali["tutar"]:
            en_pahali = h

    # slicing örneği: tarihten yıl alma
    yil = en_pahali["tarih"][0:4]

    print("\n--- En Pahalı Harcama ---")
    print(f"ID: {en_pahali['id']}")
    print(f"Kategori: {en_pahali['kategori']}")
    print(f"Tutar: {en_pahali['tutar']} TL")
    print(f"Açıklama: {en_pahali['aciklama']}")
    print(f"Ay: {en_pahali['ay']}")
    print(f"Tarih: {en_pahali['tarih']} (Yıl: {yil})")


def harcama_sil():
    if len(harcamalar) == 0:
        print("Henüz harcama yok.")
        return

    id_yazi = input("Silmek istediğin harcama ID: ").strip()
    try:
        silinecek_id = int(id_yazi)
    except ValueError:
        print("Hata: ID sayı olmalı.")
        return

    bulundu = False

    for i in range(len(harcamalar)):
        if harcamalar[i]["id"] == silinecek_id:
            del harcamalar[i]
            bulundu = True
            print("Harcama silindi.")
            break

    if bulundu == False:
        print("Bu ID ile harcama bulunamadı.")


# ANA PROGRAM
while True:
    menu_goster()
    secim = input("Seçim: ").strip()

    if secim == "1":
        harcama_ekle()

    elif secim == "2":
        harcamalari_listele()

    elif secim == "3":
        kategoriye_gore_filtrele()

    elif secim == "4":
        toplam_harcama()

    elif secim == "5":
        en_pahali_harcama()

    elif secim == "6":
        harcama_sil()

    elif secim == "7":
        print("Çıkış yapıldı.")
        break

    else:
        print("Hatalı seçim.")
        continue
