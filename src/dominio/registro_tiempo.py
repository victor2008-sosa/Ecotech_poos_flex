from datetime import datetime


class RegistroTiempo:
    def __init__(
        self,
        empleado_id: int,
        fecha: str,
        horas: float,
        descripcion: str,
        id: int | None = None,
    ):
        self.__id = None
        if id is not None:
            self.id = id
        self.empleado_id = empleado_id
        self.fecha = fecha
        self.horas = horas
        self.descripcion = descripcion

    @property
    def id(self) -> int | None:
        return self.__id

    @id.setter
    def id(self, valor: int | None):
        if valor is not None and (not isinstance(valor, int) or valor <= 0):
            raise ValueError("El ID debe ser un entero positivo.")
        self.__id = valor

    @property
    def empleado_id(self) -> int:
        return self.__empleado_id

    @empleado_id.setter
    def empleado_id(self, valor: int):
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("El ID del empleado debe ser un entero positivo.")
        self.__empleado_id = valor

    @property
    def fecha(self) -> str:
        return self.__fecha

    @fecha.setter
    def fecha(self, valor: str):
        self.__fecha = self.validar_fecha(valor)

    @property
    def horas(self) -> float:
        return self.__horas

    @horas.setter
    def horas(self, valor: float):
        self.__horas = self.validar_horas(valor)

    @property
    def descripcion(self) -> str:
        return self.__descripcion

    @descripcion.setter
    def descripcion(self, valor: str):
        self.__descripcion = self.validar_descripcion(valor)

    @staticmethod
    def validar_fecha(valor: str) -> str:
        fecha_limpia = valor.strip()
        try:
            datetime.strptime(fecha_limpia, "%Y-%m-%d")
        except ValueError:
            raise ValueError("La fecha debe tener formato AAAA-MM-DD (ej: 2026-11-27).")
        return fecha_limpia

    @staticmethod
    def validar_horas(valor: float) -> float:
        try:
            horas_num = float(valor)
        except (TypeError, ValueError):
            raise ValueError("Las horas deben ser un valor numérico.")
        if horas_num <= 0 or horas_num > 24:
            raise ValueError("Las horas deben ser mayores a 0 y máximo 24.")
        return round(horas_num, 2)

    @staticmethod
    def validar_descripcion(valor: str) -> str:
        texto = valor.strip()
        if len(texto) < 3:
            raise ValueError("La descripción debe tener al menos 3 caracteres.")
        return texto

    def __str__(self) -> str:
        return (
            f"ID {self.id} | Emp ID: {self.empleado_id} | "
            f"{self.fecha} | {self.horas} hrs | {self.descripcion}"
        )