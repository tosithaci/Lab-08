kategori = input("Kategori: ").lower()
sasia = int(input("Sasia: "))
karte = input("Ke karte studenti? (po/jo): ").lower()

match kategori:
    case "supa":
        cmimi_njesi = 120
    case "sallate":
        cmimi_njesi = 150
    case "pasta":
        cmimi_njesi = 220
    case "embelsire":
        cmimi_njesi = 180
    case _:
        print("Kategori e pavlefshme!")
        exit()

zbritje = 0
if karte == "po":
    zbritje += 10
if sasia >= 5:
    zbritje += 5

nenshuma = cmimi_njesi * sasia
vlera_zbritje = round(nenshuma * zbritje / 100, 2)
totali = round(nenshuma - vlera_zbritje, 2)

print("\n------------------------------")
print(f"Artikulli: {kategori} ({cmimi_njesi} Lek)")
print(f"Sasia: {sasia}")
print(f"Zbritje totale: {zbritje}% (Vlera: {vlera_zbritje} Lek)")
print(f"Nën-total: {nenshuma} Lek")
print(f"Totali: {totali} Lek")
