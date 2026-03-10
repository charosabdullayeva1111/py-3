#topshiriq-2
a=int(input("a="))    #97
n=[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100]
n.reverse()
sonlar=["bir","ikki","uch","to'rt","besh","olti","yetti","sakkiz","to'qqiz","o'n","yigirma","o'ttiz","qirq","ellik","oltmish","yetmish","sakson","to'qson","yuz"]
sonlar.reverse()
matn = ""
for x in range(len(n)):
    if (a//10)*10==n[x]:
       matn = matn + sonlar[x] + " "
    if a%10==n[x]:
       matn = matn + sonlar[x] + " "
print(matn)