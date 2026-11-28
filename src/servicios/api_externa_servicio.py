import re
import requests
from persistencia.conexion import abrir_conexion, obtener_motor


class ServicioExternoError(Exception):
    """Error controlado en el consumo de servicios externos."""


class ApiExternaServicio:
    TIMEOUT_SEGUNDOS = 8

    CODIGOS_WEATHER = {
        0: "Despejado",
        1: "Mayormente despejado",
        2: "Parcialmente nublado",
        3: "Nublado",
        45: "Niebla",
        48: "Niebla con escarcha",
        51: "Llovizna ligera",
        53: "Llovizna moderada",
        55: "Llovizna densa",
        61: "Lluvia débil",
        63: "Lluvia moderada",
        65: "Lluvia fuerte",
        80: "Chubascos ligeros",
        81: "Chubascos moderados",
        82: "Chubascos fuertes",
        95: "Tormenta eléctrica",
    }

    @staticmethod
    def validar_ciudad(ciudad: str) -> str:
        limpia = re.sub(r"\s+", " ", (ciudad or "").strip())
        if len(limpia) < 2 or len(limpia) > 80:
            raise ValueError("La ciudad debe tener entre 2 y 80 caracteres.")
        if not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñÜü\s\-'.]+", limpia):
            raise ValueError("La ciudad contiene caracteres no permitidos.")
        return limpia

    @staticmethod
    def validar_moneda(moneda: str) -> str:
        limpia = (moneda or "").strip().upper()
        if not re.fullmatch(r"[A-Z]{3}", limpia):
            raise ValueError("El código de moneda debe tener 3 letras (ej: USD, EUR, CLP).")
        return limpia

    @staticmethod
    def validar_monto(monto: float) -> float:
        try:
            valor = float(monto)
        except (TypeError, ValueError):
            raise ValueError("El monto debe ser un número válido.")
        if valor <= 0 or valor > 1_000_000_000:
            raise ValueError("El monto debe ser mayor a 0 y menor a 1.000.000.000.")
        return round(valor, 2)

    @staticmethod
    def _peticion_json(url: str, params: dict | None = None) -> dict:
        try:
            respuesta = requests.get(
                url,
                params=params,
                timeout=ApiExternaServicio.TIMEOUT_SEGUNDOS,
            )
        except requests.Timeout:
            raise ServicioExternoError("El servicio externo tardó demasiado en responder.")
        except requests.ConnectionError:
            raise ServicioExternoError("No se pudo establecer conexión con el servicio externo.")
        except requests.RequestException:
            raise ServicioExternoError("Ocurrió un error de red al consultar el servicio externo.")

        if respuesta.status_code == 404:
            raise ServicioExternoError("El recurso solicitado no fue encontrado (HTTP 404).")
        if respuesta.status_code >= 500:
            raise ServicioExternoError(
                f"El servicio externo presentó un fallo interno (HTTP {respuesta.status_code})."
            )
        if respuesta.status_code != 200:
            raise ServicioExternoError(
                f"Respuesta no exitosa del servicio externo (HTTP {respuesta.status_code})."
            )

        try:
            datos = respuesta.json()
        except ValueError:
            raise ServicioExternoError("La respuesta del servicio externo no tiene formato JSON válido.")

        if not isinstance(datos, dict):
            raise ServicioExternoError("Estructura de datos inesperada en la respuesta externa.")
        return datos

    @classmethod
    def consultar_clima(cls, ciudad: str) -> dict:
        ciudad_valida = cls.validar_ciudad(ciudad)

        geo_data = cls._peticion_json(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": ciudad_valida, "count": 1, "language": "es", "format": "json"},
        )
        resultados = geo_data.get("results") or []
        if not resultados:
            raise ServicioExternoError("No se encontraron datos geográficos para la ciudad indicada.")

        ubicacion = resultados[0]
        lat = ubicacion.get("latitude")
        lon = ubicacion.get("longitude")
        nombre_resuelto = ubicacion.get("name", ciudad_valida)
        pais = ubicacion.get("country", "")

        if lat is None or lon is None:
            raise ServicioExternoError("Coordenadas incompletas para consultar el clima.")

        clima_data = cls._peticion_json(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,relative_humidity_2m,weather_code",
                "timezone": "auto",
            },
        )
        actual = clima_data.get("current") or {}
        if "temperature_2m" not in actual or "relative_humidity_2m" not in actual:
            raise ServicioExternoError("Datos climáticos incompletos en la respuesta.")

        codigo = actual.get("weather_code", -1)
        estado = cls.CODIGOS_WEATHER.get(codigo, f"Código climático {codigo}")

        return {
            "ciudad": f"{nombre_resuelto} ({pais})".strip(),
            "temperatura_c": actual["temperature_2m"],
            "humedad_pct": actual["relative_humidity_2m"],
            "estado": estado,
        }

    @classmethod
    def consultar_tipo_cambio(cls, moneda_origen: str, moneda_destino: str, monto: float = 1.0) -> dict:
        origen = cls.validar_moneda(moneda_origen)
        destino = cls.validar_moneda(moneda_destino)
        monto_valido = cls.validar_monto(monto)

        if origen == destino:
            return {
                "origen": origen,
                "destino": destino,
                "tasa": 1.0,
                "monto_original": monto_valido,
                "monto_convertido": monto_valido,
            }

        data = cls._peticion_json(
            "https://api.frankfurter.app/latest",
            params={"from": origen, "to": destino},
        )
        tasas = data.get("rates") or {}
        if destino not in tasas:
            raise ServicioExternoError("No se encontró la moneda solicitada en el indicador económico.")

        tasa = float(tasas[destino])
        convertido = round(monto_valido * tasa, 2)

        return {
            "origen": origen,
            "destino": destino,
            "tasa": tasa,
            "monto_original": monto_valido,
            "monto_convertido": convertido,
            "fecha": data.get("date", ""),
        }

    @staticmethod
    def guardar_historial(tipo: str, parametro: str, resumen: str):
        ph = "?" if obtener_motor() == "sqlite" else "%s"
        sql = f"INSERT INTO consulta_externa (tipo, parametro, resumen) VALUES ({ph}, {ph}, {ph})"
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (tipo, parametro[:100], resumen[:255]))
            conexion.commit()
        finally:
            conexion.close()