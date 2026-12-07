"""
    1- Bir müşterinin aşağidaki bilgileri için değişken oluşturunuz.

    - Müşteri Adi
    - Müşteri Soyadi
    - Müşteri ad + soyad
    - Müşteri cinsiyet
    - Müşteri tc kimlik
    - Müşteri doğum yili
    - Müşteri adres bilgisi
    - Müşteri yaşi
"""

firstName = "Ahmet"
lastName = "Yilmaz"
fullName = firstName + " " + lastName
gender = "Erkek"
tcKimlik = "12345678901"
dogumYili = 1990
adresBilgisi = "İstanbul Kadiköy"
yasi = 2023 - dogumYili

"""

2- Aşağidaki siparişlerin toplam bilgisini hesaplayiniz.

Sipariş 1 => 110    TL
Sipariş 2 => 1100.5 TL
Sipariş 3 => 356.95 TL

"""
order1 = 110
order2 = 1100.5
order3 = 356.95

total = order1 + order2 + order3

print("Total:", total)

