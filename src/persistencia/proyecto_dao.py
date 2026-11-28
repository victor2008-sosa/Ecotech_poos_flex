from dominio.proyecto import Proyecto
from persistencia.conexion import abrir_conexion, obtener_motor


class ProyectoDAO:
    @staticmethod
    def _ph() -> str:
        return "?" if obtener_motor() == "sqlite" else "%s"

    @staticmethod
    def insertar(proyecto: Proyecto) -> Proyecto:
        ph = ProyectoDAO._ph()
        sql = (
            f"INSERT INTO proyecto (nombre, descripcion, fecha_inicio) "
            f"VALUES ({ph}, {ph}, {ph})"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(
                sql,
                (proyecto.nombre, proyecto.descripcion, proyecto.fecha_inicio),
            )
            conexion.commit()
            proyecto.id = cursor.lastrowid
            return proyecto
        finally:
            conexion.close()

    @staticmethod
    def listar() -> list[Proyecto]:
        sql = (
            "SELECT id, nombre, descripcion, fecha_inicio "
            "FROM proyecto ORDER BY id ASC"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql)
            filas = cursor.fetchall()
            return [
                Proyecto(
                    id=fila[0],
                    nombre=fila[1],
                    descripcion=fila[2],
                    fecha_inicio=fila[3],
                )
                for fila in filas
            ]
        finally:
            conexion.close()

    @staticmethod
    def buscar_por_id(id_proyecto: int) -> Proyecto | None:
        ph = ProyectoDAO._ph()
        sql = (
            f"SELECT id, nombre, descripcion, fecha_inicio "
            f"FROM proyecto WHERE id = {ph}"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (id_proyecto,))
            fila = cursor.fetchone()
            if fila is None:
                return None
            return Proyecto(
                id=fila[0],
                nombre=fila[1],
                descripcion=fila[2],
                fecha_inicio=fila[3],
            )
        finally:
            conexion.close()

    @staticmethod
    def actualizar(proyecto: Proyecto) -> int:
        ph = ProyectoDAO._ph()
        sql = (
            f"UPDATE proyecto "
            f"SET nombre = {ph}, descripcion = {ph}, fecha_inicio = {ph} "
            f"WHERE id = {ph}"
        )
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(
                sql,
                (
                    proyecto.nombre,
                    proyecto.descripcion,
                    proyecto.fecha_inicio,
                    proyecto.id,
                ),
            )
            conexion.commit()
            return cursor.rowcount
        finally:
            conexion.close()

    @staticmethod
    def eliminar(id_proyecto: int) -> int:
        ph = ProyectoDAO._ph()
        sql = f"DELETE FROM proyecto WHERE id = {ph}"
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (id_proyecto,))
            conexion.commit()
            return cursor.rowcount
        finally:
            conexion.close()