from dominio.usuario import Usuario
from persistencia.conexion import abrir_conexion, obtener_motor


class UsuarioDAO:
    @staticmethod
    def _ph() -> str:
        return "?" if obtener_motor() == "sqlite" else "%s"

    @staticmethod
    def insertar(usuario: Usuario) -> Usuario:
        ph = UsuarioDAO._ph()
        sql = (
            f"INSERT INTO usuario (username, password_hash, rol, empleado_id) "
            f"VALUES ({ph}, {ph}, {ph}, {ph})"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(
                sql,
                (
                    usuario.username,
                    usuario.password_hash,
                    usuario.rol,
                    usuario.empleado_id,
                ),
            )
            conexion.commit()
            usuario.id = cursor.lastrowid
            return usuario
        finally:
            conexion.close()

    @staticmethod
    def buscar_por_username(username: str) -> Usuario | None:
        ph = UsuarioDAO._ph()
        limpio = username.strip().lower()
        sql = (
            f"SELECT id, username, password_hash, rol, empleado_id "
            f"FROM usuario WHERE username = {ph}"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (limpio,))
            fila = cursor.fetchone()
            if fila is None:
                return None
            return Usuario(
                id=fila[0],
                username=fila[1],
                password_hash=fila[2],
                rol=fila[3],
                empleado_id=fila[4],
            )
        finally:
            conexion.close()

    @staticmethod
    def vincular_empleado(usuario_id: int, empleado_id: int) -> int:
        ph = UsuarioDAO._ph()
        sql = f"UPDATE usuario SET empleado_id = {ph} WHERE id = {ph}"
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (empleado_id, usuario_id))
            conexion.commit()
            return cursor.rowcount
        finally:
            conexion.close()