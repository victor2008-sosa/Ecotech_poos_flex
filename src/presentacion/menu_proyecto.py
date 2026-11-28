from dominio.proyecto import Proyecto
from persistencia.proyecto_dao import ProyectoDAO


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


def registrar_proyecto():
    print("\n--- Registrar Proyecto ---")
    nombre = input("Nombre del proyecto: ")
    descripcion = input("Descripción (opcional): ")
    fecha_inicio = input("Fecha de inicio (AAAA-MM-DD): ")
    try:
        proyecto = Proyecto(
            nombre=nombre,
            descripcion=descripcion,
            fecha_inicio=fecha_inicio,
        )
        creado = ProyectoDAO.insertar(proyecto)
        print(f"Proyecto registrado con éxito: {creado}")
    except ValueError as error:
        print(f"Dato inválido: {error}")
    except Exception as error:
        print(f"No se pudo registrar (verifica si el nombre ya existe): {error}")


def listar_proyectos():
    print("\n--- Lista de Proyectos ---")
    proyectos = ProyectoDAO.listar()
    if not proyectos:
        print("Todavía no hay proyectos registrados.")
        return
    for p in proyectos:
        print(p)


def buscar_proyecto():
    print("\n--- Buscar Proyecto ---")
    id_proy = _pedir_id("ID del proyecto: ")
    if id_proy is None:
        return
    proyecto = ProyectoDAO.buscar_por_id(id_proy)
    if proyecto is None:
        print("No se encontró un proyecto con ese ID.")
    else:
        print(proyecto)


def actualizar_proyecto():
    print("\n--- Actualizar Proyecto ---")
    id_proy = _pedir_id("ID del proyecto a actualizar: ")
    if id_proy is None:
        return
    actual = ProyectoDAO.buscar_por_id(id_proy)
    if actual is None:
        print("No se encontró un proyecto con ese ID.")
        return

    print(f"Actual: {actual}")
    nuevo_nombre = input(f"Nuevo nombre [{actual.nombre}]: ").strip() or actual.nombre
    nueva_desc = input(f"Nueva descripción [{actual.descripcion}]: ").strip()
    if nueva_desc == "":
        nueva_desc = actual.descripcion
    nueva_fecha = input(f"Nueva fecha de inicio [{actual.fecha_inicio}]: ").strip() or actual.fecha_inicio

    try:
        actual.nombre = nuevo_nombre
        actual.descripcion = nueva_desc
        actual.fecha_inicio = nueva_fecha
        filas = ProyectoDAO.actualizar(actual)
        if filas > 0:
            print(f"Proyecto actualizado: {actual}")
        else:
            print("No se realizaron cambios.")
    except ValueError as error:
        print(f"Dato inválido: {error}")
    except Exception as error:
        print(f"Error al actualizar: {error}")


def eliminar_proyecto():
    print("\n--- Eliminar Proyecto ---")
    id_proy = _pedir_id("ID del proyecto a eliminar: ")
    if id_proy is None:
        return
    filas = ProyectoDAO.eliminar(id_proy)
    if filas > 0:
        print("Proyecto eliminado correctamente.")
    else:
        print("No se encontró un proyecto con ese ID.")


def menu_proyectos():
    while True:
        print("\n=== GESTIÓN DE PROYECTOS ===")
        print("1. Registrar proyecto")
        print("2. Listar proyectos")
        print("3. Buscar proyecto por ID")
        print("4. Actualizar proyecto")
        print("5. Eliminar proyecto")
        print("0. Volver al menú principal")

        opcion = input("Opción: ").strip()
        if opcion == "1":
            registrar_proyecto()
        elif opcion == "2":
            listar_proyectos()
        elif opcion == "3":
            buscar_proyecto()
        elif opcion == "4":
            actualizar_proyecto()
        elif opcion == "5":
            eliminar_proyecto()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intenta nuevamente.")