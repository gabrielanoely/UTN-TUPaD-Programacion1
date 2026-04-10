#Ejercicio 1 - Caja del Kiosco
banderaCliente=True
banderaCantidad=True
cadenaFinal=''
totalSinDescuentos=0
totalConDescuentos=0
while banderaCliente:
    cliente = input("Ingresa el nombre del cliente: ")
    if cliente =='':
        print('ERROR: El nombre no puede estar vacío')
        continue
    elif not cliente.isalpha():
        print("ERROR: El nombre solo debe contener letras")
        continue
    elif cliente.isalpha():
        cadenaFinal+=f'Cliente: {cliente}\n'

        while banderaCantidad:
            cantidad = input("Ingresa cantidad de productos a comprar: ")
            if cantidad.isdigit() and int(cantidad) > 0:
                cadenaFinal+=f'Cantidad de productos: {int(cantidad)}\n'
                for c in range(int(cantidad)):
                    precio=input('Ingresa el precio: ')
                    if precio.isdigit() and int(precio)>0:
                        precioSinDescuento=int(precio)
                        totalSinDescuentos += precioSinDescuento
                        banderaDescuento=True
                        while banderaDescuento:
                            tieneDescuento=input('Tiene descuento? S/N ')
                            if tieneDescuento=='S' or tieneDescuento=='s':
                                totalConDescuentos+=precioSinDescuento
                            banderaDescuento=False                                                            
                        cadenaFinal+=f'Producto {c+1} - Precio: {precioSinDescuento} Descuento (S/N): {tieneDescuento}\n'
                    else:
                        print('ERROR: EL precio solo puede ser entero')    
                        continue
            else:
                print('ERROR: EL precio solo puede ser entero')
                continue
            banderaCantidad=False
    banderaCliente=False    
cadenaFinal+=f'Total sin descuentos: {totalSinDescuentos}\n'
cadenaFinal+=f'Total con descuentos: {(totalSinDescuentos-totalConDescuentos)+(totalConDescuentos*0.9)}\n'
cadenaFinal+=f'Ahorro: ${totalConDescuentos*0.1}\n'
cadenaFinal+=f'Promedio por producto {((totalSinDescuentos-totalConDescuentos)+(totalConDescuentos*0.9))/int(cantidad)}'
print(cadenaFinal)