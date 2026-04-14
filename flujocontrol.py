edad=int(input('ingrese su edad:'))
if edad == 18:
    print("mayor de edad")
elif edad<18:
    print("niño")
else:
    print("muy viejo")
    
spam=0
while spam < 5:  # Continue while spam is less than 5
    print('Hello, world.')
    spam = spam + 1  # Increment counter to avoid infinite loop

for i in range(5):
    print(f"will stop at 5 of 4? ({i})")
    
for i in range(3, -1, -1):
    print(i)
    
    
resultado=int(edad)*2
print(f'esta es su edad multiplicada por 2: {resultado}')
    
    
