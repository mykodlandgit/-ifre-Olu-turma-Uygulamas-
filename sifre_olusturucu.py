import random 

karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
sifre_uzunlugu = int(input("Şifrenizin kaç haneli olmasını istersiniz?"))
sifre = ""
for i in range (sifre_uzunlugu):
    sifre += random.choice(karakterler)
    
print(sifre)
