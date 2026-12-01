# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 01/12/2026
# Versió: 1
#
# Descripció: Escriu una funció estat_persona(edat) que: Retorni "Menor d'edat", "Adult" o "Jubilat" segons l'edat. Torni tant l'estat com una descripció (return estat, descripcio).
# Especificacions del Programa: Funcio que quan la cridis mostri en un altre archiu la funcio.

def estat_persona(edat):
    if edat < 18:
        estat = "Menor d'edat"
        descripcio = "Té menys de 18 anys."
    elif edat < 65:
        estat = "Adult"
        descripcio = "Té entre 18 i 64 anys."
    else:
        estat = "Jubilat"
        descripcio = "Té 65 anys o més."

    return estat, descripcio