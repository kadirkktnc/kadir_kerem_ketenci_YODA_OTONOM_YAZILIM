import random
flag = 1
while flag :
    sayi = random.randint(1,100)
    print("1 ile 100 arasında bir sayı seçtik. Tahmin edebilir misin?\n")

    for i in range(10) :

        while True:
            
            girdi = input("Tahmininizi giriniz:")

            try :
                tahmin = int(girdi)

                if (tahmin < 1) or (tahmin>100) :
                    print("Girdiğiniz değer en az 1, en çok 100 olmalı!")
                else :
                    break
            except :
                print("Lütfen sayı giriniz!")

        if tahmin == sayi :
            print(f"Tebrikler! {i+1}.tahminde bildiniz!")
            
            while True:
                oyun_girdisi = input("Bir daha oynamak ister misiniz? [Y/N]: ").strip().upper()
                if oyun_girdisi in ("Y", "N", "YES", "NO"):
                    break
                print("Lütfen geçerli bir cevap girin!")

            if oyun_girdisi in ("N", "NO") :
                print("Oyun sonlandırılıyor!")
                flag = 0
                break
            if oyun_girdisi in ("Y", "YES") :
                print("\n")
                break 
        elif tahmin > sayi :
            print("Tuttuğumuz sayı tahmininizden daha küçük\n")
        elif tahmin < sayi :
            print("Tuttuğumuz sayı tahmininizden daha büyük\n")
    