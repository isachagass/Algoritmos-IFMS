def inverter(texto):

    if texto == "":
        return ""

    return inverter(texto[1:]) + texto[0]

print(inverter("arroz"))