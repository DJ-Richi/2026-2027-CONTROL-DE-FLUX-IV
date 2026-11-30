#Comprova si diferents nombres són parells
# Defineix es_parell(numero).

# Per cada número de la llista [1, 2, 3, 4, 5, 6], crida la funció i imprimeix:
#"El número X és parell: True/False"

from es_parell import es_parell

llista = [1,2,3,4,5,6]

for i in llista:
    if(es_parell(i) == True):
        print ("Es parell")

    else:
        print ("Es senar")