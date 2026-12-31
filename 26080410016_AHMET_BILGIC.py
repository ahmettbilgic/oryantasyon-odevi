def soru_sor(soru, dogru_cevap):
    cevap = input(soru + " ").strip().lower()
    if cevap == dogru_cevap:
        print("Doğru!")
        return 10
    else:
        print("Yanlış. Doğru cevap:", dogru_cevap)
        return 0


def sonuc_yaz(puan):
    if puan >= 70:
        print("Tebrikler!")
    elif puan >= 40:
        print("İyi, ama biraz daha çalışabilirsin.")
    else:
        print("Biraz daha çalışmalısın.")


def oyun_oyna():
    puan = 0
    puan += soru_sor("1. İnternet ve www'ye bilgisayarlar birbirine ağ üzerinden bağlanabilir mi? (e/h)", "e")
    puan += soru_sor("2. HTTP protokolü web sayfalarının aktarımında kullanılır mı? (e/h)", "e")
    puan += soru_sor("3. RAM kalıcı bellek midir? (e/h)", "h")
    puan += soru_sor("4. Klavye bir giriş birimi midir? (e/h)", "e")
    puan += soru_sor("5. Windows açık kaynak bir işletim sistemidir? (e/h)", "h")
    puan += soru_sor("6. Linux'ta dosyaları listelemek için 'ls' komutu kullanılır mı? (e/h)", "e")
    puan += soru_sor("7. SQL veritabanı sorgulama dilidir? (e/h)", "e")
    puan += soru_sor("8. Veri madenciliği büyük veri içinde gizli örüntü aramaktır? (e/h)", "e")
    puan += soru_sor("9. GitHub bir sürüm kontrol sistemi olan Git'i barındıran bir platformdur? (e/h)", "e")
    puan += soru_sor("10. Açık kaynak yazılımların kaynak kodu herkese kapalıdır? (e/h)", "h")
    print("Puanınız:", puan)
    return puan


while True:
    ad = input("Adınız nedir? ")
    print("Hoş geldin", ad)
    puan = oyun_oyna()
    sonuc_yaz(puan)

    tekrar = input("Tekrar oynamak ister misin? (e/h) ").strip().lower()
    if tekrar != "e":
        print("Görüşmek üzere!")
        break