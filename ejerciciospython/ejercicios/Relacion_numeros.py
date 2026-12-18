#Crea un script que pida al usuario 3 números diferentes y le indique si alguno de ellos es la suma 
#de los otros dos. 

a = float(input("Introduce el primer número: "))
b = float(input("Introduce el segundo número: "))   
c = float(input("Introduce el tercer número: "))    

if a == b + c: 
    print( a, "es la suma de", b, "y", c)
elif b == a + c:
    print( b, "es la suma de", a, "y", c)
elif c == a + b:    
    print( c, "es la suma de", a, "y", b)
else:
    print("Ninguno de los números es la suma de los otros dos.")    
    