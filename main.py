import shutil
import textwrap

from grafica import graficar_bancos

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

def comparar_bancos(capital_inicial, meses):
    entidades = diccionario()

    nombres = []
    ganancias = []

    print("\nComparación de bancos:")
    print(f"{'Banco':<20} {'Tasa mensual':<15} {'Valor futuro':<18} {'Ganancia':<15}")

    for datos in entidades.values():
        banco = datos["nombre"]
        tasa_ea = datos["tasa_ea"]

        tasa_mensual = ((1 + tasa_ea / 100) ** (1 / 12) - 1) * 100

        vf = valor_futuro(capital_inicial, tasa_mensual, meses)
        ganancia = vf - capital_inicial

        print(f"{banco:<20} {tasa_mensual:<15.4f} ${vf:<17.2f} ${ganancia:<14.2f}")

        nombres.append(banco)
        ganancias.append(ganancia)

    return nombres, ganancias

def seleccionar_tasa():
    """Permite seleccionar un banco, todos o una tasa personalizada."""

    entidades = diccionario()

    print("\n===== SELECCION DE ENTIDAD FINANCIERA =====")

    for opcion, datos in entidades.items():
        print(
            f"{opcion}. {datos['nombre']} "
            f"- Tasa E.A.: {datos['tasa_ea']}%"
        )

    print("7. Otros (Ingresar tasa mensual manualmente)")
    print("8. Calcular con todos los bancos")

    while True:
        opcion = input("\nSeleccione una opcion: ")

        if opcion in entidades:
            banco = entidades[opcion]["nombre"]
            tasa_ea = entidades[opcion]["tasa_ea"]

            tasa_mensual = (
                ((1 + tasa_ea / 100) ** (1 / 12) - 1) * 100
            )

            print(f"\nEntidad seleccionada: {banco}")
            print(f"Tasa efectiva anual: {tasa_ea}%")
            print(f"Tasa efectiva mensual: {tasa_mensual:.4f}%")

            return tasa_mensual

        elif opcion == "7":
            while True:
                try:
                    tasa = float(
                        input("Ingrese la tasa mensual (%): ")
                    )

                    if tasa < 0:
                        print("La tasa no puede ser negativa.")
                        continue

                    return tasa

                except ValueError:
                    print("Ingrese una tasa numerica valida.")

        elif opcion == "8":
            return "todos"

        else:
            print("Opcion no valida. Intente nuevamente.")

def valor_futuro(
    capital_inicial,
    tasa_mensual_pct,
    meses
):
    """Calcula el valor futuro con capitalizacion mensual."""

    tasa = tasa_mensual_pct / 100

    return capital_inicial * ((1 + tasa) ** meses)


def main():
    try:
        print("===== CALCULADORA DE INVERSION =====\n")
        bienvenida = (
            "Bienvenido a la calculadora de inversión. Este programa le permitirá "
            "calcular el valor futuro de su inversión en diferentes entidades financieras."
        )
        ancho = shutil.get_terminal_size(fallback=(80, 24)).columns
        print(textwrap.fill(bienvenida, width=ancho))

        capital_inicial = float(
            input("\nIngrese el monto inicial: ")
        )

        if capital_inicial < 0:
            print("\nError: el capital no puede ser negativo.")
            return

        tasa_mensual = seleccionar_tasa()

        meses = int(
            input("\nIngrese la cantidad de meses: ")
        )

        if meses < 0:
            print("Error: los meses no pueden ser negativos.")
            return

        # Opcion para calcular con todos los bancos
        if tasa_mensual == "todos":
            nombres, ganancias = comparar_bancos(capital_inicial, meses)
            graficar_bancos(nombres, ganancias)
            return

        # Calculo normal con un solo banco
        vf = valor_futuro(
            capital_inicial,
            tasa_mensual,
            meses
        )

        print("\n===== RESULTADO DE LA INVERSION =====\n")
        print(f"Capital inicial: ${capital_inicial:,.2f}")
        print(f"Tasa mensual: {tasa_mensual:.4f}%")
        print(f"Tiempo: {meses} meses")
        print(f"Valor futuro estimado: ${vf:,.2f}")
        print(
            f"Rendimiento estimado: "
            f"${vf - capital_inicial:,.2f}"
        )

    except ValueError:
        print("Error: ingrese valores numericos validos.")

if __name__ == "__main__":
    main()