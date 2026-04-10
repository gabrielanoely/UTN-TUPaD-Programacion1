#Ejercicio 2 Acceso al campus y menu seguro
usuario_correcto='alumno'
clave_correcta='python123'
max_intento=3
intento=1
banderaInicioSesion=True
while banderaInicioSesion:
    while intento <= max_intento: 
        usuario=input('Ingresa tu usuario: ')
        clave=input('Ingresa tu clave: ')
        if usuario!=usuario_correcto or clave!=clave_correcta:
            intento+=1
            print('Usuario o contraseña incorrecta.')
            continue
        else:
            while True:
                print('¡Te damos la bienvenida! Elige una opción')
                opcion_menu=input('''
                1- Ver estado de inscripción
                2- Cambiar clave
                3- Mostrar mensaje motivacional
                4- Salir
                Opción ---> ''')
                if opcion_menu.isdigit() and int(opcion_menu) >= 1 and int(opcion_menu) <= 4:
                    if int(opcion_menu)==1: #Inscripto
                        print('Inscripto')
                    elif int(opcion_menu)==2: #Cambio de clave
                        nueva_clave=input('Ingresa una nueva clave: ')
                        if len(nueva_clave)>=6:
                            nueva_clave_confir=input('Ingresa la clave nuevamente: ')
                            if nueva_clave==nueva_clave_confir:
                                print('Cambiaste tu clave')
                            else:
                                print('Las claves no coinciden')
                                continue
                        else:
                            print('La clave debe contener al menos 6 caracteres')
                            continue
                    elif int(opcion_menu)==3: #Mensaje motivacional
                        print('El éxito es la suma de pequeños esfuerzos, repetidos día tras día.')
                    else: #Salir
                        break
                else:
                    print('ERROR: Debes ingresar una opción válida')
                    continue

    #bloqueo y cierro ciclo de inicio de sesión       
    print('Usuario bloqueado') 
    banderaInicioSesion=False    