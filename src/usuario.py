import decimal

import mysql.connector
from config import conectar


def conectar_a_base_de_datos():
    return conectar()


class Usuario:
    def __init__(self, idUser, nombre, clave, email, permisos):
        self.idUser = idUser
        self.nombre = nombre
        self.clave = clave
        self.correo = email
        self.permisos = permisos

    def obtener_articulo_por_Nombre(self, nombre):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM articulos WHERE `Nombre` = %s", (nombre,))
            articulos_info = cursor.fetchall()

            # Encabezados de las columnas obtenidas de la base de datos
            if self.permisos == "Cliente":
                headers = ["ID del Artículo", "Nombre", "Precio de Venta", "Cantidad en Stock",
                           "Descripción"]
            else:
                headers = ["ID del Artículo", "Nombre", "Precio de Compra", "Precio de Venta", "Cantidad en Stock",
                           "Descripción"]

            # Crear una lista de diccionarios para cada artículo
            articulos_listados = [dict(zip(headers, info)) for info in articulos_info]

            # Imprimir cada artículo
            contador = 0
            for articulo in articulos_listados:
                contador = contador + 1
                print("\nArtículo encontrado (#" + str(contador) + "):")
                for key, value in articulo.items():
                    print(f"{key}: {value}")
        except Exception as e:
            print(f"Error al buscar el artículo: {e}")
        finally:
            if conn is not None:
                conn.close()


class Cliente(Usuario):
    def __init__(self, idUser, nombre, clave, email, permisos):
        super().__init__(idUser, nombre, clave, email, permisos)


class Empleado(Usuario):
    def __init__(self, idUser, nombre, clave, email, permisos):
        super().__init__(idUser, nombre, clave, email, permisos)

    def actualizar_nombre_articulo(self, articulo_id, nuevo_nombre):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("UPDATE articulos SET `Nombre` = %s WHERE `ID del Artículo` = %s",
                           (nuevo_nombre, articulo_id))
            conn.commit()
            print(f"Nombre del artículo con ID {articulo_id} actualizado: {nuevo_nombre}")
        except Exception as e:
            print(f"Error al actualizar el nombre del artículo: {e}")
        finally:
            if conn is not None:
                conn.close()

    def setStocks(self, articulo_id, nueva_cantidad):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("UPDATE articulos SET `Cantidad en Stock` = %s WHERE `ID del Artículo` = %s",
                           (nueva_cantidad, articulo_id))
            conn.commit()
            print(f"Cantidad en stock actualizada para el artículo {articulo_id}: {nueva_cantidad}")
        except Exception as e:
            print(f"Error al actualizar el stock: {e}")
        finally:
            if conn is not None:
                conn.close()

    def agregar_articulo(self, articulo_id, nombre, precio_compra, precio_venta, stock, descripcion):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO articulos (`ID del Artículo`, `Nombre`, `Precio de Compra`, `Precio de Venta`, "
                "`Cantidad en Stock`, `Descripción`) VALUES (%s, %s, %s, %s, %s, %s)",
                (articulo_id, nombre, precio_compra, precio_venta, stock, descripcion))
            conn.commit()
            print(f"Artículo '{nombre}' agregado correctamente.")
        except Exception as e:
            print(f"Error al agregar el artículo: {e}")
        finally:
            if conn is not None:
                conn.close()

    def actualizar_precioCompra(self, articulo_id, nuevo_precio):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("UPDATE articulos SET `Precio de Compra` = %s WHERE `ID del Artículo` = %s",
                           (nuevo_precio, articulo_id))
            conn.commit()
            print(f"Precio de compra actualizado para el artículo {articulo_id}: ${nuevo_precio:.2f}")
        except Exception as e:
            print(f"Error al actualizar el precio de compra: {e}")
        finally:
            if conn is not None:
                conn.close()

    def actualizar_precioVenta(self, articulo_id, nuevo_precio):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("UPDATE articulos SET `Precio de Venta` = %s WHERE `ID del Artículo` = %s",
                           (nuevo_precio, articulo_id))
            conn.commit()
            print(f"Precio de venta actualizado para el artículo {articulo_id}: ${nuevo_precio:.2f}")
        except Exception as e:
            print(f"Error al actualizar el precio de venta: {e}")
        finally:
            if conn is not None:
                conn.close()

    def aplicar_descuento(self, articulo_id, porcentaje_descuento):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("SELECT `Precio de Venta` FROM articulos WHERE `ID del Artículo` = %s", (articulo_id,))
            precio_actual = cursor.fetchone()[0]
            nuevo_precio = precio_actual * decimal.Decimal(1 - int(porcentaje_descuento) / 100)
            cursor.execute("UPDATE articulos SET `Precio de Venta` = %s WHERE `ID del Artículo` = %s",
                           (nuevo_precio, articulo_id))
            conn.commit()
            print(
                f"Descuento del {porcentaje_descuento}% aplicado al artículo {articulo_id}. "
                f"Nuevo precio de venta: ${nuevo_precio:.2f}")
        except Exception as e:
            print(f"Error al aplicar descuento: {e}")
        finally:
            if conn is not None:
                conn.close()


class Propietario(Empleado):
    def __init__(self, idUser, nombre, clave, email, permisos):
        super().__init__(idUser, nombre, clave, email, permisos)

    def cambiar_permisos(self, idUser, nuevos_permisos):
        if self.permisos == 'Propietario':
            conn = None
            try:
                conn = conectar_a_base_de_datos()
                cursor = conn.cursor()
                cursor.execute("UPDATE usuarios SET permisos = %s WHERE `ID de Usuario` = %s",
                               (nuevos_permisos, idUser))
                conn.commit()
                print("Permisos actualizados exitosamente.")
            except Exception as e:
                print(f"Error al actualizar permisos: {e}")
            finally:
                if conn is not None:
                    conn.close()
        else:
            print("No tienes permisos para realizar esta acción.")
