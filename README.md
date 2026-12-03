# Calculadora de interés compuesto continuo

Aplicación de consola (CLI) en Python que estima el **valor futuro** y la **ganancia** de una inversión mediante **capitalización continua**. Permite elegir una entidad financiera, ingresar una tasa efectiva anual propia o comparar todas las entidades configuradas con una tabla y una gráfica de barras.

Proyecto final de *Introducción a las Ciencias de la Computación y la Programación* (ICCP), Universidad Nacional de Colombia.

> **Aviso:** los resultados son estimaciones matemáticas. No constituyen una recomendación financiera. Las tasas de las entidades están **codificadas en el programa** y pueden no estar vigentes (ver [Limitaciones](#limitaciones)).

## Contenido

- [Funcionalidades](#funcionalidades)
- [Modelo matemático](#modelo-matemático)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Requisitos e instalación](#requisitos-e-instalación)
- [Ejecución y uso](#ejecución-y-uso)
- [Validación de entradas](#validación-de-entradas)
- [Ejemplo de ejecución](#ejemplo-de-ejecución)
- [Pruebas manuales](#pruebas-manuales)
- [Limitaciones](#limitaciones)
- [Uso de inteligencia artificial y referencias](#uso-de-inteligencia-artificial-y-referencias)
- [Equipo](#equipo)

## Funcionalidades

- Calcula valor futuro y ganancia con capitalización continua.
- Seis entidades financieras con tasa efectiva anual (E.A.) configurada.
- Opción de **tasa E.A. personalizada**.
- **Comparación** de todas las entidades con el mismo capital y plazo, en tabla y gráfica de barras (`matplotlib`).
- Navegación con los comandos `volver` y `salir` en los prompts correspondientes.
- Validación de entradas con mensajes de error y nueva solicitud del dato.
- Pantalla de bienvenida (logo ASCII) ajustada al ancho de la consola (`shutil`, `textwrap`).
- Cálculo de `e` y `ln` **implementados a mano** (serie de Taylor y serie de logaritmo), con recursión.

## Modelo matemático

La tasa efectiva anual se convierte a decimal y luego a su **tasa continua equivalente**:

```text
r_EA       = tasa_EA (%) / 100
r_continua = ln(1 + r_EA)
t          = meses / 12
```

El valor futuro y la ganancia son:

```text
valor_futuro = capital_inicial * e ** (r_continua * t)
ganancia     = valor_futuro - capital_inicial
```

Como `e^(ln(1+r_EA)·t) = (1+r_EA)^t`, la tasa continua equivalente reproduce exactamente la tasa efectiva anual al cabo de un año.

### Aproximaciones numéricas

| Función | Método | Detalle |
|---|---|---|
| `factorial_rec(k)` | Recursión | `k! = k·(k-1)!`; error si `k < 0`. |
| `aproximar_e_taylor_rec(k=20)` | Serie de Taylor, recursiva | `e ≈ Σ 1/n!` para `n = 0..k`. |
| `aproximar_ln(x, n=100)` | Serie de la `atanh` | `ln(x) = 2·Σ z^(2k+1)/(2k+1)`, con `z=(x-1)/(x+1)`; error si `x ≤ 0`. |
| `valor_futuro(...)` | Combina lo anterior | Aplica `P·e^(r·t)`. |

### Ejemplo de verificación

Capital `$1.000.000`, tasa `12 % E.A.`, plazo `12 meses`:

```text
r_continua = ln(1.12) ≈ 0.113329
t = 1
valor_futuro ≈ 1.000.000 · 1.12 = $1.120.000,00
ganancia     ≈ $120.000,00
```

## Estructura del proyecto

```text
.
├── main.py        # Lógica, cálculo, validación de entradas y flujo CLI
├── grafica.py     # Gráfica de barras de ganancias por entidad (matplotlib)
└── README.md
```

| Archivo / función | Responsabilidad |
|---|---|
| `main.py` · `diccionario()` | Entidades y tasas E.A. configuradas. |
| `main.py` · `leer_entrada()` | Lee texto y reconoce `volver` / `salir` mediante centinelas. |
| `main.py` · `seleccionar_tasa()` | Menú de entidades (1–6), tasa propia (7) y comparación (8). |
| `main.py` · `valor_futuro()` | Cálculo del valor futuro (sin entrada ni impresión). |
| `main.py` · `comparar_bancos()` | Imprime la tabla y devuelve `(nombres, ganancias)`. |
| `grafica.py` · `graficar_bancos()` | Dibuja las ganancias que recibe; no calcula ni guarda archivos. |

Los datos de la gráfica viajan como **dos listas paralelas** (`nombres`, `ganancias`), de modo que `grafica.py` solo presenta y `main.py` solo calcula y coordina.

## Requisitos e instalación

- Python 3.8 o superior.
- `matplotlib` (solo para la gráfica de comparación).
- `shutil` y `textwrap` forman parte de la biblioteca estándar.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install matplotlib
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install matplotlib
```

## Ejecución y uso

```bash
python main.py
```

En Windows también: `py main.py`.

1. Ingresa el **capital inicial**.
2. Elige una opción:
   - **1 a 6:** entidad financiera.
   - **7:** tasa efectiva anual personalizada.
   - **8:** comparar todas las entidades.
3. Ingresa el **plazo en meses**.
4. Consulta el valor futuro y la ganancia (o la tabla comparativa).
5. En la comparación se abre la gráfica; ciérrala para terminar.

**Comandos:** en los prompts secundarios escribe `volver` para regresar al inicio del flujo (al capital) o `salir` para cerrar. En el primer prompt solo está disponible `salir`.

> Después de mostrar un resultado, el programa prosigue para otra simulación, sin necesidad de ejecutar de nuevo.

## Validación de entradas

| Dato | Regla | Si no cumple |
|---|---|---|
| Capital inicial | Numérico, `≥ 0` | Error y se solicita de nuevo. |
| Tasa E.A. personalizada | Numérica, `≥ 0` | Error y se solicita de nuevo. |
| Plazo | Entero, `≥ 0` | Error y se solicita de nuevo. |
| Opción del menú | `1`–`8` | Error y se solicita de nuevo. |

Se acepta el valor `0` (solo se rechazan negativos).

## Ejemplo de ejecución

```text
Capital: 1000000
Opción: 7  ->  Tasa E.A. (%): 12
Plazo (meses): 12

Valor futuro:  $1,120,000.00
Ganancia:      $120,000.00
```

## Pruebas manuales

| # | Entrada | Resultado esperado |
|---|---|---|
| 1 | Capital `1000000`, tasa `12`, plazo `12` | VF ≈ `$1,120,000.00` |
| 2 | Capital `1000000`, tasa `12`, plazo `6` | VF ≈ `$1,058,300.52` (`√1.12`) |
| 3 | Capital `1000000`, Bancolombia (11,98 %), plazo `12` | Ganancia ≈ `$119,800.00` |
| 4 | Plazo `0` | VF = capital, ganancia `0` |
| 5 | Capital `abc` o `-5` | Mensaje de error y se repite el prompt |
| 6 | Plazo `2.5` o `-3` | Mensaje de error y se repite el prompt |
| 7 | `volver` en la selección, tasa o plazo | Regresa al ingreso del capital |
| 8 | `salir` en cualquier prompt | El programa termina sin error |
| 9 | Opción 8 | Tabla con 6 filas y gráfica con 6 barras |

## Limitaciones

- Las **tasas están fijas en el código**, sin fuente ni fecha de consulta verificadas. Antes de presentarlas como vigentes, hay que documentar fuente y fecha.
- Se supone una **tasa constante** durante todo el plazo.
- `aproximar_ln` usa 100 términos: con tasas extremadamente altas (`z` cercano a 1) la aproximación pierde precisión.
- No se guardan resultados ni gráficas en archivos de manera automática o como parte del flujo persé.
- La tabla comparativa conserva el orden de las entidades; no ordena ni recomienda la mejor.

## Uso de inteligencia artificial y referencias

- **Herramientas de IA usadas:** Copilot, para redacción de documentación, revisión de código, sugerencias de pruebas. Especialmente se uso IA como apoyo para aproximar el logaritmo natural y convertir la tasa efectiva anual a una tasa continua equivalente. Después se aplica esa tasa en la fórmula del valor futuro. Aunque el usuario ingresa el plazo en meses, se convierte a años para que coincida con la unidad anual de la tasa.

- **Qué se aceptó, se modificó o se descartó:** se aceptó `aproximar_ln()`. Se incorporaron `factorial_rec()` y `aproximar_e_taylor_rec()` al cálculo, y se trasladó el manejo de `ValueError` a cada entrada.

-  Función `aproximar_ln(x, n=100)` (apoyo de la IA).**
Para calcular el logaritmo natural necesario en esa conversión se añadió `aproximar_ln(x, n=100)`. La función aproxima ln(x) mediante una serie, sin usar el módulo `math`. 

- Referencias técnicas: documentación de Python, `matplotlib`, serie de Taylor de `e^x`, serie de `ln(x)` mediante `atanh`. Fuente y fecha de las tasas: `2026`.

## Equipo

| Integrante | Rol principal |
|---|---|
| `Duban Antonio Rincón Pérez`| `[Cálculo y reglas matemáticas]` |
| `Juan Sebastian Diaz Muñoz` | `[Flujo CLI y navegación]` |
| `José David Moyano Salazar` | `Pruebas, control de calidad (QA) y experiencia de usuario en la CLI` |

El detalle de las contribuciones y su relación con el historial de commits está en el **reporte técnico**.