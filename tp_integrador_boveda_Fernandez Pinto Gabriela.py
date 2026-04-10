#Ejercicio 4 Escape Room: La Boveda
energia=100
tiempo=12
cerraduras_abiertas=0
alarma=False
codigo_parcial=''
fuerza=0
bloqueo=False
while True:
    agente = input('Ingresa el nombre del agente: ')
    if agente.isalpha():
        break
    else:
        print('ERROR: Debes ingresar solo letras')
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueo:
    print(f'''Estado:
        Energía: {energia}% 
        Tiempo restante: {tiempo}h 
        Cerraduras: {cerraduras_abiertas}/3 
        ''')
    if alarma==True:
        print('Alarma: Activada')
    else:
        print('Alarma: Inactiva')
    print(f'PANEL: {codigo_parcial}')
    print('''
        1- Forzar cerradura
        2- Hackear panel
        3- Descansar
        ''')
    banderaOpcion=True
    while banderaOpcion:
        opcion_menu=input('Elige una opción')
        if opcion_menu.isdigit() and (int(opcion_menu)==1 or int(opcion_menu)==2 or int(opcion_menu)==3):
            opcion = int(opcion_menu)
            break
        else:
            print("ERROR: Debes ingresar una opción válida.")
    if opcion == 1: #Forzar cerradura
        fuerza += 1
        energia -= 20
        tiempo -= 2        
        
        if fuerza == 3:
            alarma = True       
            bloqueo = True 
        else:
            if energia < 40:
                print('Riesgo de alarma')
                while True:
                    riesgo = input("Elige un número del 1 al 3 ")
                    if riesgo.isdigit() and (int(riesgo)==1 or int(riesgo)==2 or int(riesgo)==3):
                        riesgo = int(riesgo)
                        break
                    else:
                        print("ERROR: Ingresa 1, 2 o 3.")
                
                if riesgo == 3:
                    alarma = True
                    bloqueo=True

            if not alarma:
                cerraduras_abiertas += 1
    elif opcion == 2:#Hackear el panel
        fuerza = 0
        energia -= 10
        tiempo -= 3
        for p in range(1, 5):
            codigo_parcial += 'A'
            print(f'Paso {p}')
            
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
    elif opcion == 3:#Descansar
        fuerza = 0
        tiempo -= 1
        energia += 15
        if energia > 100:
            energia = 100            
        if alarma:
            energia -= 10
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueo = True
if cerraduras_abiertas == 3:
    print(f'VICTORIA')
elif bloqueo:
    print('DERROTA (bloqueo)')
elif energia <= 0 or tiempo <= 0:
    print('DERROTA')