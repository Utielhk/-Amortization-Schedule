def pedir_numero_positivo(mensaje, es_entero=False):
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = int(entrada) if es_entero else float(entrada)
            if valor <= 0:
                print("Error: El valor debe ser mayor a cero. Intenta de nuevo.\n")
                continue
            return valor
        except ValueError:
            tipo = "un número entero" if es_entero else "un número válido"
            print(f"Error: Entrada inválida. Por favor, ingresa {tipo}.\n")


def calcular_cuota_fija(monto, tasa_mensual, meses):
    return monto * (tasa_mensual * (1 + tasa_mensual) ** meses) / ((1 + tasa_mensual) ** meses - 1)


def generar_tabla_amortizacion(monto, tasa_anual, meses):
    tasa_mensual = (tasa_anual / 100) / 12
    cuota = calcular_cuota_fija(monto, tasa_mensual, meses)
    saldo = monto
    total_intereses = 0.0

    print("\n" + "=" * 78)
    print(f"{'TABLA DE AMORTIZACIÓN':^78}")
    print("=" * 78)
    print(
        f"{'Mes':>4} | {'Cuota':>14} | {'Interés':>14} | "
        f"{'Abono a Capital':>16} | {'Saldo Restante':>16}"
    )
    print("-" * 78)

    for mes in range(1, meses + 1):
        interes = saldo * tasa_mensual
        abono_capital = cuota - interes

        if mes == meses:
            abono_capital = saldo
            cuota_mes = abono_capital + interes
            saldo = 0.0
        else:
            cuota_mes = cuota
            saldo -= abono_capital

        total_intereses += interes

        print(
            f"{mes:>4} | ${cuota_mes:>13,.2f} | ${interes:>13,.2f} | "
            f"${abono_capital:>15,.2f} | ${saldo:>15,.2f}"
        )

    print("=" * 78)
    print(f"Total pagado en intereses: ${total_intereses:,.2f}")
    print(f"Costo total del préstamo:  ${monto + total_intereses:,.2f}")
    print("=" * 78)


def main():
    print("--- SIMULADOR BANCARIO DE PRÉSTAMOS ---\n")

    monto = pedir_numero_positivo("Ingresa el monto del préstamo ($): ")
    tasa_anual = pedir_numero_positivo("Ingresa la tasa de interés anual (%): ")
    meses = pedir_numero_positivo("Ingresa el plazo en meses: ", es_entero=True)

    generar_tabla_amortizacion(monto, tasa_anual, meses)


if __name__ == "__main__":
    main()