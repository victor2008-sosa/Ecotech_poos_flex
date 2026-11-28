from dominio.departamento import Departamento
from persistencia.departamento_dao import DepartamentoDAO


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


def registrar_departamento():
    print("\n--- Registrar Departamento ---")
    nombre = input("Nombre del departamento: ")
    descripcion = input("Descripción (opcional): ")
    try:
        departamento = Departamento(nombre=nombre, descripcion=descripcion)
        creado = DepartamentoDAO.insertar(departamento)
        print(f"Departamento registrado con éxito: {creado}")
    except ValueError as error:
        print(f"Dato inválido: {error}")
    except Exception as error:
        print(f"No se pudo registrar (verifica si el nombre ya existe): {error}")


def listar_departamentos():
    print("\n--- Lista de Departamentos ---")
    departamentos = DepartamentoDAO.listar()
    if not departamentos:
        print("Todavía no hay departamentos registrados.")
        return
    for d in departamentos:
        print(d)


def buscar_departamento():
    print("\n--- Buscar Departamento ---")
    id_dep = _pedir_id("ID del departamento: ")
    if id_dep is None:
        return
    departamento = DepartamentoDAO.buscar_por_id(id_dep)
    if departamento is None:
        print("No se encontró un departamento con ese ID.")
    else:
        print(departamento)


def actualizar_departamento():
    print("\n--- Actualizar Departamento ---")
    id_dep = _pedir_id("ID del departamento a actualizar: ")
    if id_dep is None:
        return
    actual = DepartamentoDAO.buscar_por_id(id_dep)
    if actual is None:
        print("No se encontró un departamento con ese ID.")
        return

    print(f"Actual: {actual}")
    nuevo_nombre = input(f"Nuevo nombre [{actual.nombre}]: ").strip() or actual.nombre
    nueva_desc = input(f"Nueva descripción [{actual.descripcion}]: ").strip()
    if nueva_desc == "":
        nueva_desc = actual.descripcion

    try:
        actual.nombre = nuevo_nombre
        actual.descripcion = nueva_desc
        filas = DepartamentoDAO.actualizar(actual)
        if filas > 0:
            print(f"Departamento actualizado: {actual}")
        else:
            print("No se realizaron cambios.")
    except ValueError as error:
        print(f"Dato inválido: {error}")
    except Exception as error:
        print(f"Error al actualizar: {error}")


def eliminar_departamento():
    print("\n--- Eliminar Departamento ---")
    id_dep = _pedir_id("ID del departamento a eliminar: ")
    if id_dep is None:
        return
    filas = DepartamentoDAO.eliminar(id_dep)
    if filas > 0:
        print("Departamento eliminado correctamente.")
    else:
        print("No se encontró un departamento con ese ID.")


def menu_departamentos():
    while True:
        print("\n=== GESTIÓN DE DEPARTAMENTOS ===")
        print("1. Registrar departamento")
        print("2. Listar departamentos")
        print("3. Buscar departamento por ID")
        print("4. Actualizar departamento")
        print("5. Eliminar departamento")
        print("0. Volver al menú principal")

        opcion = input("Opción: ").strip()
        if opcion == "1":
            registrar_departamento()
        elif opcion == "2":
            listar_departamentos()
        elif opcion == "3":
            buscar_departamento()
        elif opcion == "4":
            actualizar_departamento()
        elif opcion == "5":
            eliminar_departamento()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intenta nuevamente.")