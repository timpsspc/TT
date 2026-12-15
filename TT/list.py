# hinded = [3, 5, 4, 2, 5]
# print(sorted(hinded))                 # uus list
# print(hinded)                         # algne on muutmata
# hinded.sort(reverse=True)
# print(hinded)                         # n��d muudetud, kahanevalt
# print(sorted(["Mari", "Anu", "Peeter"]))   # sned t�hestiku j�rgi

# puuviljad = ["õun", "pirn", "banaan"]
# for nr, vili in enumerate(puuviljad, start=1):
#     print(f"{nr}. {vili}")

# l=[]
# for x in range(1,6):
#     l.append(x**2)
# print(l)

# ostud = ['piim', 'leib', 'või']
# # Kirjuta oma kood siia
# ostud.append("juust")
# ostud.insert(0,"munad")
# ostud.remove("või")

# print(ostud)

# for toode in enumerate(ostud, start=1):
#     print(f"{i}. toode on {toode}")

hinded = [4, 5, 3, 5, 2, 4, 5]
# Kirjuta oma kood siia
keskmine=sum(hinded) / len(hinded)
print(f"keskmine: {keskmine:.2f}")
print(f"parim hinne:{max(hinded)}")
print(f"halvim hinne:{min(hinded)}")
print(f"viite:{hinded.count(5)}")

nädalapäevad= ["esmaspäev",
               "teisipäev",
               "kolmapäev",
               "neljapäev",
               "reede",
               "laup",
               "pyhap",]
while True:
    try:
        paev=int(input("sisesta nädalapäeva number(1-7):"))
        if 1<=paev<=7:
            print(f"nädalapäev on{nadalapaevad[paev-1]}.")
            break
        else:
            print("vale number!")
    except ValueError:
        print("palun sisesta kehtiv number")