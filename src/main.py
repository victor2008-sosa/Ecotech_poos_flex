from persistencia.creacion_bd import crear_tablas
from presentacion.menu_autenti import menu_por_rol, menu_sesion
from servicios.autenti_servicio import AuthServicio


def main():
    print("=== SISTEMA DE GESTIÓN ECOTECH ===")
    try:
        crear_tablas()
    except Exception:
        print("No se pudo inicializar la base de datos. Revisa la configuración.")
        return

    auth = AuthServicio()
    while True:
        continuar = menu_sesion(auth)
        if not continuar:
            break
        menu_por_rol(auth)

    print("Programa finalizado.")


if __name__ == "__main__":
    main()