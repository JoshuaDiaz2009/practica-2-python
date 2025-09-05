# Metodo split()
frase = input ("Ingresa una frase:")
print ("Frase original:", frase)
palabras = frase.split()
print ("lista de palabras:", palabras)
# Metodo upper()
lista = frase.split()
for i in lista:

     print (i.upper())

# Metodo lower()
print ("Frase en minusculas:", frase.lower())

# Metodo count()
buscar = input ("la palabra que quieres contar:")
count = frase.count(buscar)
print ("la palabra", buscar, "aparece", count, "veces")

# Metodo replace()
reemplazar = input ("la frase que quieres reemplazar:")
nueva = input ("la nueva frase:")
frase_nueva = frase.replace(reemplazar, nueva)
print ("Frase remplazada:", frase_nueva)
