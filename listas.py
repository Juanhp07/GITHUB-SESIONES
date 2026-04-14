animales=['gato','perro','loro','tefoide']
numero1=int(input('ingrese numero 1: '))
numero2=int(input('ingrese numero 2: '))
numero3=int(input('ingrese numero 3: '))
numeros=numero1,numero2,numero3


for animal in animales:
    print(f'ahora la variable animal es igual a: {animal}')
    
for numero in numeros:
    resultado=numero*2
    print(resultado)
    
for numero,animal in zip(animales,numeros):
    print(f'recorriendo lista 1: {numero}')
    print(f'recorriendo lista 2: {animal}')

