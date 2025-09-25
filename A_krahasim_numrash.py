n = int(input("Jep n: "))

if n > 0:
    mesazh = "Pozitiv"
elif n == 0:
    mesazh = "Zero"
else:
    mesazh = "Negativ"

if n % 5 == 0 and n != 0:
    mesazh += " (Sh.m i 5)"

print(mesazh)
