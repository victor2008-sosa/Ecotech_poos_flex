from dominio.empleado import Empleado
from persistencia.empleado_dao import EmpleadoDAO
from persistencia.registro_tiempo_dao import RegistroTiempoDAO
from presentacion.menu_departamento import menu_departamentos
from presentacion.menu_empleado import menu_empleados
from presentacion.menu_proyecto import menu_proyectos
from presentacion.menu_registro_tiempo import menu_registro_tiempo
from presentacion.menu_servicios_externos import menu_servicios_externos
from servicios.autenti_servicio import AuthServicio, PermisoDenegadoError
import getpass

def _asegurar_perfil_empleado(auth: AuthServicio) -> Empleado | None:
    usuario = auth.requerir_autenticacion()
    if usuario.empleado_id is not None:
        emp = EmpleadoDAO.buscar_por_id(usuario.empleado_id)
        if emp is not None:
            return emp

    print("Aún no tienes una ficha de empleado asociada. Completa tu perfil:")
    nombre = input("Nombre completo: ")
    correo = input("Correo electrónico: ")
    try:
        nuevo_emp = Empleado(nombre=nombre, correo=correo)
        creado = EmpleadoDAO.insertar(nuevo_emp)
        from persistencia.usuario_dao import UsuarioDAO

        UsuarioDAO.vincular_empleado(usuario.id, creado.id)
        usuario.empleado_id = creado.id
        print(f"Perfil creado y vinculado: {creado}")
        return creado
    except ValueError as error:
        print(f"Dato inválido: {error}")
        return None
    except Exception:
        print("No se pudo crear el perfil en este momento.")
        return None


def editar_mi_perfil(auth: AuthServicio):
    print("\n--- Editar Mi Perfil ---")
    try:
        auth.requerir_rol("empleado", "administrador")
        perfil = _asegurar_perfil_empleado(auth)
        if perfil is None:
            return

        print(f"Datos actuales: {perfil}")
        nuevo_nombre = input(f"Nuevo nombre [{perfil.nombre}]: ").strip() or perfil.nombre
        nuevo_correo = input(f"Nuevo correo [{perfil.correo}]: ").strip() or perfil.correo

        perfil.nombre = nuevo_nombre
        perfil.correo = nuevo_correo
        filas = EmpleadoDAO.actualizar(perfil)
        if filas > 0:
            print(f"Perfil actualizado correctamente: {perfil}")
        else:
            print("No se aplicaron cambios.")
    except PermisoDenegadoError as error:
        print(error)
    except ValueError as error:
        print(f"Dato inválido: {error}")
    except Exception:
        print("Ocurrió un error al actualizar el perfil.")


def ver_mis_registros_tiempo(auth: AuthServicio):
    print("\n--- Mis Registros de Tiempo ---")
    try:
        usuario = auth.requerir_rol("empleado", "administrador")
        if usuario.empleado_id is None:
            print("No tienes un empleado asociado para consultar registros propios.")
            return
        registros = [
            r for r in RegistroTiempoDAO.listar() if r.empleado_id == usuario.empleado_id
        ]
        if not registros:
            print("No tienes registros de tiempo cargados todavía.")
            return
        for reg in registros:
            print(reg)
    except PermisoDenegadoError as error:
        print(error)
    except Exception:
        print("No se pudieron consultar los registros.")


def flujo_login(auth: AuthServicio) -> bool:
    print("\n--- Iniciar Sesión ---")
    username = input("Usuario: ")
    password = getpass.getpass("Contraseña (oculta): ")
    try:
        usuario = auth.iniciar_sesion(username=username, password=password)
        print(f"Bienvenido/a, {usuario.username} (Rol: {usuario.rol}).")
        return True
    except ValueError as error:
        print(f"Error de autenticación: {error}")
        return False
    except Exception:
        print("No fue posible procesar el inicio de sesión.")
        return False


def flujo_registro(auth: AuthServicio):
    print("\n--- Registro de Nuevo Usuario ---")
    username = input("Nombre de usuario (sin espacios): ")
    password = getpass.getpass("Contraseña (mínimo 6 caracteres, oculta): ")
    print("Selecciona el rol:")
    print("1. Empleado (acceso a su perfil y registro de tiempo)")
    print("2. Administrador (acceso completo a todos los módulos)")
    opcion_rol = input("Rol [1/2]: ").strip()

    if opcion_rol == "1":
        rol = "empleado"
    elif opcion_rol == "2":
        rol = "administrador"
    else:
        print("Selección de rol inválida.")
        return

    nombre_emp = input("Nombre completo para ficha de empleado (opcional): ")
    correo_emp = input("Correo para ficha de empleado (opcional): ")

    try:
        creado = auth.registrar_usuario(
            username=username,
            password=password,
            rol=rol,
            nombre_empleado=nombre_emp,
            correo_empleado=correo_emp,
        )
        print(f"Cuenta creada con éxito: {creado.username} | Rol: {creado.rol}")
    except ValueError as error:
        print(f"No se pudo registrar: {error}")
    except Exception:
        print("Error al registrar el usuario. Verifica que el usuario no exista.")


def menu_sesion(auth: AuthServicio) -> bool:
    while not auth.esta_autenticado():
        print("\n=== ACCESO AL SISTEMA ECOTECH ===")
        print("1. Iniciar sesión")
        print("2. Registrar nuevo usuario")
        print("0. Salir del programa")

        opcion = input("Opción: ").strip()
        if opcion == "1":
            if flujo_login(auth):
                return True
        elif opcion == "2":
            flujo_registro(auth)
        elif opcion == "0":
            return False
        else:
            print("Opción inválida.")
    return True


def menu_por_rol(auth: AuthServicio):
    while auth.esta_autenticado():
        usuario = auth.requerir_autenticacion()
        if usuario.rol == "administrador":
            print(f"\n=== PANEL ADMINISTRADOR ({usuario.username}) ===")
            print("1. Gestión de Empleados")
            print("2. Gestión de Departamentos")
            print("3. Gestión de Proyectos")
            print("4. Gestión de Registro de Tiempo (todos)")
            print("5. Editar mi perfil")
            print("6. Servicios externos (clima y tipo de cambio)")
            print("0. Cerrar sesión")

            opcion = input("Opción: ").strip()
            try:
                auth.requerir_rol("administrador")
                if opcion == "1":
                    menu_empleados()
                elif opcion == "2":
                    menu_departamentos()
                elif opcion == "3":
                    menu_proyectos()
                elif opcion == "4":
                    menu_registro_tiempo()
                elif opcion == "5":
                    editar_mi_perfil(auth)
                elif opcion == "6":
                    menu_servicios_externos(auth)
                elif opcion == "0":
                    auth.cerrar_sesion()
                    print("Sesión cerrada.")
                else:
                    print("Opción inválida.")
            except PermisoDenegadoError as error:
                print(error)
        else:
            # Rol 'empleado': restringido a su propio perfil y registro de tiempo
            print(f"\n=== PANEL EMPLEADO ({usuario.username}) ===")
            print("1. Editar mi perfil")
            print("2. Registrar / gestionar mis tiempos")
            print("3. Ver mis registros de tiempo")
            print("4. Servicios externos (clima y tipo de cambio)")
            print("0. Cerrar sesión")

            opcion = input("Opción: ").strip()
            try:
                auth.requerir_rol("empleado")
                if opcion == "1":
                    editar_mi_perfil(auth)
                elif opcion == "2":
                    perfil = _asegurar_perfil_empleado(auth)
                    if perfil is not None and perfil.id is not None:
                        menu_registro_tiempo(empleado_id_filtro=perfil.id)
                elif opcion == "3":
                    ver_mis_registros_tiempo(auth)
                elif opcion == "4":
                    menu_servicios_externos(auth)
                elif opcion == "0":
                    auth.cerrar_sesion()
                    print("Sesión cerrada.")
                else:
                    print("Opción inválida.")
            except PermisoDenegadoError as error:
                print(error)