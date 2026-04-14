personas=[]
while True:
    print('Menu:')
    print('---------------------------------------------')
    print('1. Agregar persona')
    print('2. Mostrar todas las personas registradas')
    print('3. Eliminar persona por DNI')
    print('4. salir')
    print('---------------------------------------------')
    opcion=int(input('Elige una opcion:'))
    
    if opcion==1:
        nombre=input('Ingresa tu nombre: ')
        dni=input('Ingresa tu numero de DNI: ')
        personas.append({'nombre':nombre, 'DNI':dni})
        print('Persona Agregada')
    
    elif opcion==2:
        if not personas:
            print('No hay personas registradas')
        else:
            print('Lista de personas: ')
            for p in personas:
                print(f"Nombre: {p['nombre']}, DNI: {p['DNI']}")
    elif opcion==3:
        dni=input('Ingrese el DNI de la persona que quiere eliminar: ')
        for p in personas:
            if p['dni']==dni:
                personas.remove(p)
                print('Persona eliminada')
                break
            else:
                print('persona no encontrada')
    elif opcion==4:
        print('saliendo')
        break
    else:
        print('Opcion invalida')
        
    

    
    
    
        

    