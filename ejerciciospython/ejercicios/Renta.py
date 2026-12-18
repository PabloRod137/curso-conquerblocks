#Para tributar en un determinado país es necesario ser mayor de edad y cobrar más de 1000 euros
#al mes. Además los tramos impositivos de la renta anual son los siguientes:
#RENTA TIPO IMPOSITIVO
#Menos de 15.000 eu 5%
#Entre 15.000 y 25.000 eu 15%
#Entre 25.000 y 35.000 eu 20%
#Entre 35.000 y 60.000 eu 30%
#Más de 60.000 eu 45%
#Escribe un script que primero compruebe si eres susceptible de que se te aplique algún tipo
#impositivo y en caso afirmativo imprima por pantalla cuál te tocaría.

# # Pedir edad y salario
edad = int(input("Por favor, indique su edad: ").strip())
salario = float(input("Por favor, indique su salario mensual: ").strip())

#calcular el tipo de renta que le toca pagar
if edad >= 18 and salario > 1000:
    renta_anual = salario * 12
    if renta_anual < 15000:
        tipo_impositivo = 0.05
    elif renta_anual < 25000:
        tipo_impositivo = 0.15
    elif renta_anual < 35000:
        tipo_impositivo = 0.20
    elif renta_anual < 60000:
        tipo_impositivo = 0.30
    else:
        tipo_impositivo = 0.45

    # Mostrar el tipo impositivo
    print(f"El tipo impositivo que le corresponde es del {tipo_impositivo * 100}%.")
else:
    print("No eres susceptible de que se te aplique ningún tipo impositivo.")
#fin