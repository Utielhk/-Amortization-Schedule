# Simulador Bancario de Préstamos en Python

Programa de consola en Python que calcula la cuota mensual fija de un préstamo bajo el **sistema de amortización francés** y genera una tabla detallada mes a mes con el desglose de intereses, abono a capital y saldo restante.

## Características

- **Cálculo de cuota fija:** Determina el pago mensual constante a partir del monto, la tasa de interés anual y el plazo en meses.
- **Tabla de amortización alineada:** Muestra en consola las columnas `Mes | Cuota | Interés | Abono a Capital | Saldo Restante`, además del total de intereses y el costo total del préstamo.
- **Validación de entradas:** Evita cierres inesperados si el usuario ingresa texto o símbolos en lugar de números, y rechaza montos, tasas o plazos menores o iguales a cero.
- **Ajuste de redondeo:** Corrige posibles residuos decimales en la última cuota para asegurar que el saldo final sea exactamente `$0.00`.
- **Sin dependencias externas:** Funciona únicamente con la biblioteca estándar de Python.

## Requisitos

- Python 3.6 o superior.

## Uso

1. Guarda el código en un archivo llamado `Amortization-Schedule.py`.
2. Ejecuta el script desde tu terminal:

```bash
python Amortization-Schedule.py