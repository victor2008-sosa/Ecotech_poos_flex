from dominio.registro_tiempo import RegistroTiempo
from persistencia.empleado_dao import EmpleadoDAO
from persistencia.registro_tiempo_dao import RegistroTiempoDAO


def _pedir_id(mensaje: str) -> int | None:
    try:
        valor = int(input(mensaje).strip())
        if valor <= 0:
            print("El ID debe ser un número mayor a 0.")
            return None
        return valor
    except ValueError:
        print("Debes ingresar un número entero válido.")
        return None


def _es_propietario(registro: RegistroTiempo, empleado_id_filtro: int | None) -> bool:
    if empleado_id_filtro is None:
        return True
    return registro.empleado_id == empleado_id_filtro


def registrar_tiempo(empleado_id_filtro: int | None = None):
    print("\n--- Registrar Tiempo Trabajado ---")
    if empleado_id_filtro is not None:
        empleado = EmpleadoDAO.buscar_por_id(empleado_id_filtro)
        if empleado is None:
            print("No se encontró tu ficha de empleado vinculada.")
            return
        empleado_id = empleado.id
        print(f"Registrando tiempo para: {empleado.nombre} (ID {empleado.id})")
    else:
        empleados = EmpleadoDAO.listar()
        if not empleados:
            print("Primero debes registrar al menos un empleado.")
            return

        print("Empleados disponibles:")
        for emp in empleados:
            print(f"  {emp}")

        empleado_id = _pedir_id("ID del empleado: ")
        if empleado_id is None:
            return
        if EmpleadoDAO.buscar_por_id(empleado_id) is None:
            print("No existe un empleado con ese ID.")
            return

    fecha = input("Fecha (AAAA-MM-DD): ")
    horas_str = input("Horas trabajadas (ej: 4.5): ").strip()
    descripcion = input("Descripción de las tareas: ")

    try:
        registro = RegistroTiempo(
            empleado_id=empleado_id,
            fecha=fecha,
            horas=float(horas_str),
            descripcion=descripcion,
        )
        creado = RegistroTiempoDAO.insertar(registro)
        print(f"Registro guardado con éxito: {creado}")
    except ValueError as error:
        print(f"Dato inválido: {error}")
    except Exception:
        print("No se pudo guardar el registro. Verifica los datos ingresados.")


def listar_registros(empleado_id_filtro: int | None = None):
    print("\n--- Lista de Registros de Tiempo ---")
    if empleado_id_filtro is not None:
        registros = RegistroTiempoDAO.listar_por_empleado(empleado_id_filtro)
    else:
        registros = RegistroTiempoDAO.listar()

    if not registros:
        print("No hay registros de tiempo disponibles.")
        return
    for r in registros:
        print(r)


def buscar_registro(empleado_id_filtro: int | None = None):
    print("\n--- Buscar Registro de Tiempo ---")
    id_reg = _pedir_id("ID del registro: ")
    if id_reg is None:
        return
    registro = RegistroTiempoDAO.buscar_por_id(id_reg)
    if registro is None or not _es_propietario(registro, empleado_id_filtro):
        print("No se encontró un registro con ese ID en tus registros.")
    else:
        print(registro)


def actualizar_registro(empleado_id_filtro: int | None = None):
    print("\n--- Actualizar Registro de Tiempo ---")
    id_reg = _pedir_id("ID del registro a actualizar: ")
    if id_reg is None:
        return
    actual = RegistroTiempoDAO.buscar_por_id(id_reg)
    if actual is None:
        print("No se encontró un registro con ese ID.")
        return

    if not _es_propietario(actual, empleado_id_filtro):
        print("Acceso denegado: solo puedes modificar tus propios registros de tiempo.")
        return

    print(f"Actual: {actual}")
    nueva_fecha = input(f"Nueva fecha [{actual.fecha}]: ").strip() or actual.fecha
    nuevas_horas = input(f"Nuevas horas [{actual.horas}]: ").strip()
    nueva_desc = input(f"Nueva descripción [{actual.descripcion}]: ").strip() or actual.descripcion

    try:
        actual.fecha = nueva_fecha
        if nuevas_horas != "":
            actual.horas = float(nuevas_horas)
        actual.descripcion = nueva_desc
        filas = RegistroTiempoDAO.actualizar(actual)
        if filas > 0:
            print(f"Registro actualizado: {actual}")
        else:
            print("No se realizaron cambios.")
    except ValueError as error:
        print(f"Dato inválido: {error}")
    except Exception:
        print("No se pudo actualizar el registro.")


def eliminar_registro(empleado_id_filtro: int | None = None):
    print("\n--- Eliminar Registro de Tiempo ---")
    id_reg = _pedir_id("ID del registro a eliminar: ")
    if id_reg is None:
        return

    actual = RegistroTiempoDAO.buscar_por_id(id_reg)
    if actual is None:
        print("No se encontró un registro con ese ID.")
        return

    if not _es_propietario(actual, empleado_id_filtro):
        print("Acceso denegado: solo puedes eliminar tus propios registros de tiempo.")
        return

    filas = RegistroTiempoDAO.eliminar(id_reg)
    if filas > 0:
        print("Registro eliminado correctamente.")
    else:
        print("No se pudo eliminar el registro.")


def menu_registro_tiempo(empleado_id_filtro: int | None = None):
    titulo = "MIS REGISTROS DE TIEMPO" if empleado_id_filtro is not None else "GESTIÓN DE REGISTRO DE TIEMPO"
    while True:
        print(f"\n=== {titulo} ===")
        print("1. Registrar tiempo trabajado")
        print("2. Listar registros")
        print("3. Buscar registro por ID")
        print("4. Actualizar registro")
        print("5. Eliminar registro")
        print("0. Volver")

        opcion = input("Opción: ").strip()
        if opcion == "1":
            registrar_tiempo(empleado_id_filtro)
        elif opcion == "2":
            listar_registros(empleado_id_filtro)
        elif opcion == "3":
            buscar_registro(empleado_id_filtro)
        elif opcion == "4":
            actualizar_registro(empleado_id_filtro)
        elif opcion == "5":
            eliminar_registro(empleado_id_filtro)
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intenta nuevamente.")