#Opciones del restaurante
Ensalada_mixta = 12 
Sopa_de_pescado = 10
Dorada_al_horno = 18
Arroz_al_curry = 14
Lasaña_de_carne = 15
Brownie_de_chocolate = 8
Helado = 6
Refrescos = 5.5
Café = 3.5
# Pedir al usuario que platos han comido
cantidad_ensalada_mixta = int(input("¿Cuántas ensaladas mixtas se han consumido? "))
cantidad_sopa_pescado = int(input("¿Cuántas sopas de pescado se han consumido? "))
cantidad_Dorada_al_horno = int(input("¿Cuántas doradas al horno se han consumido? "))
cantidad_arroz_al_curry = int(input("¿Cuántos arroces al curry se han consumido? "))
cantidad_lasaña_de_carne = int(input("¿Cuántas lasañas de carne se han consumido? "))
cantidad_brownie_de_chocolate = int(input("¿Cuántos brownies de chocolate se han consumido? "))
cantidad_helado = int(input("¿Cuántos helados se han consumido? "))
cantidad_refrescos = int(input("¿Cuántos refrescos se han consumido? "))
cantidad_café = int(input("¿Cuántos cafés se han consumido? "))

# Calcular el precio total
precio_total = cantidad_ensalada_mixta * Ensalada_mixta + \
cantidad_sopa_pescado * Sopa_de_pescado + \
cantidad_Dorada_al_horno * Dorada_al_horno + \
cantidad_arroz_al_curry * Arroz_al_curry + \
cantidad_lasaña_de_carne * Lasaña_de_carne + \
cantidad_brownie_de_chocolate * Brownie_de_chocolate + \
cantidad_helado * Helado + \
cantidad_refrescos * Refrescos + \
cantidad_café * Café

# Mostrar el precio total
print("El precio total es: ", precio_total, "euros")
