komanda = input("Komanda: ").lower()

match komanda:
    case "info":
        print("Laboratori i Python — Klasa 12 TIK")
    case "ndihme":
        print("Komandat e mundshme: info, ndihme, dalje")
    case "dalje":
        print("Duke dale nga programi")
    case _:
        print("Komandë e panjohur")

dita = int(input("Dita (1-7): "))

match dita:
    case 1:
        print("E hene")
    case 2:
        print("E marte")
    case 3:
        print("E merkure")
    case 4:
        print("E enjte")
    case 5:
        print("E premte")
    case 6:
        print("E shtune")
    case 7:
        print("E diel")
    case _:
        print("Gabim: dita duhet të jete nga 1 deri ne 7")
