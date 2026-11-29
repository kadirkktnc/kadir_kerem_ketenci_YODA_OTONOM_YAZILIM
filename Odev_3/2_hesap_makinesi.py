gecmis_listesi = []
def gecmis_kayit(a, b, operator, sonuc) :
    gecmis_girdisi = [a, b, operator, sonuc]
    gecmis_listesi.append(gecmis_girdisi)

def toplama(a, b) :
    if a+b == int(a+b) :
        print(int(a + b))
        gecmis_kayit(a, b, "+", int(a+b))
    else :
        print(f"{a + b:.2f}")
        gecmis_kayit(a, b, "+", a+b)
    
    return a + b

def cikarma(a, b) :
    if a-b == int(a-b) :
        print(int(a - b))
        gecmis_kayit(a, b, "-", int(a-b))
    else :
        print(f"{a-b:.2f}")
        gecmis_kayit(a, b, "-", a-b)
    
    return a - b

def carpma(a, b) :
    if a*b == int(a*b) :
        print(int(a*b))
        gecmis_kayit(a, b, "*", int(a*b))
    else:
        print(f"{a*b:.2f}")
        gecmis_kayit(a, b, "*", a*b)
        
    return a*b

def bolme(a, b) :
    if b == 0 :
        print("\n0 bölen durumunda bulunamaz")
        while True: 
            print("İşlem iptali için 1,")
            print("Böleni değiştirmek için 2 giriniz")
            bolme_tercih = input("Tercihiniz: ").strip(" ")

            if bolme_tercih not in ["1","2"] :
                print("Lütfen geçerli bir tercih giriniz!\n")
            elif bolme_tercih == "1" :
                break
            elif bolme_tercih == "2" :
                yeni_bolen = input("Yeni bölen değerini giriniz: ").strip(" ")
                if yeni_bolen == "0" :
                    print("Gerçekten mi :|\n")
                else :
                    print(a/b)
                    return(a/b)
    else :
        if a/b == int(a/b) :
            print(int(a/b))
            gecmis_kayit(a, b, "/", int(a/b))
        else :
            print(f"{a/b:.2f}")
            gecmis_kayit(a, b, "/", a/b)
        
        return a/b

def gecmis_yazdir(gecmis_listesi) :
    i=0
    print("\n==GEÇMİŞ İŞLEMLER==")
    for a, b, operator, sonuc in gecmis_listesi :
        i+=1
        print(f"{i}. {a} {operator} {b} = {sonuc:.2f}")

flag=1
while flag :
    while True:
        liste = input("\n2 sayı girin: ").split(sep=None, maxsplit=2)

        if len(liste) != 2 :
            print("Lütfen yalnızca 2 sayı giriniz\n")
        else :
            break

    print("\nToplama için 1,")
    print("Çıkarma için 2,")
    print("Çarpma için 3,")
    print("Bölme için 4,")
    print("Geçmişi görünütülemek için 5 giriniz")

    while True: 
        islem = input("İşlem tercihiniz: ")

        if islem not in ["1","2","3","4", "5"] :
            print("\nLütfen geçerli bir işlem giriniz!")
        else :
            islem = int(islem)
            break

    ##TOPLAMA
    if islem == 1 :
        sonuc = toplama(float(liste[0]), float(liste[1]))

    ##ÇIKARMA
    if islem == 2:
        sonuc = cikarma(float(liste[0]), float(liste[1]))

    ##ÇARPMA
    if islem == 3 :
        sonuc = carpma(float(liste[0]), float(liste[1]))

    ##BÖLME
    if islem == 4 :
        sonuc = bolme(float(liste[0]), float(liste[1]))

    if islem == 5 :
        gecmis_yazdir(gecmis_listesi)
    
    while True: 
        print("\nHesap makinesini kapatmak için 0,")
        print("İşlemleri sürdürmek için 1,")
        print("Geçmişi görünütülemek için 2 giriniz")
        islem = input("İşlem tercihiniz: ")

        if islem not in ["0","1","2"] :
            print("\nLütfen geçerli bir işlem giriniz!")
        elif islem == "0" :
            print("Hesap makinesi sonlandırılıyor")
            flag = 0
            break
        elif islem == "1" :
            break
        elif islem == "2" :
            gecmis_yazdir(gecmis_listesi)
    