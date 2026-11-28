from datetime import datetime


class Proyecto:
    def __init__(
        self,
        nombre: str,
        descripcion: str,
        fecha_inicio: str,
        id: int | None = None,
    ):
        self.__id = None
        if id is not None:
            self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.fecha_inicio = fecha_inicio

    @property
    def id(self) -> int | None:
        return self.__id

    @id.setter
    def id(self, valor: int | None):
        if valor is not None and (not isinstance(valor, int) or valor <= 0):
            raise ValueError("El ID debe ser un entero positivo.")
        self.__id = valor

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str):
        self.__nombre = self.validar_nombre(valor)

    @property
    def descripcion(self) -> str:
        return self.__descripcion

    @descripcion.setter
    def descripcion(self, valor: str):
        self.__descripcion = self.validar_descripcion(valor)

    @property
    def fecha_inicio(self) -> str:
        return self.__fecha_inicio

    @fecha_inicio.setter
    def fecha_inicio(self, valor: str):
        self.__fecha_inicio = self.validar_fecha(valor)

    @staticmethod
    def validar_nombre(valor: str) -> str:
        nombre = valor.strip()
        if len(nombre) < 2:
            raise ValueError("El nombre del proyecto debe tener al menos 2 caracteres.")
        return nombre

    @staticmethod
    def validar_descripcion(valor: str) -> str:
        return valor.strip()

    @staticmethod
    def validar_fecha(valor: str) -> str:
        fecha_limpia = valor.strip()
        try:
            datetime.strptime(fecha_limpia, "%Y-%m-%d")
        except ValueError:
            raise ValueError("La fecha de inicio debe tener formato AAAA-MM-DD (ej: 2026-11-27).")
        return fecha_limpia

    def __str__(self) -> str:
        detalle = f" | {self.descripcion}" if self.descripcion else ""
        return f"ID {self.id} | {self.nombre} | Inicio: {self.fecha_inicio}{detalle}"