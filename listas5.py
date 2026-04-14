lista=[ 2*x for  x  in  range(1, 10+1) if 2*x>=12]
print(lista)

lista2= [3*x for x in range(1, 50+1) if 3*x<=100]
for numeros in lista2:
    totaldevariables=len(lista2)
    print(f"este es el conjunto de multiplos:{numeros}")
    
print(f'este es el total de multiplos: {totaldevariables}')
