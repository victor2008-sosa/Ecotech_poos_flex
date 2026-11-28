class Departamento:
    def __init__(self, nombre: str, descripcion: str = "", id: int | None = None):
        self.__id = None
        if id is not None:
            self.id = id
        self.nombre = nombre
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

    @staticmethod
    def validar_nombre(valor: str) -> str:
        nombre = valor.strip()
        if len(nombre) < 2:
            raise ValueError("El nombre del departamento debe tener al menos 2 caracteres.")
        return nombre

    @staticmethod
    def validar_descripcion(valor: str) -> str:
        return valor.strip()

    def __str__(self) -> str:
        detalle = f" - {self.descripcion}" if self.descripcion else ""
        return f"{self.id}: {self.nombre}{detalle}"