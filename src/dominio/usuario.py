import bcrypt


class Usuario:
    ROLES_VALIDOS = ("administrador", "empleado")

    def __init__(
        self,
        username: str,
        rol: str = "empleado",
        password_hash: str = "",
        empleado_id: int | None = None,
        id: int | None = None,
    ):
        self.__id = None
        self.__empleado_id = None
        if id is not None:
            self.id = id
        self.username = username
        self.rol = rol
        self.__password_hash = password_hash
        if empleado_id is not None:
            self.empleado_id = empleado_id

    @property
    def id(self) -> int | None:
        return self.__id

    @id.setter
    def id(self, valor: int | None):
        if valor is not None and (not isinstance(valor, int) or valor <= 0):
            raise ValueError("El ID de usuario debe ser un entero positivo.")
        self.__id = valor

    @property
    def username(self) -> str:
        return self.__username

    @username.setter
    def username(self, valor: str):
        self.__username = self.validar_username(valor)

    @property
    def rol(self) -> str:
        return self.__rol

    @rol.setter
    def rol(self, valor: str):
        self.__rol = self.validar_rol(valor)

    @property
    def password_hash(self) -> str:
        return self.__password_hash

    @property
    def empleado_id(self) -> int | None:
        return self.__empleado_id

    @empleado_id.setter
    def empleado_id(self, valor: int | None):
        if valor is not None and (not isinstance(valor, int) or valor <= 0):
            raise ValueError("El ID de empleado vinculado debe ser un entero positivo.")
        self.__empleado_id = valor

    @staticmethod
    def validar_username(valor: str) -> str:
        limpio = valor.strip().lower()
        if len(limpio) < 3 or len(limpio) > 40:
            raise ValueError("El nombre de usuario debe tener entre 3 y 40 caracteres.")
        if any(ch.isspace() for ch in limpio):
            raise ValueError("El nombre de usuario no puede contener espacios.")
        return limpio

    @staticmethod
    def validar_rol(valor: str) -> str:
        rol_limpio = valor.strip().lower()
        if rol_limpio not in Usuario.ROLES_VALIDOS:
            raise ValueError("Rol inválido. Debe ser 'administrador' o 'empleado'.")
        return rol_limpio

    @staticmethod
    def validar_password_plana(password: str) -> str:
        if not isinstance(password, str) or len(password) < 6:
            raise ValueError("La contraseña debe tener al menos 6 caracteres.")
        return password

    def establecer_password(self, password_plana: str):
        valida = self.validar_password_plana(password_plana)
        salt = bcrypt.gensalt()
        self.__password_hash = bcrypt.hashpw(valida.encode("utf-8"), salt).decode("utf-8")

    def verificar_password(self, password_plana: str) -> bool:
        if not self.__password_hash or not password_plana:
            return False
        try:
            return bcrypt.checkpw(
                password_plana.encode("utf-8"),
                self.__password_hash.encode("utf-8"),
            )
        except ValueError:
            return False

    def __str__(self) -> str:
        vinculo = f" | Emp ID: {self.empleado_id}" if self.empleado_id else ""
        return f"Usuario #{self.id} | {self.username} | Rol: {self.rol}{vinculo}"