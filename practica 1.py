hrs=int(input('Inserte Horas:'))
rph=float(input("Ingrese rango por hora"))
if hrs<=40:
    total_pay=hrs*rph
    print(total_pay)
else:
    ot_pay=((hrs-40)*(1.5*rph))
    base_pay=40*rph
    total_pay=base_pay+ot_pay
    print(total_pay)