gladiador = ''
banderaGladiador = True
vidaGladiador = 100    
vidaEnemigo = 100    
pociones = 3           
ataquePesado = 15         
ataqueEnemigo = 12       
banderaJuego=True
print('--- BIENVENIDO A LA ARENA ---')
while banderaGladiador:
    nombre = input('Ingresa el nombre del Gladiador: ')
    if nombre.isalpha():
        gladiador = nombre
        banderaGladiador = False
    else:
        print('ERROR: Debes ingresar solo letras')

while banderaJuego:
    print('--- INICIO DE COMBATE ---')
    print(f'{nombre} (HP: {vidaGladiador}) vs Enemigo (HP: {vidaEnemigo}) | Pociones: {pociones}')
    banderaOpcion=True
    while banderaOpcion:
        opcion_menu=input('Elige acción')
        if opcion_menu.isdigit() and (int(opcion_menu)==1 or int(opcion_menu)==2 or int(opcion_menu)==3):
            opcion = int(opcion_menu)
            break
        else:
            print('ERROR: Ingresa un número válido')
    if opcion == 1: #Ataque Pesado
        if vidaEnemigo < 20:
            dmg_final = float(ataquePesado * 1.5)
            print("¡Golpe crítico!")
        else:
            dmg_final = float(ataquePesado)
        vidaEnemigo -= dmg_final
        print(f'¡Atacaste al enemigo por {dmg_final} puntos de daño!')
    elif opcion == 2: # Ráfaga Veloz
        print('Inicias una ráfaga de golpes!')
        for golpe in range(3):
            vidaEnemigo -= 5
            print(' > Golpe conectado por 5 de daño')
    elif opcion == 3:#Curar
        if pociones > 0:
            vidaGladiador += 30
            pociones -= 1
        else:
            print('¡No quedan pociones!')
    if vidaEnemigo > 0: #turno del enemigo
        vidaGladiador -= ataqueEnemigo
        print(f'¡El enemigo te atacó por {ataqueEnemigo} puntos de daño!')

    if vidaGladiador <= 0 or vidaEnemigo <= 0:
        banderaJuego = False
if vidaGladiador > 0:
    print(f'¡VICTORIA! {gladiador} ha ganado la batalla.')
else:
    print('DERROTA. Has caído en combate.')


