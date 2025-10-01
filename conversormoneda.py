# Paso 1  Definir  el valor actual del Euro y Dolar con respecto a MXN
tipo_cambio_eur_a_mxn = 23.70 # habria q consumir eesta información de una base de datos
tipo_cambio_usd_a_mxn = 20.75

# Paso 2 Solicitar al usuario el tipo de conversion (Euro a Mex o Dolar a MEx)
   
tipo_conversion = input(" Ingrese la moneda de origen para la conversion (EUR/USD): ")

 # Paso 23 Solicitar la usuario el monto a convertir.

monto_convertir = float(input(" Ingrese el monto a convertir "))

#Paso 4: realizar la vonversion utilizando el tipo de cambio correspondiente
#Paso 5:Mostrar el resultado de la conversión al usuario.

if tipo_conversion.upper() == "EUR":
    resultado = monto_convertir * tipo_cambio_eur_a_mxn
    print("El total en EUROS es: ", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_convertir * tipo_cambio_usd_a_mxn
    print("El total en Dólares es: ", resultado)
else:
    print("No esta disponible este tipo de conversión")

    