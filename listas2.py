def separaenterodec(n : float) -> (int, int):
    return int(n),n-int(n)
    


lista=['leonel', 20, 1.77, True]
print (lista[0])
print (lista[3])
print (lista[len(lista)-1])
print (lista[-1])
print (lista[-4])
print()
print (lista[1:3])
print (lista[:3])
print (lista[:])

#destructuracion 
nom=lista[0]
edad=lista[1]
altura=lista[2]
esSoltero=lista[3]
nom,edad,altura,esSoltero=lista

a=10
b=20
c,d=a,b
print(f"c{c} f{d}")
b,a=a,b
print(f"c{a} f{b}")

print(separaenterodec(8.3))






