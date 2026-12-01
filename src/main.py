import mysql.connector
import bcrypt
import random
from usuario import Cliente, Empleado, Propietario
import sys
from PyQt6 import QtWidgets
from PestañaInicial import Ui_PestañaInicial
from config import conectar


def conectar_a_base_de_datos():
    return conectar()

def autenticar_usuario(nombre_de_usuario, contrasenia):
    conn = conectar_a_base_de_datos()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT `Contrasena`, `Permisos` FROM usuarios WHERE nombre = %s", (nombre_de_usuario,))
        user = cursor.fetchone()
        conn.close()

        if user and bcrypt.checkpw(contrasenia.encode('utf-8'), user[0].encode('utf-8')):
            return user[1]  # Retorna el tipo de usuario si la contraseña coincide
        else:
            return None
    except Exception as e:
        print(f"Error al autenticar el usuario: {e}")
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()


def crear_usuario():
    nombre_de_usuario = input("Elige un nombre de usuario: ")
    contrasenia = input("Elige una contraseña: ")
    tipo_usuario = "Cliente"
    id_usuario = generar_id_usuario(nombre_de_usuario, tipo_usuario)
    email = input("Introduce dirección de email: ")

    conn = conectar_a_base_de_datos()
    cursor = conn.cursor()

    # Encripta la contraseña antes de almacenarla
    contrasenia_encriptada = bcrypt.hashpw(contrasenia.encode('utf-8'), bcrypt.gensalt())

    try:
        cursor.execute("INSERT INTO usuarios (`ID de Usuario`, `Nombre`, `Contrasena`, `Permisos`, `Email`) "
                       "VALUES (%s, %s, %s, %s, %s)",
                       (id_usuario, nombre_de_usuario, contrasenia_encriptada, tipo_usuario, email))
        conn.commit()
        print("Usuario creado exitosamente.")
        usuario = Cliente(id_usuario, nombre_de_usuario, contrasenia, tipo_usuario, email)
        mostrar_menu_cliente(usuario)
    except Exception as e:
        print(f"Error al crear el usuario: {e}")
    finally:
        conn.close()


def mostrar_menu_cliente(cliente):
    while True:
        print("\n*****MENÚ DE CLIENTE*****\n1. Buscar artículo por nombre\n0. Salir")
        opcion = input("Selecciona una opción: ")
        if opcion == "1":
            nombre = input("Introduce el nombre del artículo: ")
            print(cliente.obtener_articulo_por_Nombre(nombre))
        elif opcion == "0":
            break
        break


def mostrar_menu_empleado(empleado):
    while True:
        print(
            "\n*****MENÚ DE EMPLEADO*****\n1. Buscar artículo por nombre\n2. Actualizar el nombre de un artículo\n3. Ac"
            "tualizar stocks de un artículo\n4. Agregar un artículo nuevo\n5. Actualizar el precio de compra/venta de u"
            "n artículo\n6. Aplicar un descuento a un artículo\n0. Salir")
        opcion = input("Selecciona una opción: ")
        if opcion == "1":
            nombre = input("Introduce el nombre del artículo: ")
            print(empleado.obtener_articulo_por_Nombre(nombre))
        elif opcion == "2":
            articulo_id = input("ID del artículo: ")
            nuevo_nombre = input("Nuevo nombre del artículo: ")
            empleado.actualizar_nombre_articulo(articulo_id, nuevo_nombre)
        elif opcion == "3":
            articulo_id = input("ID del artículo: ")
            nueva_cantidad = input("Nueva cantidad del artículo: ")
            empleado.setStocks(articulo_id, nueva_cantidad)
        elif opcion == "4":
            articulo_id = input("ID del artículo: ")
            nombre = input("Nombre del artículo: ")
            precio_de_compra = input("Precio de compra del artículo: ")
            precio_de_venta = input("Precio de venta del artículo: ")
            stock = input("Stock del artículo: ")
            descripcion = input("Descripción del artículo: ")
            empleado.agregar_articulo(articulo_id, nombre, precio_de_compra, precio_de_venta, stock, descripcion)
        elif opcion == "5":
            articulo_id = input("ID del artículo: ")
            compra_o_venta = input("¿Desea actualizar el precio de compra (c) o de venta (v) del artículo?")
            if compra_o_venta == "c" or compra_o_venta == "compra":
                nuevo_precio_compra = input("Nuevo precio de compra del artículo")
                empleado.actualizar_precioCompra(articulo_id, nuevo_precio_compra)
            elif compra_o_venta == "v" or compra_o_venta == "venta":
                nuevo_precio_venta = input("Nuevo precio de venta del artículo")
                empleado.actualizar_precioVenta(articulo_id, nuevo_precio_venta)
        elif opcion == "6":
            articulo_id = input("ID del artículo: ")
            porcentaje_descuento = input("Porcentaje de descuento (1-100%): ")
            empleado.aplicar_descuento(articulo_id, porcentaje_descuento)
        elif opcion == "0":
            break


def mostrar_menu_propietario(propietario):
    while True:
        print(
            "\n*****MENÚ DE PROPIETARIO*****\n1. Cambiar los permisos de un usuario\n2. Buscar artículo por nombre\n3. "
            "Actualizar el nombre de un artículo\n4. Actualizar stocks de un artículo\n5. Agregar un artículo nuevo\n6."
            " Actualizar el precio de compra/venta de un artículo\n7. Aplicar un descuento a un artículo\n0. Salir")
        opcion = input("Selecciona una opción: ")
        if opcion == "1":
            idUser = input("ID del usuario: ")
            nuevos_permisos = input("Nuevos permisos (Cliente, Empleado o Propietario): ")
            propietario.cambiar_permisos(idUser, nuevos_permisos)
        elif opcion == "2":
            nombre = input("Introduce el nombre del artículo: ")
            print(propietario.obtener_articulo_por_Nombre(nombre))
        elif opcion == "3":
            articulo_id = input("ID del artículo: ")
            nuevo_nombre = input("Nuevo nombre del artículo: ")
            propietario.actualizar_nombre_articulo(articulo_id, nuevo_nombre)
        elif opcion == "4":
            articulo_id = input("ID del artículo: ")
            nueva_cantidad = input("Nueva cantidad del artículo: ")
            propietario.setStocks(articulo_id, nueva_cantidad)
        elif opcion == "5":
            articulo_id = input("ID del artículo: ")
            nombre = input("Nombre del artículo: ")
            precio_de_compra = input("Precio de compra del artículo: ")
            precio_de_venta = input("Precio de venta del artículo: ")
            stock = input("Stock del artículo: ")
            descripcion = input("Descripción del artículo: ")
            propietario.agregar_articulo(articulo_id, nombre, precio_de_compra, precio_de_venta, stock, descripcion)
        elif opcion == "6":
            articulo_id = input("ID del artículo: ")
            compra_o_venta = input("¿Desea actualizar el precio de compra (c) o de venta (v) del artículo?")
            if compra_o_venta == "c" or compra_o_venta == "compra":
                nuevo_precio_compra = input("Nuevo precio de compra del artículo")
                propietario.actualizar_precioCompra(articulo_id, nuevo_precio_compra)
            elif compra_o_venta == "v" or compra_o_venta == "venta":
                nuevo_precio_venta = input("Nuevo precio de venta del artículo")
                propietario.actualizar_precioVenta(articulo_id, nuevo_precio_venta)
        elif opcion == "7":
            articulo_id = input("ID del artículo: ")
            porcentaje_descuento = input("Porcentaje de descuento (1-100%): ")
            propietario.aplicar_descuento(articulo_id, porcentaje_descuento)
        elif opcion == "0":
            break


def generar_id_usuario(nombre_de_usuario, tipo_de_usuario):
    return tipo_de_usuario[0] + nombre_de_usuario[0] + str(random.randint(1000, 9999))


def main():
    accion = input("¿Deseas autenticarte o crear un nuevo usuario? (1/2): ")
    if accion == "crear" or accion == "c" or accion == "2":
        crear_usuario()
    elif accion == "autenticar" or accion == "a" or accion == "1":
        nombre_de_usuario = input("Nombre de usuario: ")
        contrasenia = input("Contraseña: ")  # Temporalmente por la discusión anterior
        tipo_usuario = autenticar_usuario(nombre_de_usuario, contrasenia)

        if tipo_usuario == "Cliente":
            usuario = Cliente(generar_id_usuario(nombre_de_usuario, tipo_usuario), nombre_de_usuario, contrasenia,
                              nombre_de_usuario + '@gmail.com', 'Cliente')
            mostrar_menu_cliente(usuario)
        elif tipo_usuario == "Empleado":
            usuario = Empleado(generar_id_usuario(nombre_de_usuario, tipo_usuario), nombre_de_usuario, contrasenia,
                               nombre_de_usuario + '@gmail.com', 'Empleado')
            mostrar_menu_empleado(usuario)
        elif tipo_usuario == "Propietario":
            usuario = Propietario(generar_id_usuario(nombre_de_usuario, tipo_usuario), nombre_de_usuario,
                                  contrasenia,
                                  nombre_de_usuario + '@gmail.com', 'Propietario')
            mostrar_menu_propietario(usuario)
        elif tipo_usuario is None:
            print("Error al autenticar el usuario")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_PestañaInicial()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
