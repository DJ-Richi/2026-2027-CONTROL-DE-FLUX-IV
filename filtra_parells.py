# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 01/12/2026
# Versió: 1
#
# Descripció: Escriu una funció filtra_parells(llista) que: Rebi una llista de nombres. Retorni una nova llista només amb els nombres parells.
# Especificacions del Programa: Funcio que quan la cridis mostri en un altre archiu la funcio.

def filtra_parells(llista):
    parells = []

    for nombre in llista:
        if nombre % 2 == 0:
            parells.append(nombre)

    return parells