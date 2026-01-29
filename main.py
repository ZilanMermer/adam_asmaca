import random
# random kütüphanesini içe aktarıyoruz
# Bu kütüphane rastgele seçim yapmamızı sağlar

kelimeler = ["python", "bilgisayar", "programlama", "oyun", "terminal"]
# Oyunda kullanılacak kelimeleri bir liste içinde tutuyoruz

kelime = random.choice(kelimeler)
# Liste içinden rastgele bir kelime seçiyoruz

tahmin_edilen = ["_"] * len(kelime)
# Seçilen kelimenin harf sayısı kadar "_" oluşturuyoruz
# Örneğin kelime 5 harfliyse: ["_", "_", "_", "_", "_"]

can = 6
# Oyuncunun toplam hakkı (yanlış tahmin sayısı)

tahminler = []
# Kullanıcının daha önce girdiği harfleri tutmak için boş bir liste

print(" Adam Asmaca Oyununa Hoş Geldin!")
# Oyunun başlangıç mesajı

print("Kelime:", " ".join(tahmin_edilen))
# Alt çizgileri araya boşluk koyarak ekrana yazdırıyoruz

while can > 0 and "_" in tahmin_edilen:
# Oyuncunun canı bitmediği ve kelime tamamen bulunmadığı sürece döngü devam eder

    harf = input("Bir harf gir: ").lower()
    # Kullanıcıdan harf alıyoruz ve küçük harfe çeviriyoruz. lower=girilen harfi küçük yazar.

    if harf in tahminler:
        # Eğer bu harf daha önce girilmişse
        print(" Bu harfi zaten denedin!")
        continue
        # Döngünün başına geri dön

    tahminler.append(harf)
    # Girilen harfi tahminler listesine ekliyoruz

    if harf in kelime:
        # Eğer girilen harf kelimenin içindeyse
        print(" Doğru tahmin!")

        for i in range(len(kelime)):
            # Kelimenin her harfini kontrol etmek için döngü
            if kelime[i] == harf:
                # Eğer harf eşleşiyorsa
                tahmin_edilen[i] = harf
                # O pozisyondaki "_" yerine harfi yaz

    else:
        # Eğer girilen harf kelimede yoksa
        can -= 1
        # Oyuncunun canını 1 azalt
        print(" Yanlış tahmin! Kalan can:", can)

    print("Kelime:", " ".join(tahmin_edilen))
    # Güncel kelime durumunu ekrana yazdır

    print("Denediğin harfler:", ", ".join(tahminler))
    # Şu ana kadar girilen tüm harfleri göster

if "_" not in tahmin_edilen:
    # Eğer artık "_" kalmadıysa (kelime tamamen bulunduysa)
    print(" Tebrikler! Kelimeyi buldun:", kelime)
else:
    # Can bittiyse ve kelime bulunamadıysa
    print(" Oyunu kaybettin! Kelime:", kelime)
