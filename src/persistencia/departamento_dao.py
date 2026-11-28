from dominio.departamento import Departamento
from persistencia.conexion import abrir_conexion, obtener_motor


class DepartamentoDAO:
    @staticmethod
    def _ph() -> str:
        return "?" if obtener_motor() == "sqlite" else "%s"

    @staticmethod
    def insertar(departamento: Departamento) -> Departamento:
        ph = DepartamentoDAO._ph()
        sql = f"INSERT INTO departamento (nombre, descripcion) VALUES ({ph}, {ph})"
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (departamento.nombre, departamento.descripcion))
            conexion.commit()
            departamento.id = cursor.lastrowid
            return departamento
        finally:
            conexion.close()

    @staticmethod
    def listar() -> list[Departamento]:
        sql = "SELECT id, nombre, descripcion FROM departamento ORDER BY id ASC"
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql)
            filas = cursor.fetchall()
            return [
                Departamento(id=fila[0], nombre=fila[1], descripcion=fila[2])
                for fila in filas
            ]
        finally:
            conexion.close()

    @staticmethod
    def buscar_por_id(id_departamento: int) -> Departamento | None:
        ph = DepartamentoDAO._ph()
        sql = f"SELECT id, nombre, descripcion FROM departamento WHERE id = {ph}"
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (id_departamento,))
            fila = cursor.fetchone()
            if fila is None:
                return None
            return Departamento(id=fila[0], nombre=fila[1], descripcion=fila[2])
        finally:
            conexion.close()

    @staticmethod
    def actualizar(departamento: Departamento) -> int:
        ph = DepartamentoDAO._ph()
        sql = f"UPDATE departamento SET nombre = {ph}, descripcion = {ph} WHERE id = {ph}"
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(
                sql,
                (departamento.nombre, departamento.descripcion, departamento.id),
            )
            conexion.commit()
            return cursor.rowcount
        finally:
            conexion.close()

    @staticmethod
    def eliminar(id_departamento: int) -> int:
        ph = DepartamentoDAO._ph()
        sql = f"DELETE FROM departamento WHERE id = {ph}"
        conexion = abrir_conexion()
        try:
            cursor = conexion.cursor()
            cursor.execute(sql, (id_departamento,))
            conexion.commit()
            return cursor.rowcount
        finally:
            conexion.close()