from dominio.registro_tiempo import RegistroTiempo
from persistencia.conexion import abrir_conexion, obtener_motor


class RegistroTiempoDAO:
    @staticmethod
    def _ph() -> str:
        return "?" if obtener_motor() == "sqlite" else "%s"

    @staticmethod
    def insertar(registro: RegistroTiempo) -> RegistroTiempo:
        ph = RegistroTiempoDAO._ph()
        sql = (
            f"INSERT INTO registro_tiempo (empleado_id, fecha, horas, descripcion) "
            f"VALUES ({ph}, {ph}, {ph}, {ph})"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(
                sql,
                (
                    registro.empleado_id,
                    registro.fecha,
                    registro.horas,
                    registro.descripcion,
                ),
            )
            conexion.commit()
            registro.id = cursor.lastrowid
            return registro
        finally:
            conexion.close()

    @staticmethod
    def listar() -> list[RegistroTiempo]:
        sql = (
            "SELECT id, empleado_id, fecha, horas, descripcion "
            "FROM registro_tiempo ORDER BY fecha DESC, id DESC"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql)
            filas = cursor.fetchall()
            return [
                RegistroTiempo(
                    id=fila[0],
                    empleado_id=fila[1],
                    fecha=fila[2],
                    horas=float(fila[3]),
                    descripcion=fila[4],
                )
                for fila in filas
            ]
        finally:
            conexion.close()

    @staticmethod
    def listar_por_empleado(empleado_id: int) -> list[RegistroTiempo]:
        ph = RegistroTiempoDAO._ph()
        sql = (
            f"SELECT id, empleado_id, fecha, horas, descripcion "
            f"FROM registro_tiempo WHERE empleado_id = {ph} "
            f"ORDER BY fecha DESC, id DESC"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (empleado_id,))
            filas = cursor.fetchall()
            return [
                RegistroTiempo(
                    id=fila[0],
                    empleado_id=fila[1],
                    fecha=fila[2],
                    horas=float(fila[3]),
                    descripcion=fila[4],
                )
                for fila in filas
            ]
        finally:
            conexion.close()

    @staticmethod
    def buscar_por_id(id_registro: int) -> RegistroTiempo | None:
        ph = RegistroTiempoDAO._ph()
        sql = (
            f"SELECT id, empleado_id, fecha, horas, descripcion "
            f"FROM registro_tiempo WHERE id = {ph}"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (id_registro,))
            fila = cursor.fetchone()
            if fila is None:
                return None
            return RegistroTiempo(
                id=fila[0],
                empleado_id=fila[1],
                fecha=fila[2],
                horas=float(fila[3]),
                descripcion=fila[4],
            )
        finally:
            conexion.close()

    @staticmethod
    def actualizar(registro: RegistroTiempo) -> int:
        ph = RegistroTiempoDAO._ph()
        sql = (
            f"UPDATE registro_tiempo "
            f"SET empleado_id = {ph}, fecha = {ph}, horas = {ph}, descripcion = {ph} "
            f"WHERE id = {ph}"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(
                sql,
                (
                    registro.empleado_id,
                    registro.fecha,
                    registro.horas,
                    registro.descripcion,
                    registro.id,
                ),
            )
            conexion.commit()
            return cursor.rowcount
        finally:
            conexion.close()

    @staticmethod
    def eliminar(id_registro: int) -> int:
        ph = RegistroTiempoDAO._ph()
        sql = f"DELETE FROM registro_tiempo WHERE id = {ph}"
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (id_registro,))
            conexion.commit()
            return cursor.rowcount
        finally:
            conexion.close()