def vlereso_noten(pike):
    if 0 <= pike <= 49:
        return "Dobet"
    elif 50 <= pike <= 69:
        return "Mjaftueshem"
    elif 70 <= pike <= 84:
        return "Mire"
    elif 85 <= pike <= 100:
        return "Shume mire"
    else:
        return "Vlere e pavlefshme"

def etiketo_cmimin(cmimi):
    if cmimi < 100:
        return "I lire"
    elif 100 <= cmimi < 500:
        return "Mesatar"
    elif cmimi >= 500:
        return "I shtrenjte"
    else:
        return "Vlere e pavlefshme"

pike = int(input("Pike: "))
niveli = vlereso_noten(pike)
print("Niveli:", niveli)

cmimi = float(input("Cmimi: "))
etiketa = etiketo_cmimin(cmimi)
print("Etiketa:", etiketa)
