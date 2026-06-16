#!/usr/bin/env python3

a = float(input("Podaj pierwsza liczbe: "))
b = float(input("Podaj druga liczbe: "))

print("Suma:", a + b)
print("Roznica:", a - b)
print("Iloczyn:", a * b)

if b != 0:
    print("Iloraz:", a / b)
else:
    print("Nie mozna dzielic przez zero")
