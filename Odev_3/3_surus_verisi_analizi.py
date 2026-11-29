def toplam_olcum_sayisi_fxn(tablo) :

    olcum_sayisi = 0
    for i in tablo :
        olcum_sayisi+=1

    print(f"Ölçüm sayısı: {olcum_sayisi}")
    return olcum_sayisi
    
def ortalama_hiz_fxn(tablo) :

    hiz_toplam=0
    olcum_sayisi = toplam_olcum_sayisi_fxn(tablo)
    for i in tablo :
        hiz_toplam += float(i[1].strip("\n"))
    ortalama_hiz = hiz_toplam / olcum_sayisi

    print(f"Aracın ortalama hızı: {ortalama_hiz:.2f} km/h")
    return ortalama_hiz

def max_hiz_fxn(tablo) :

    max_hiz = ["0"]
    hiz_tmp = 0

    for sn, hiz in tablo :
        if float(hiz.strip("\n")) > hiz_tmp :
            hiz_tmp = float(hiz.strip("\n"))
            max_hiz[0] = [sn, hiz.strip("\n")]

    print(f"Aracın maksimum hızı: {max_hiz[0][1]} km/h\nAracın maksimum hıza ulaştığı saniye: {max_hiz[0][0]}")
    max_hiz_hiz = max_hiz[0][1]
    max_hiz_sn = max_hiz[0][0]

    return max_hiz_sn, max_hiz_hiz

def aracin_durdugu_sure_fxn(tablo) :

    aracin_durdugu_sure = 0
    for sn, hiz in tablo :
        if float(hiz.strip("\n")) == 0 :
            aracin_durdugu_sure += 1

    print(f"Aracın durduğu süre: {aracin_durdugu_sure} sn")
    return aracin_durdugu_sure

def hiz_limit_asimi_fxn(tablo) :

    limitin_asildigi_olcumler = 0
    hiz_limiti = 30.0
    for sn, hiz in tablo :
        if float(hiz.strip("\n")) > hiz_limiti :
            limitin_asildigi_olcumler += 1

    print(f"30 km/h hız sınırının aşıldığı ölçümlerin sayısı: {limitin_asildigi_olcumler}")
    return limitin_asildigi_olcumler

def kat_edilen_mesafe_fxn(tablo) :

    toplam_mesafe = 0.0

    for sn, hiz in tablo :
        hiz_ms = float(hiz.strip("\n"))
        toplam_mesafe += hiz_ms

    print(f"Katedilen toplam mesafe: {toplam_mesafe:.2f} metre")
    return toplam_mesafe

def main():
    tablo = []

    with open("surus_verisi.csv", "r") as dosya :
        header = next(dosya) ## Satır isimlerini tabloya dahil etmiyoruz
        for i in dosya :
            tablo_girdisi = i.split(",")
            tablo.append(tablo_girdisi)

    #i=0
    #for sn, hiz in tablo :
    #    i+=1
    #    if i == 16 :
    #        print(repr(hiz))
    ## Boş hız bloklarında ne olduğunu bulmak için repr çevirdim
    ## \n olduğunu gördüm. Şimdi buna dayanarak boş verilerin olduğu satırları içermeyen "temiz bir tablo" oluşturucam

    temiz_tablo = []
    eksik_olcum_sayisi = 0

    for sn, hiz in tablo :
        if hiz == "\n" :
            eksik_olcum_sayisi += 1
            continue
        else :
            tablo_girdisi = [sn, hiz]
            temiz_tablo.append(tablo_girdisi)

    print(f"Eksik ölçüm sayısı: {eksik_olcum_sayisi}")
    toplam_olcum = toplam_olcum_sayisi_fxn(temiz_tablo)
    ortalama_hiz = ortalama_hiz_fxn(temiz_tablo)
    max_hiz_sn, max_hiz_hiz = max_hiz_fxn(temiz_tablo)
    aracin_durdugu_sure = aracin_durdugu_sure_fxn(temiz_tablo)
    hiz_limit_asimi = hiz_limit_asimi_fxn(temiz_tablo)
    kat_edilen_mesafe = kat_edilen_mesafe_fxn(temiz_tablo)

    with open("sonuc.txt", "w") as sonuc :
        sonuc.write(f"Eksik ölçüm sayısı: {eksik_olcum_sayisi}\n")
        sonuc.write(f"Toplam ölçüm sayısı: {toplam_olcum}\n")
        sonuc.write(f"Aracın ortalama hızı: {ortalama_hiz:.2f} km/h\n")
        sonuc.write(f"Aracın maksimum hızı: {max_hiz_hiz} km/h\n")
        sonuc.write(f"Aracın maksimum hıza ulaştığı saniye: {max_hiz_sn}\n")
        sonuc.write(f"Aracın durduğu süre: {aracin_durdugu_sure} sn\n")
        sonuc.write(f"30 km/h hız sınırının aşıldığı ölçümlerin sayısı: {hiz_limit_asimi}")
        sonuc.write(f"Katedilen toplam mesafe: {kat_edilen_mesafe:.2f} metre")
    

main()
