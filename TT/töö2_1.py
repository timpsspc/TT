# 1;tase 1.1

while True:
    try:
        hind=float(input("sisesta toote alghind eurodes: "))
        if hind<0.01:
            print("hind ei saa olla negatiivne")
        elif hind>700:
            print(hind)
            lopp_hind=hind*0.7
            print("30% soodustusega hind on: ", round(lopp_hind,2), "€")
            break
        else:
            print("soodustus puudub. hind on: ", hind, "€")
            break
    except ValueError:
        print("Palun sisesta arv")
print(" ")

# 2;tase 1.4

while True:
    print()
    print("Temperatuuri teisendamine")
    print("1 - Celsiuse kraadid Fahrenheitiks")
    print("2 - Fahrenheiti kraadid Celsiuseks")

    valik = input("tee oma valik (1 või 2): ")

    if valik.isdecimal():
        if valik == "1":
            try:
                C = float(input("sisesta temperatuur: "))
                F = C * 9 / 5 + 32
                print("temperatuur fahrenheitides:", round(F, 2), "°F")
                break
            except ValueError:
                print("Viga, sisesta arv.")

        elif valik == "2":
            try:
                F = float(input("sisesta temperatuur: "))
                C = (F - 32) * 5 / 9
                print("temperatuur celsiuses:", round(C, 2), "°C")
                break
            except ValueError:
                print("Viga, sisesta arv.")

        else:
            print("Vali 1 või 2.")

    else:
        print("Sisesta number 1 või 2.")

print(" ")

#3;tase 1.3

while True:
    try:
        arv = int(input("sisesta täisarv: "))

        if arv > 0:
            print("arv on positiivne.")

            if arv % 2 == 0:
                print("arv on paaris.")
            else:
                print("arv on paaritu.")

        elif arv < 0:
            print("arv on negatiivne.")

        else:
            print("arv on null.")

        break

    except ValueError:
        print("palun sisesta täisarv.")

print(" ")

#4;tase 1.7

# pikkuse piirid:
# alla 175cm=lühike
# 175 kuni 185 cm = keskmise pikkusega
# üle 185 cm = pikk

while True:
    try:
        pikkus = float(input("Sisesta oma pikkus cm: "))

        if pikkus <= 50:
            print("ära valeta! pikkus peab olema suurem kui 50")
        elif pikkus < 175:
            print("oled lühike")
            break
        elif pikkus <= 185:
            print("oled keskmise pikkusega.")
            break
        else:
            print("oled pikk")
            break

    except ValueError:
        print("sisesta numbrid.")
           
print(" ")

#5 tase;2.9

#kui õpilaste nimed algavad sama tähega, siis nad on pinginaabrid

while True:
    try:
        nimi1 = input("sisesta esimese õpilase nimi: ")
        nimi2 = input("sisesta teise õpilase nimi: ")

        if nimi1.isalpha() and nimi2.isalpha():
            nimi1 = nimi1.capitalize()
            nimi2 = nimi2.capitalize()

            print("õpilased:", nimi1, "ja", nimi2)

            if nimi1[0] == nimi2[0]:
                print("täna olete pinginaabrid.")
            else:
                print("täna te ei ole pinginaabrid.")

            break

        else:
            print("viga! sisesta nimed")

    except ValueError:
        print("viga! proovi uuesti.")