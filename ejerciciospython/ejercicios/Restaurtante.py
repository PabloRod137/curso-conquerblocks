#En una hamburguesería han abierto la posibilidad de hacer pedidos online. Ofrecen básicamente
#dos productos de fama mundial: su hamburguesa clásica y la hamburguesa vegana.
#Los ingredientes extra de la hamburguesa clásica son:
#- Queso Idiazabal
#- Bacon
#- Huevo
#Los ingredientes extra de la hamburguesa vegana son:
#- Tofu
#- Cebolla caramelizada
#Crea un script que le pregunte al usuario que tipo de hamburguesa quiere. En función de la
#respuesta debe enseñarle los ingredientes extra disponibles y permitirle escoger uno de ellos.
#Finalmente debe imprimir por pantalla que tipo de hamburguesa se ha elegido y cuales son sus
#ingredientes.

# # Pedir tipo de hamburguesa
tipo_hamburguesa = input("¿Qué tipo de hamburguesa desea? (clásica/vegana): ").strip().lower()

#pedir ingrediente extra    
ingrerdiente_extra = ""
if tipo_hamburguesa == "clasica":
    print("Ingredientes extra disponibles:")
    print("- Queso Idiazabal")
    print("- Bacon")
    print("- Huevo")
    ingrerdiente_extra = input("Por favor, elija un ingrediente extra: ").strip().lower()
elif tipo_hamburguesa == "vegana":
    print("Ingredientes extra disponibles:")
    print("- Tofu")
    print("- Cebolla caramelizada")
    ingrerdiente_extra = input("Por favor, elija un ingrediente extra: ").strip().lower()
else:
    print("Tipo de hamburguesa no válido. Por favor, elija entre 'clásica' o 'vegana'.")
    ingrerdiente_extra = None

#imprimir que tipo de hamburguesa se ha elegido y cuales son sus ingredientes
if ingrerdiente_extra:
    print(f"Has elegido una hamburguesa {tipo_hamburguesa} con el ingrediente extra: {ingrerdiente_extra}.")
else:
    print("No se ha podido procesar tu pedido debido a un error en la elección de la hamburguesa.")
#fin