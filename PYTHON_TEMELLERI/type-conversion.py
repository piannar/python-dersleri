'''
    Daire Alani   :  πr²
    Daire Cevresi : 2πr

    * Yari çapi verilen bir dairenin alan ve çevresini hesaplayiniz. (r: 3.14)

'''

pi = 3.14

r = float(input("Yari çapi giriniz: "))

alan = pi * r ** 2
print(type(alan))

cevre = 2 * pi * r
print(type(cevre))

print("alan: "+ str(alan) + " çevre: " + str(cevre))




