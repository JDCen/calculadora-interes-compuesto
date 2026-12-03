
import matplotlib.pyplot as plt


def graficar_bancos(nombres, ganancias):
    """Grafica las ganancias obtenidas en cada entidad."""

    colores_bancos = {
        "Bancolombia": "yellow",
        "Davivienda": "red",
        "Banco de Bogota": "orange",
        "Banco de Occidente": "blue",
        "Banco Popular": "green",
        "AV Villas": "white"
    }

    colores = [
        colores_bancos[nombre]
        for nombre in nombres
    ]

    plt.figure(figsize=(10, 6))

    plt.bar(
        nombres,
        ganancias,
        color=colores,
        edgecolor="black"
    )

    plt.title("Comparacion de ganancias por entidad")
    plt.xlabel("Entidad financiera")
    plt.ylabel("Ganancia ($)")

    plt.xticks(rotation=30, ha="right")

    plt.tight_layout()
    plt.show()
