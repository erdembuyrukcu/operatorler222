import random

oparetorler=["/","//","**","*","+","-","%"]

operator=random.sample(oparetorler,3)

soru=str(random.randint(1,10)),operator[0],str(random.randint(1,10))

ayirici=""

soru=ayirici.join(soru)

print(soru)

cevap=input("cevabı giriniz")

if    str(eval(soru))==cevap:
    print("doğru")
else:
    print("yanlııııııııııış")
önlkj

