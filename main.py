import shutil
import textwrap
from grafica import graficar_bancos

LOGO = r"""
+-----------------------------------------------------------+
|                  INTERÉS COMPUESTO                        |
|                    CALCULADORA CLI                        |
|                                                           |
|   +---------------------+                        *        |
|   | P * e^(r_cont * t)  |                    *   |        |
|   |      $   %   =      |                *   |   |        |
|   +---------------------+            *   |   |   |        |
|                               ___|___|___|___|___|        |
|                                     CRECIMIENTO           |
+-----------------------------------------------------------+
"""

def diccionario():
    """Diccionario con las tasas efectivas anuales de los bancos."""
    entidades = {
        "1": {"nombre": "Bancolombia", "tasa_ea": 11.98},
        "2": {"nombre": "Davivienda", "tasa_ea": 11.70},
        "3": {"nombre": "Banco de Bogota", "tasa_ea": 12.31},
        "4": {"nombre": "Banco de Occidente", "tasa_ea": 12.57},
        "5": {"nombre": "Banco Popular", "tasa_ea": 11.74},
        "6": {"nombre": "AV Villas", "tasa_ea": 12.89}
    }

    return entidades


def factorial_rec(k):
    """Calcula el factorial de forma recursiva."""
    if k < 0:
        raise ValueError("k debe ser mayor o igual que 0.")

    if k == 0 or k == 1:
        return 1

    return k * factorial_rec(k - 1)


def aproximar_e_taylor_rec(k=20):
    """Aproxima el numero e mediante la serie de Taylor."""
    if k < 0:
        raise ValueError("k debe ser mayor o igual que 0.")

    if k == 0:
        return 1.0

    return (
        1 / factorial_rec(k)
        + aproximar_e_taylor_rec(k - 1)
    )

# Referencia: aproximación de ln(x) mediante la serie
# ln(x) = 2 * sum(z**(2k + 1) / (2k + 1)), con z = (x - 1) / (x + 1).
# Implementación elaborada con apoyo de GitHub Copilot.
def aproximar_ln(x, n=100):
    """Aproxima el logaritmo natural mediante una serie."""
    if x <= 0:
        raise ValueError("x debe ser mayor que 0.")

    z = (x - 1) / (x + 1)
    suma = 0

    for k in range(n):
        suma += (z ** (2 * k + 1)) / (2 * k + 1)

    return 2 * suma

# Referencia: fórmula de capitalización continua VF = P * e**(r_cont * t),
# con r_cont = ln(1 + tasa_EA) y t expresado en años.
# Implementación elaborada con apoyo de GitHub Copilot.
def valor_futuro(capital_inicial, tasa_ea_pct, meses):
    """Calcula el valor futuro mediante capitalizacion continua."""

    e = aproximar_e_taylor_rec(20)

    tasa_ea = tasa_ea_pct / 100
    tasa_continua = aproximar_ln(1 + tasa_ea)

    tiempo = meses / 12

    return capital_inicial * (e ** (tasa_continua * tiempo))


def comparar_bancos(capital_inicial, meses):
    """Compara las ganancias de todos los bancos."""

    entidades = diccionario()

    nombres = []
    ganancias = []

    print("\nComparacion de bancos:")
    print(
        f"{'Banco':<20} {'Tasa E.A.':<15} "
        f"{'Valor futuro':<18} {'Ganancia':<15}"
    )

    for datos in entidades.values():
        banco = datos["nombre"]
        tasa_ea = datos["tasa_ea"]

        vf = valor_futuro(capital_inicial, tasa_ea, meses)
        ganancia = vf - capital_inicial

        print(
            f"{banco:<20} {tasa_ea:<15.4f} "
            f"${vf:<17.2f} ${ganancia:<14.2f}"
        )

        nombres.append(banco)
        ganancias.append(ganancia)   

    print("\nSe generará un gráfico comparativo de las ganancias por entidad financiera.")
    print("\nCierre la ventana del gráfico para continuar...")

    return nombres, ganancias


VOLVER = "__VOLVER__"
SALIR = "__SALIR__"


def leer_entrada(mensaje, permitir_volver=True):
    """Lee datos y permite regresar o salir del programa."""

    opciones = (
        "Escribe «volver» para regresar al menu principal "
        "o «salir» para cerrar la calculadora."
        if permitir_volver
        else "Escribe «salir» para cerrar la calculadora."
    )

    mensaje = mensaje.rstrip()

    if mensaje.endswith(":"):
        mensaje = mensaje[:-1]

    respuesta = input(
        f"{mensaje} ({opciones}): "
    ).strip()

    if respuesta.casefold() == "salir":
        return SALIR

    if permitir_volver and respuesta.casefold() == "volver":
        return VOLVER

    return respuesta


def seleccionar_tasa():
    """Permite seleccionar un banco, todos o una tasa personalizada."""

    entidades = diccionario()

    print("\n===== SELECCIÓN DE ENTIDAD FINANCIERA =====")

    for opcion, datos in entidades.items():
        print(
            f"{opcion}. {datos['nombre']} "
            f"- Tasa E.A.: {datos['tasa_ea']}%"
        )

    print("7. Otros (Ingresar tasa efectiva anual manualmente)")
    print("8. Calcular con todos los bancos")

    while True:
        opcion = leer_entrada("\nSeleccione una opción: ")

        if opcion in (VOLVER, SALIR):
            return opcion

        if opcion in entidades:
            banco = entidades[opcion]["nombre"]
            tasa_ea = entidades[opcion]["tasa_ea"]

            print(f"\nEntidad seleccionada: {banco}")
            print(f"Tasa efectiva anual: {tasa_ea}%")

            return tasa_ea

        elif opcion == "7":
            while True:
                entrada_tasa = leer_entrada(
                    "\nIngrese la tasa efectiva anual (%)"
                )

                if entrada_tasa in (VOLVER, SALIR):
                    return entrada_tasa

                try:
                    tasa = float(entrada_tasa)

                    if tasa < 0:
                        print("La tasa no puede ser negativa.")
                        continue

                    return tasa

                except ValueError:
                    print("Ingrese una tasa numérica válida.")

        elif opcion == "8":
            return "todos"

        else:
            print("Opción no válida. Intente nuevamente.")

VOLVER = "__VOLVER__"
SALIR = "__SALIR__"
def leer_entrada(mensaje, permitir_volver=True):
    opciones = (
        "Escribe «volver» para regresar al menú principal o «salir» para cerrar la calculadora."
        if permitir_volver
        else "Escribe «salir» para cerrar la calculadora."
    )

    mensaje = mensaje.rstrip()
    if mensaje.endswith(":"):
        mensaje = mensaje[:-1]

    respuesta = input(f"{mensaje} ({opciones}): ").strip()

    if respuesta.casefold() == "salir":
        return SALIR

    if permitir_volver and respuesta.casefold() == "volver":
        return VOLVER

    return respuesta

def main():
    print(LOGO)
    while True:      
        print("                             |")
        print("                             |")
        print("============================================================")
        print("$================ CALCULADORA DE INVERSIÓN ================$")
        print("============================================================\n")


        bienvenida = (
            "Bienvenido a la calculadora de inversión. "
            "Este programa le permitira calcular el valor "
            "futuro de su inversión mediante capitalización "
            "continua y comparar diferentes entidades financieras."
        )

        ancho = shutil.get_terminal_size(
            fallback=(80, 24)
        ).columns

        print(textwrap.fill(bienvenida, width=ancho))

        while True:
            entrada_capital = leer_entrada(
                "\nIngrese el monto inicial",
                permitir_volver=False
            )

            if entrada_capital == SALIR:
                return

            try:
                capital_inicial = float(entrada_capital)

            except ValueError:
                print("Error: ingrese un monto numérico válido.")
                continue

            if capital_inicial < 0:
                print("Error: el capital no puede ser negativo.")
                continue

            break

        tasa_ea = seleccionar_tasa()

        if tasa_ea == VOLVER:
            continue

        if tasa_ea == SALIR: 
            return

        while True:
            entrada_meses = leer_entrada(
                "\nIngrese la cantidad de meses"
            )

            if entrada_meses == VOLVER:
                break

            if entrada_meses == SALIR:
                return

            try:
                meses = int(entrada_meses)

            except ValueError:
                print("Error: ingrese una cantidad de meses numérica entera.")
                continue

            if meses < 0:
                print("Error: los meses no pueden ser negativos.")
                continue

            break

        if entrada_meses == VOLVER:
            continue

        # Calcular con todos los bancos.
        if tasa_ea == "todos":
            nombres, ganancias = comparar_bancos(
                capital_inicial,
                meses
            )

            graficar_bancos(nombres, ganancias)

            print("\n=====¡GRACIAS POR UTILIZAR LA CALCULADORA!=====")
            print("                         |")
            print("                         |")
            print("                         |\n")
            continue

        # Calculo individual.
        vf = valor_futuro(
            capital_inicial,
            tasa_ea,
            meses
        )

        print("\n===== RESULTADO DE LA INVERSIÓN =====\n")
        print(f"Capital inicial: ${capital_inicial:,.2f}")
        print(f"Tasa efectiva anual: {tasa_ea:.4f}%")
        print(f"Tiempo: {meses} meses")
        print(f"Valor futuro estimado: ${vf:,.2f}")
        print(
            f"Rendimiento estimado: "
            f"${vf - capital_inicial:,.2f}"
        )
        print("\n=====¡GRACIAS POR UTILIZAR LA CALCULADORA!=====")
        print("                         |")
        print("                         |")
        print("                         |\n")

        continue

if __name__ == "__main__":
    main()
