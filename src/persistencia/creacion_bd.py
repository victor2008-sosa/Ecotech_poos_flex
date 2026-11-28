from persistencia.conexion import abrir_conexion, obtener_motor


def crear_tablas():
    conexion = abrir_conexion()
    try:
        cursor = conexion.cursor()

        if obtener_motor() == "sqlite":
            sql_empleado = '''
                CREATE TABLE IF NOT EXISTS empleado (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    correo TEXT NOT NULL
                )
            '''
            sql_usuario = '''
                CREATE TABLE IF NOT EXISTS usuario (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    rol TEXT NOT NULL CHECK (rol IN ('administrador', 'empleado')),
                    empleado_id INTEGER,
                    FOREIGN KEY (empleado_id) REFERENCES empleado(id) ON DELETE SET NULL
                )
            '''
            sql_departamento = '''
                CREATE TABLE IF NOT EXISTS departamento (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL UNIQUE,
                    descripcion TEXT NOT NULL DEFAULT ''
                )
            '''
            sql_proyecto = '''
                CREATE TABLE IF NOT EXISTS proyecto (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL UNIQUE,
                    descripcion TEXT NOT NULL DEFAULT '',
                    fecha_inicio TEXT NOT NULL
                )
            '''
            sql_registro_tiempo = '''
                CREATE TABLE IF NOT EXISTS registro_tiempo (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    empleado_id INTEGER NOT NULL,
                    fecha TEXT NOT NULL,
                    horas REAL NOT NULL,
                    descripcion TEXT NOT NULL,
                    FOREIGN KEY (empleado_id) REFERENCES empleado(id) ON DELETE CASCADE
                )
            '''
            sql_consulta_externa = '''
                CREATE TABLE IF NOT EXISTS consulta_externa (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tipo TEXT NOT NULL,
                    parametro TEXT NOT NULL,
                    resumen TEXT NOT NULL
                )
            '''
        else:
            sql_empleado = '''
                CREATE TABLE IF NOT EXISTS empleado (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nombre VARCHAR(100) NOT NULL,
                    correo VARCHAR(150) NOT NULL
                )
            '''
            sql_usuario = '''
                CREATE TABLE IF NOT EXISTS usuario (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    username VARCHAR(40) NOT NULL UNIQUE,
                    password_hash VARCHAR(255) NOT NULL,
                    rol VARCHAR(20) NOT NULL,
                    empleado_id INT NULL,
                    FOREIGN KEY (empleado_id) REFERENCES empleado(id) ON DELETE SET NULL
                )
            '''
            sql_departamento = '''
                CREATE TABLE IF NOT EXISTS departamento (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nombre VARCHAR(100) NOT NULL UNIQUE,
                    descripcion VARCHAR(255) NOT NULL DEFAULT ''
                )
            '''
            sql_proyecto = '''
                CREATE TABLE IF NOT EXISTS proyecto (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nombre VARCHAR(120) NOT NULL UNIQUE,
                    descripcion VARCHAR(255) NOT NULL DEFAULT '',
                    fecha_inicio VARCHAR(10) NOT NULL
                )
            '''
            sql_registro_tiempo = '''
                CREATE TABLE IF NOT EXISTS registro_tiempo (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    empleado_id INT NOT NULL,
                    fecha VARCHAR(10) NOT NULL,
                    horas DECIMAL(5,2) NOT NULL,
                    descripcion VARCHAR(255) NOT NULL,
                    FOREIGN KEY (empleado_id) REFERENCES empleado(id) ON DELETE CASCADE
                )
            '''
            sql_consulta_externa = '''
                CREATE TABLE IF NOT EXISTS consulta_externa (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    tipo VARCHAR(30) NOT NULL,
                    parametro VARCHAR(100) NOT NULL,
                    resumen VARCHAR(255) NOT NULL
                )
            '''

        cursor.execute(sql_empleado)
        cursor.execute(sql_usuario)
        cursor.execute(sql_departamento)
        cursor.execute(sql_proyecto)
        cursor.execute(sql_registro_tiempo)
        cursor.execute(sql_consulta_externa)
        conexion.commit()
    finally:
        conexion.close()


if __name__ == "__main__":
    crear_tablas()
    print("Base de datos preparada correctamente.")