# /c:/Users/julia/OneDrive/Desktop/Organizador/EducacionIT/POO con IA Enero/otroRepositorio/prueba.py
# Juego simple Piedra, Papel o Tijera sin importar librerías externas

def normalizar(eleccion):
    e = eleccion.strip().lower()
    if e in ('piedra', 'p'):
        return 'piedra'
    if e in ('papel',):
        return 'papel'
    if e in ('tijera', 't', 'tijeras'):
        return 'tijera'
    return None

def elegir_computadora(texto_usuario, ronda):
    # Generador simple determinista sin librerías: suma de códigos + ronda
    opciones = ['piedra', 'papel', 'tijera']
    s = sum(ord(c) for c in texto_usuario) + ronda
    return opciones[s % 3]

def decidir(usr, comp):
    if usr == comp:
        return 'empate'
    reglas = {
        ('piedra', 'tijera'),
        ('papel', 'piedra'),
        ('tijera', 'papel'),
    }
    return 'usuario' if (usr, comp) in reglas else 'computadora'

def main():
    print("Piedra, Papel o Tijera — escribe 'salir' para terminar.")
    ronda = 0
    puntos_usr = 0
    puntos_comp = 0
    while True:
        entrada = input("Elige (piedra/papel/tijera): ")
        if entrada.strip().lower() in ('salir', 'q', 'exit'):
            print("Fin del juego. Puntos — Tú: {}, Computadora: {}".format(puntos_usr, puntos_comp))
            break
        elec_usr = normalizar(entrada)
        if not elec_usr:
            print("Entrada no válida. Intenta de nuevo.")
            continue
        ronda += 1
        elec_comp = elegir_computadora(entrada, ronda)
        resultado = decidir(elec_usr, elec_comp)
        if resultado == 'empate':
            print("Empate — ambos eligieron {}".format(elec_usr))
        elif resultado == 'usuario':
            puntos_usr += 1
            print("Ganaste! {} vence a {}.".format(elec_usr.capitalize(), elec_comp))
        else:
            puntos_comp += 1
            print("Perdiste. {} vence a {}.".format(elec_comp.capitalize(), elec_usr))
        print("Marcador — Tú: {} | Computadora: {}\n".format(puntos_usr, puntos_comp))

if __name__ == "__main__":
    main()