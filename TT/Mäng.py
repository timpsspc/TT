from random import randint

# ===== MÄNGU ALGUS =====

while True:
    print()
    print("====================================")
    print("       AJATEENIJA ESIMENE PÄEV")
    print("====================================")

    # ===== MÄNGIJA NIMI =====

    while True:
        nimi = input("Sisesta ajateenija nimi: ").strip()

        if nimi.isalpha():
            nimi = nimi.capitalize()
            break
        else:
            print("See pole nimi! Iga sõdur peab teadma kuidas nime kirjutada! Parandame!.")

    elud = 3
    punktid = 0

    print()
    print("Tere tulemast Tapa linnakusse,", nimi + "!")
    print("Äratuseni on jäänud 5 minutit.")
    print("Sul on", elud, "elu ja", punktid, "punkti.")
    print("Leitnant ootab sind juba rivistusel...")

    # ===== ESIMENE OTSUS: HOMMIKUNE ÄRATUS =====

    print()
    print("Kell on 05:45. Äratuuussss!")
    print("Seersant karjub: SÕDUR, MIKS SA VEEL MAGAD?")
    print("1 - Hüppad voodist välja ja lähed jooksuga rivistusele.")
    print("2 - Teed näo, et sa ei kuulnud midagi.")

    while True:
        valik = input("Mida teed? ")

        if valik == "1" or valik == "2":
            break
        else:
            print("Vale valik!")

    if valik == "1":
        print("Tubli! Jõuad õigeks ajaks rivistusele.")
        print("Seersant noogutab. See on tema versioon naeratusest.")
        punktid = punktid + 10
    else:
        print("Seersant leidis su voodist.")
        print("'Kas sa arvad, et see on hotell?'")
        print("Tee 40 kätekõverdust!")
        elud = elud - 1

    # ===== TEINE OTSUS: HOMMIKUSÖÖK =====

    if elud > 0:
        print()
        print("Pärast rivistust on aeg hommikusöögiks.")
        print("Sööklas on kaks võimalust:")
        print("1 - Sööd putru.")
        print("2 - Üritad salaja kotleti ja peekonit juurde saada.")

        while True:
            valik = input("Mida valid? ")

            if valik == "1" or valik == "2":
                break
            else:
                print("Sisesta 1 või 2!")

        if valik == "1":
            print("Sööd pudru ära. Seersant on uhke.")
            print("Kahjuks on puder sama vana kui kasarmu ja venib nagu puidu liim.")
            punktid = punktid + 10
        else:
            print("Kokk nägi sind ja andis sulle kulbiga vastu näppe.")
            print("'Kobi minema! Ahne närakas.'")
            elud = elud - 1

    # ===== KOLMAS OTSUS: VARUSTUS =====

    if elud > 0:
        print()
        print("On aeg minna metsalaagrisse.")
        print("Avastad, et katelok on kadunud!")
        print("1 - Lähed veeblile sellest rääkima.")
        print("2 - Laenad salaja lahingpaarilise kateloki.")

        while True:
            valik = input("Mida teed? ")

            if valik == "1" or valik == "2":
                break
            else:
                print("Vale valik! Vali 1 või 2.")

        if valik == "1":
            print("Veebel leiab sulle uue kateloki.")
            print("'Järgmine kord hoia oma varustusel silm peal! Muidu tasud uue komplekti eest terve toetusega.'")
            punktid = punktid + 20
        else:
            print("Jäid veeblile ja lahingpaarilisele vargusega vahele.")
            print("Nüüd pead kirjutama seletuskirja ja mahakandmis taotluse.")
            elud = elud - 1



    # =====VIIMANE OTSUS: METSALAAGRI LÕPP=====

    if elud > 0:
        print()
        print("Viimane ülesanne: LASKETIIR!")
        print("Peate läbima raja ja vähemalt 3 lasku alpha sektorisse et pääseda tagasi kasarmusse.")
        print("Veeretame täringut!")
        
        taring = randint(1, 6)
        print("Sinu tulemus:", taring)

        if taring >= 3:
            print("Läbisid raja!")
            print("Seersant ütles: 'Polegi nii saamatu.'")
            print("SA LÄBISID OMA ESIMESE PÄEVA!")
            punktid = punktid + 30
        else:
            print("Kukkusid lasketiirus porilompi näoli")
            print("Seersant ütles: 'Vähemalt oled nüüd puhas.'")
            print("SA EI LÄBINUD METSALAAGRIT!")
            elud = 0

    # ===== MÄNGU LÕPP =====

    if elud <= 0:
        print()
        print("====================================")
        print("       AJATEENISTUSE ÕUDUSUNENÄGU")
        print("====================================")
        print("Seersant saatis sind ÜFT-I ringe tegema.")
        print("Sinu päev lõppes 80 kätekõverdusega ja 7.2 km.")

    else:
        print()
        print("====================================")
        print("       PALJU ÕNNE, SÕDUR!")
        print("====================================")
        print("Sa elasid oma esimese päeva üle!")
        print("nüüd saad jaoga SK-s chillida")
        print("Homme on äratus jälle kell 05:45.")

    # =====TULEMUSTE KUVAMINE=====

    print()
    print("Mängija:", nimi)
    print("Allesjäänud elud:", elud)
    print("Kogutud punktid:", punktid)

    # ===== MÄNGU UUESTI ALUSTAMINE =====

    print()
    uuesti = input("Kas soovid veel ühe päeva teenida? (jah/ei) ")
    uuesti = uuesti.strip().lower()

    if uuesti != "jah":
        print("Turvalist kodu teed,", nimi + "!")
        print("Ja ära unusta oma kateloki kaasa võtta!")
        break