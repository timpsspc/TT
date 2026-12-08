# #väljastamine paaritud arvud kuni 30
# #while tingimusega
# arv= 1
# while arv<=30: #1,2,3,...,30
#     if arv%2==0:
#             continue
#     else:
#         print(arv)
#     arv +=1
# arv=1
# while arv<=30:
#     if arv%2==1:
#         print(arv)
#     arv +=1
# #while ilma tingimuseta, lõpmatu tsükle
# arv=1
# while True:
#     if arv%2==1:
#         print(arv)
#     arv +=1
#     if arv>30: break
# # for tsükliga
# for arv in range(1,31):
#     if arv%2==1:
#         print(arv)
# for arv in range (1,31,2):
#     print(arv)

# #1_2
# A=int(input("Mis on arv?"))
# summa=0
# for arv in range(1, A+1):
#     summa+=arv
# print("naturaalarvude summa vahemikus 1 kuni", A ,"on", summa)
# print("")

# #1_4
# for arv in range(10, 21):
#     ruut = arv ** 2
#     print("Arvu", arv, "ruut on", ruut)

# #1_8
# print("Tollid | Sentimeetrid")

# for toll in range(1, 21):
#     cm = toll * 2.5
#     print(toll,"-",cm)
for rida in range(10):
    for arv in range(10):
        print(arv, end="")
    print()
