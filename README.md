# Aprender Python

Repositorio de ejemplos independientes para practicar los fundamentos de Python, organizados por tema en orden de aprendizaje. Cada archivo muestra un concepto con código ejecutable y salida por consola, sin dependencias externas.

## Requisitos

- **Python 3.10 o superior** (necesario para `match` en `control_flujo_match.py`). Esta carpeta se probó con Python 3.13.5.
- Sin paquetes de terceros: solo se usa la biblioteca estándar (p. ej. `random`).

Comprueba tu versión con:

```bash
python3 --version
```

## Cómo ejecutar

Desde la carpeta del proyecto, ejecuta cualquier archivo indicando su ruta por tema:

```bash
python3 01_fundamentos/sintaxis_basica.py
python3 06_control_de_flujo/bucleFor.py
```

Los archivos son independientes: puedes ejecutar uno solo, en cualquier orden. Para el ejemplo de módulos, ejecuta `main.py`, que importa las funciones definidas en `operaciones.py`:

```bash
python3 07_modularisacion_de_codigo/modulos/main.py
```

El proyecto final es interactivo (pide por consola qué producto quieres), así que ejecútalo desde la raíz del proyecto:

```bash
python3 projecto_final/MaquinaDeCafe.py
```

## Estructura del proyecto

```
.
├── 01_fundamentos/
│   ├── sintaxis_basica.py
│   ├── asignaciones_multiples.py
│   └── valor_none.py
├── 02_tipos_de_datos/
│   ├── numeros_y_aleatorios.py
│   └── booleanos.py
├── 03_operadores/
│   ├── operadores_aritmeticos.py
│   ├── operadores_asignacion.py
│   └── operadores_comparacion.py
├── 04_cadenas_de_texto/
│   ├── cadenas_texto.py
│   └── manipulacion_strings.py
├── 05_estructuras_de_datos/
│   ├── estructuras_datos.py
│   ├── listas.py
│   ├── tuplas.py
│   ├── conjuntos.py
│   └── diccionario.py
├── 06_control_de_flujo/
│   ├── control_flujo_if.py
│   ├── control_flujo_match.py
│   ├── bucleFor.py
│   └── bucle_while.py
├── 07_modularisacion_de_codigo/
│   ├── funciones.py
│   ├── lambda.py
│   └── modulos/
│       ├── main.py
│       └── operaciones.py
├── Manejo_de_Errores_y_Archivos/
│   ├── try_exect.py
│   └── manejo_De_archivos/
│       ├── manejo_archivos.py
│       └── archivo.txt
├── projecto_final/
│   ├── MaquinaDeCafe.py
│   ├── maquinaDeCafePeroConIa.py
│   ├── factura.txt
│   └── que hay que hacer?.md
└── README.md
```

## Contenido por tema

| Carpeta | Conceptos | Archivos |
|---|---|---|
| `01_fundamentos/` | Sintaxis básica, variables, asignaciones múltiples y encadenadas, valor `None` | `sintaxis_basica.py`, `asignaciones_multiples.py`, `valor_none.py` |
| `02_tipos_de_datos/` | Números y valores aleatorios con `random`; booleanos, `type()` e `isinstance()` | `numeros_y_aleatorios.py`, `booleanos.py` |
| `03_operadores/` | Operadores aritméticos, de asignación y de comparación | `operadores_aritmeticos.py`, `operadores_asignacion.py`, `operadores_comparacion.py` |
| `04_cadenas_de_texto/` | Creación y consulta de cadenas; manipulación de strings | `cadenas_texto.py`, `manipulacion_strings.py` |
| `05_estructuras_de_datos/` | Listas, tuplas, conjuntos (`add`, `update`, `union`, `intersection`, `difference`) y diccionarios (`keys`, `values`, `get`, `update`) | `estructuras_datos.py`, `listas.py`, `tuplas.py`, `conjuntos.py`, `diccionario.py` |
| `06_control_de_flujo/` | Condicionales `if` y `match`, bucles `for` y `while` con `break` | `control_flujo_if.py`, `control_flujo_match.py`, `bucleFor.py`, `bucle_while.py` |
| `07_modularisacion_de_codigo/` | Funciones (`def`, parámetros por defecto, `return`), funciones `lambda` y módulos propios | `funciones.py`, `lambda.py`, `modulos/main.py`, `modulos/operaciones.py` |
| `Manejo_de_Errores_y_Archivos/` | Manejo de excepciones con `try`/`except`/`finally`; lectura y escritura de archivos con `open`, `with` y modos `r`/`w` | `try_exect.py`, `manejo_De_archivos/manejo_archivos.py` |
| `projecto_final/` | Proyecto integrador: máquina de café con menú en diccionario, `input()`, cálculo de IVA y registro de pedidos en `factura.txt`; dos versiones (básica y con `pathlib.Path`) | `MaquinaDeCafe.py`, `maquinaDeCafePeroConIa.py`, `factura.txt`, `que hay que hacer?.md` |

## Ruta de aprendizaje sugerida

1. **Fundamentos** (`01_`): cómo se escribe y asigna en Python.
2. **Tipos de datos** (`02_`): números, aleatoriedad y booleanos.
3. **Operadores** (`03_`): operar y comparar valores.
4. **Cadenas de texto** (`04_`): trabajar con el tipo más usado al leer/escribir datos.
5. **Estructuras de datos** (`05_`): guardar colecciones de valores.
6. **Control de flujo** (`06_`): decidir y repetir con `if`, `match`, `for` y `while`.
7. **Modularización** (`07_`): reutilizar código con funciones, `lambda` y módulos.
8. **Errores y archivos** (`Manejo_de_Errores_y_Archivos/`): capturar excepciones y leer/escribir archivos.
9. **Proyecto final** (`projecto_final/`): integrar todo lo anterior en una máquina de café que registra pedidos.

## Notas

- Algunos fragmentos están comentados a propósito (por ejemplo, eliminar elementos de un diccionario en `diccionario.py` o las llamadas a `saludar()` en `funciones.py`): descoméntalos para probar el comportamiento.
- Los conjuntos no admiten elementos duplicados: en `conjuntos.py`, `"mango"` aparece dos veces en la definición pero una sola en el resultado.
- Al ejecutar `modulos/main.py` se genera una carpeta `__pycache__/` junto a `operaciones.py`; es un artefacto automático de Python y no forma parte de los ejemplos.
- `manejo_De_archivos/manejo_archivos.py` abre `archivo.txt` por ruta relativa, así que ejecútalo desde su propia carpeta: `python3 manejo_De_archivos/manejo_archivos.py` dentro de `Manejo_de_Errores_y_Archivos/`. El modo `"w"` sobrescribe el contenido del archivo en cada ejecución.
- `projecto_final/MaquinaDeCafe.py` usa rutas relativas (`projecto_final/factura.txt`), así que ejecútalo desde la raíz del proyecto: `python3 projecto_final/MaquinaDeCafe.py`. `maquinaDeCafePeroConIa.py` resuelve la ruta con `pathlib.Path(__file__).parent`, por lo que funciona desde cualquier carpeta. Ambos abren `factura.txt` en modo `"a"`, así que cada pedido agrega una línea nueva sin borrar las anteriores.
