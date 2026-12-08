
# ## 1

# i = 1
# while i <= 20:
#     print(i)
#     i += 1
    
    
    
    
    
    
# ## 2
    
    
# i = 20
# while i >= 1:
#     print(i)
#     i -= 1
    
    
    
    
    
# # 3
    
# i = 2
# while i <= 50:
#     print(i)
#     i += 2
    
    
    
    
    
    
    
# ## 4
    
    
# i = 1
# while i <= 10:
#     print(7 * i)
#     i += 1
    
    
    
# ### 5
    
    
    
# i = 1
# yigindi = 0

# while i <= 100:
#     yigindi += i
#     i += 1

# print(yigindi)


# ## 5


# i = 1
# while i <= 100:
#     if i % 5 == 0:
#         print(i)
#     i += 1
    
    
    
    
# ### 6
    
    
# parol = input("Parolni kiriting: ")

# while parol != "python123":
#     parol = input("Parol noto'g'ri. Qayta kiriting: ")

# print("Parol to'g'ri!")



# ### 7


# parol = ""
# i = 0

# while i < 3:
#     parol = input("Parolni kiriting: ")

#     if parol == "python123":
#         print("Parol to'g'ri!")
#         break
#     else:
#         print("Parol noto'g'ri!")

#     i += 1

# if i == 3 and parol != "python123":
#     print("Akkaunt bloklandi!")
    
    
    
    
    
    
# ### 8
    
    
# parol = ""
# i = 0

# while i < 3:
#     parol = input("Parolni kiriting: ")

#     if parol == "python123":
#         print("Parol to'g'ri!")
#         break
#     else:
#         print("Parol noto'g'ri!")

#     i += 1

# if i == 3 and parol != "python123":
#     print("Akkaunt bloklandi!")                    
    
    
    
    
# #### 9 bankomat
    
    
    
# balans = 100

# while True:
#     print("Balans:", balans)
#     pul = int(input("Pulingizni yechishingiz mumkin (0 - chiqish): "))

#     if pul == 0:
#         break
#     elif pul > balans:
#         print("Balansda yetarli pul yo'q!")
#     else:
#         balans -= pul
#         print("Pul yechildi!")

# print("Kartada pulingiz qolmadi.")



# ### 10


# import random

# son = random.randint(1, 100)
# i = 0

# while True:
#     taxmin = int(input("Sonni toping: "))
#     i += 1

#     if taxmin == son:
#         print("Topdingiz!")
#         print("Urinishlar soni:", i)
#         break
#     elif taxmin < son:
#         print("Kattaroq")
#     else:
#         print("Kichikroq")    


# # ig


































# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(1)

# for i in range(2):
#     t.forward(100)
#     t.right(90)
    
# turtle.done()    

































# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(1)

# for i in range(4):
#     t.forward(100)
#     t.right(90)
    
# turtle.done()    



















# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(1)

# for i in range(3):
#     t.forward(120)
#     t.left(120)
    
# turtle.done()    



















# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(1)

# for i in range(5):
#     t.forward(150)
#     t.right(144)
    
# turtle.done()    























# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.color("black" ,"yellow")

# t.begin_fill()

# t.circle(60)

# t.end_fill()

# t.speed(1)


    
# turtle.done()    
























# kunlar = ("Dushanba", "Seshanba", "Chorshanba", "payshanba", "JUMA", "shanba", "yakshanba")

# print(kunlar[0])
# print(kunlar[-1])
# print(len(kunlar))


















# sonlar = [1, 2, 2, 3, 3, 3]

# lululu = set(sonlar)

# print(lululu)

























# oquvchi = {"ism": "Muhammadali", "yosh": 14, "shahar": "Nomongon"}
# oquvchi["sinf"] = 9
# oquvchi["yosh"] = 15
# print(oquvchi)




































# narx = {"non": 5000, "malina murabbo": 25000, "mandarin": 41000}
# nomi = input("kungillari nmani xoxlaydi: ")

# if nomi in narx:
#     print("Bundan bor")
# else:
#     print("II okomla bunda tugapti etaga olib kelamizaa")

# son = int(input("Niwta?: "))

# hammasi = narx[nomi] * son


# print(hammasi)