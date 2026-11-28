from dominio.empleado import Empleado
from dominio.usuario import Usuario
from persistencia.empleado_dao import EmpleadoDAO
from persistencia.usuario_dao import UsuarioDAO


class PermisoDenegadoError(PermissionError):
    """Se lanza cuando una sesión intenta acceder a una acción fuera de su rol."""


class AuthServicio:
    def __init__(self):
        self.__usuario_actual: Usuario | None = None

    @property
    def usuario_actual(self) -> Usuario | None:
        return self.__usuario_actual

    def esta_autenticado(self) -> bool:
        return self.__usuario_actual is not None

    def es_administrador(self) -> bool:
        return self.__usuario_actual is not None and self.__usuario_actual.rol == "administrador"

    def requerir_autenticacion(self) -> Usuario:
        if self.__usuario_actual is None:
            raise PermisoDenegadoError("Debes iniciar sesión para continuar.")
        return self.__usuario_actual

    def requerir_rol(self, *roles_permitidos: str) -> Usuario:
        usuario = self.requerir_autenticacion()
        normalizados = {r.strip().lower() for r in roles_permitidos}
        if usuario.rol not in normalizados:
            raise PermisoDenegadoError(
                f"Acceso denegado: tu rol '{usuario.rol}' no tiene permisos para esta opción."
            )
        return usuario

    def registrar_usuario(
        self,
        username: str,
        password: str,
        rol: str,
        nombre_empleado: str = "",
        correo_empleado: str = "",
    ) -> Usuario:
        existente = UsuarioDAO.buscar_por_username(username)
        if existente is not None:
            raise ValueError("Ese nombre de usuario ya está registrado.")

        usuario = Usuario(username=username, rol=rol)
        usuario.establecer_password(password)

        # Si se entregan datos de perfil o el rol es empleado, creamos/vinculamos ficha de empleado
        if nombre_empleado.strip() or correo_empleado.strip() or usuario.rol == "empleado":
            nombre_final = nombre_empleado.strip() or usuario.username
            correo_final = correo_empleado.strip() or f"{usuario.username}@ecotech.cl"
            empleado = Empleado(nombre=nombre_final, correo=correo_final)
            creado_emp = EmpleadoDAO.insertar(empleado)
            usuario.empleado_id = creado_emp.id

        return UsuarioDAO.insertar(usuario)

    def iniciar_sesion(self, username: str, password: str) -> Usuario:
        if not username.strip() or not password:
            raise ValueError("Debes ingresar usuario y contraseña.")

        usuario = UsuarioDAO.buscar_por_username(username)
        if usuario is None or not usuario.verificar_password(password):
            raise ValueError("Credenciales inválidas.")

        self.__usuario_actual = usuario
        return usuario

    def cerrar_sesion(self):
        self.__usuario_actual = None