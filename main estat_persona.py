# Determina l'estat de diferents edats
# Defineix estat_persona(edat).
# Per les edats [12, 25, 70], crida la funció i imprimeix quin estat retorna.

from estat_persona import estat_persona

estat, descripcio = estat_persona(70)

print(estat)
print(descripcio)

print(estat_persona(15))
print(estat_persona(30))
print(estat_persona(70))