#Ejercicio 3 Agenda de turnos con nombres (sin listas)
Lunes1=''
Lunes2=''
Lunes3=''
Lunes4=''
Martes1=''
Martes2=''
Martes3=''
banderaOperador = True
while banderaOperador:
    operador = input('Ingresa el nombre del operador: ')
    if not operador.isalpha():
        print('ERROR: Debes ingresar solo letras')
        continue
    else:
        banderaOperador = False
banderaTurnos=True
while banderaTurnos:
    print('¡Te damos la bienvenida! Elige una opción')
    opcion_menu=int(input('''
                1- Reservar turno
                2- Cancelar turno
                3- Ver agenda del día
                4- Ver resumen general
                5- Cerrar sistema
                '''))
    if opcion_menu== 1: #Reservar turno
        dia = int(input('Selecciona el día (1=Lunes, 2=Martes): '))
        banderaPaciente = True
        while banderaPaciente:
            paciente = input('Ingresa el nombre del paciente: ')
            if paciente.isalpha():
                banderaPaciente = False
            else:
                print('ERROR: Debes ingresar solo letras')
        if dia == 1:
            if paciente == Lunes1 or paciente == Lunes2 or paciente == Lunes3 or paciente == Lunes4:
                print(f"ERROR: {paciente} ya tiene un turno")
            else:
                if Lunes1 == "":
                    Lunes1 = paciente
                elif Lunes2 == '':
                    Lunes2 = paciente
                elif Lunes3 == '':
                    Lunes3 = paciente
                elif Lunes4 == '':
                    Lunes = paciente
                else:
                    print('ERROR: No hay turnos disponibles')
        elif dia == 2:
            if paciente == Martes1 or paciente == Martes2 or paciente == Martes3:
                print(f'ERROR: {paciente} ya tiene un turno')
            else:
                if Martes1 == '':
                    Martes1 = paciente
                elif Martes2 == '':
                    Martes2 = paciente
                elif Martes3 == '':
                    Martes3 = paciente
                else:
                    print('ERROR: No hay turnos disponibles')
    elif opcion_menu == 2: #Cancelar turno
        dia = int(input('Selecciona el día (1=Lunes, 2=Martes): '))
        banderaPaciente = True
        while banderaPaciente:
            paciente = input('Ingresa el nombre del paciente: ')
            if paciente.isalpha():
                banderaPaciente = False
            else:
                print('ERROR: Debes ingresar solo letras')      
        if dia == 1:
            if Lunes1 == paciente:
                Lunes1 = '' 
                print('Turno cancelado')
            elif Lunes2 == paciente:
                Lunes2 = ''
                print('Turno cancelado')
            elif Lunes3 == paciente:
                Lunes3 = ''
                print('Turno cancelado')
            elif Lunes4 == paciente:
                Lunes4 = ''
                print('Turno cancelado')
            else:
                print(f'ERROR: {paciente} no tiene turno agendado')
        elif dia == 2:
            if Martes1 == paciente:
                Martes1 = ''
                print('Turno cancelado')
            elif Martes2 == paciente:
                mMrtes2 = ''
                print('Turno cancelado')
            elif Martes3 == paciente:
                Martes3 = ''
                print('Turno cancelado')
            else:
                print(f'ERROR: {paciente} no tiene turno agendado')   
    elif opcion_menu == 3: #agenda del dia
        dia = int(input('Selecciona el día (1=Lunes, 2=Martes): '))
                
        if dia == 1:
            print('Lunes')
            if Lunes1 != '': print(f'Turno 1: {Lunes1}') 
            else: print('Turno 1: (libre)')
            
            if Lunes2 != '': print(f'Turno 2: {Lunes2}') 
            else: print("Turno 2: (libre)")
            
            if Lunes3 != '': print(f'Turno 3: {Lunes3}') 
            else: print("Turno 3: (libre)")
            
            if Lunes4 != '': print(f'Turno 4: {Lunes4}') 
            else: print('Turno 4: (libre)')
            
        elif dia == 2:
            print('Martes')            
            if Martes1 != '': print(f'Turno 1: {Martes1}') 
            else: print('Turno 1: (libre)')
            
            if Martes2 != '': print(f'Turno 2: {Martes2}') 
            else: print('Turno 2: (libre)')
            
            if Martes3 != '': print(f'Turno 3: {Martes3}') 
            else: print('Turno 3: (libre)')
    elif opcion_menu == 4: #Resumen general        
        ocupados_1 = 0
        if Lunes1 != "": ocupados_1 += 1
        if Lunes2 != "": ocupados_1 += 1
        if Lunes3 != "": ocupados_1 += 1
        if Lunes4 != "": ocupados_1 += 1
        libres_lunes = 4 - ocupados_1        
        ocupados_2 = 0
        if Martes1 != "": ocupados_2 += 1
        if Martes2 != "": ocupados_2 += 1
        if Martes3 != "": ocupados_2 += 1
        libres_martes = 3 - ocupados_2        
        print('Resumen General')
        print(f'Lunes:  {ocupados_1} ocupado(s) | {libres_lunes} libre(s)')
        print(f'Martes: {ocupados_2} ocupado(s) | {libres_martes} libre(s)')        
        print('Día con mayor demanda:')
        if ocupados_1 > ocupados_2:
            print('El Lunes tiene más turnos ocupados')
        elif ocupados_2 > ocupados_1:
            print('El Martes tiene más turnos ocupados')
        else:
            print('Lunes y Martes tienen la misma cantidad de turnos ocupados')
    elif opcion_menu == 5: #Cerrar
        print('Cerrando sesión...')
        banderaTurnos = False
    else:
        print('ERROR: Ingresa una opción válida')