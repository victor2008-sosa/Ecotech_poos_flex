from servicios.api_externa_servicio import ApiExternaServicio, ServicioExternoError
from servicios.autenti_servicio import AuthServicio, PermisoDenegadoError


def consultar_clima_proyecto():
    print("\n--- Consulta Climática para Planificación de Proyecto ---")
    ciudad = input("Ciudad del proyecto (ej: Santiago, Coquimbo, Madrid): ")
    try:
        info = ApiExternaServicio.consultar_clima(ciudad)
        print(f"Ubicación: {info['ciudad']}")
        print(f"Estado: {info['estado']}")
        print(f"Temperatura: {info['temperatura_c']} °C")
        print(f"Humedad relativa: {info['humedad_pct']}%")

        resumen = (
            f"{info['ciudad']}: {info['estado']}, "
            f"{info['temperatura_c']}°C, Humedad {info['humedad_pct']}%"
        )
        ApiExternaServicio.guardar_historial("CLIMA", ciudad.strip(), resumen)
    except ValueError as error:
        print(f"Entrada inválida: {error}")
    except ServicioExternoError as error:
        print(f"Aviso del servicio: {error}")
    except Exception:
        print("No se pudo completar la consulta climática.")


def consultar_cambio_pagos():
    print("\n--- Indicadores Económicos y Tipo de Cambio (Pagos Internacionales) ---")
    origen = input("Moneda origen (ej: USD, EUR, CLP): ")
    destino = input("Moneda destino (ej: CLP, USD, EUR): ")
    monto_str = input("Monto a calcular [1]: ").strip()

    try:
        monto = float(monto_str) if monto_str else 1.0
        info = ApiExternaServicio.consultar_tipo_cambio(origen, destino, monto)
        print(f"Par: {info['origen']} -> {info['destino']}")
        print(f"Tipo de cambio actual: 1 {info['origen']} = {info['tasa']} {info['destino']}")
        print(f"Monto convertido: {info['monto_original']} {info['origen']} = {info['monto_convertido']} {info['destino']}")

        resumen = (
            f"{info['monto_original']} {info['origen']} -> "
            f"{info['monto_convertido']} {info['destino']} (tasa {info['tasa']})"
        )
        ApiExternaServicio.guardar_historial("CAMBIO", f"{origen.strip().upper()}/{destino.strip().upper()}", resumen)
    except ValueError as error:
        print(f"Entrada inválida: {error}")
    except ServicioExternoError as error:
        print(f"Aviso del servicio: {error}")
    except Exception:
        print("No se pudo completar la consulta de tipo de cambio.")


def menu_servicios_externos(auth: AuthServicio):
    try:
        auth.requerir_autenticacion()
    except PermisoDenegadoError as error:
        print(error)
        return

    while True:
        auth.requerir_autenticacion()
        print("\n=== SERVICIOS EXTERNOS (CLIMA Y TIPO DE CAMBIO) ===")
        print("1. Consultar clima para proyecto")
        print("2. Consultar tipo de cambio y calcular pago")
        print("0. Volver")

        opcion = input("Opción: ").strip()
        if opcion == "1":
            consultar_clima_proyecto()
        elif opcion == "2":
            consultar_cambio_pagos()
        elif opcion == "0":
            break
        else:
            print("Opción inválida.")