# -*- coding: utf-8 -*-
"""
Created on Fri Dec 13 16:34:55 2024

@author: Kampyuter-3
"""
#13.12.2024
#dict turdagi o'zgaruvchi


#int      #butun sonlarni saqlovchi tip (2)
#float    #haqiqiy sonlarni saqlovchi tip (2.1234)
#str      #matnlarni saqlovchi tip ("so'zlar")
#list     #elementlar ketma-ketligini saqlovchi tip([1,2,3,4])

#bool     #mantiqiy qiymatni saqlovchi tip (True/False)
#dict     #nomlanga o'zgaruvchi tipi 
          # ({"name": "Diyorbek", "tel": "901234567"})
#set      #takrorlanmas ro'yhat ({"salom", "dunyo"})


#son = int(input("son = "))
#son2 = float(input("son = "))
#matn = input()
#matn = str(input())
#butunSonlar = list(map(int,input().split())) # butun sonli ro'yhatni o'qish
#haqiqiySonlar = list(map(float,input().split())) # haqiqiy sonli ro'yhatni o'qish
#matnlar = list(map(str,input().split())) # matnlar ro'yhatini o'qish

#shart = 1 > 0 
#if shart:
 #   print("Katta")

#dict turdagi o'zgaruvchi
ism = input()
yoshi = int(input())
data = {"ism": "Alibek", "sinf": 8, "oqiydimi": True}
data.pop("ism") # kalit bo'yicha o'chirish
data.update({"yoshi": yoshi}) #yangi element qo'shish yoki mavjudini yangilash
data.update({"ism":ism})
data.update({"ism":"Madina"})
data.clear() #barcha kalit va qiymatlarni o'chirish

x = data.get("sinf") #kalit bo'yicha qiymatni olish
print(x)
print(data)

# set turdagi o'zgaruvchi
setData = {"Azizbek", "Alibek"}
setData2 = {"Azizbek", "dunyo"}
setData.update(setData2) # 2ta set o'zgaruvchisi malumotlarni birlashtirish
setData.add("Azizbek") # agar element mavjud bo'lmasa qo'shadi
setData.remove("salom") #elementni o'chirish agar mavjud bo'lmasa dastur to'xtaydi
setData.discard("salom") #elementni o'chirish
print(setData)

