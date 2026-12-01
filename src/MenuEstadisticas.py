import sys
import mysql.connector
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QLineEdit, QWidget, QMessageBox
from PyQt6.QtGui import QFont, QColor
from PyQt6.QtCore import QRect
from config import conectar


class MenuEstadisticas(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setGeometry(0, 0, 782, 446)
        self.setWindowTitle("Menu de Estadísticas")

        palette = self.palette()
        palette.setColor(self.backgroundRole(), QColor("#e63a3b"))  # Cambio del color de fondo
        self.setPalette(palette)

        self.centralwidget = QWidget(self)
        self.label_5 = QLabel(self.centralwidget)
        self.label_5.setGeometry(QRect(190, 10, 401, 51))
        self.label_5.setFont(QFont("ROG Fonts", 16))
        self.label_5.setStyleSheet("color: rgb(255, 255, 255);")
        self.label_5.setText("Menu de Estadisticas")
        self.label_5.setWordWrap(True)

        self.BotonBuscar = QPushButton(self.centralwidget)
        self.BotonBuscar.setGeometry(QRect(20, 150, 141, 41))
        self.BotonBuscar.setText("Buscar por Nombre")
        self.BotonBuscar.clicked.connect(self.consulta_precio_articulo)

        self.lineEdit = QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QRect(180, 150, 551, 41))

        self.BotonBuscar_2 = QPushButton(self.centralwidget)
        self.BotonBuscar_2.setGeometry(QRect(20, 280, 141, 41))
        self.BotonBuscar_2.setText("Historial")
        self.BotonBuscar_2.clicked.connect(self.historial_de_precios)


        self.label_6 = QLabel(self.centralwidget)
        self.label_6.setGeometry(QRect(20, 100, 401, 41))
        self.label_6.setFont(QFont("Segoe UI", 12))
        self.label_6.setStyleSheet("color: rgb(255, 255, 255); font: 12pt \"Segoe UI\";")
        self.label_6.setText("¿Cuál es el artículo más caro/más barato en términos de precio de venta?")
        self.label_6.setWordWrap(True)

        self.label_7 = QLabel(self.centralwidget)
        self.label_7.setGeometry(QRect(20, 210, 401, 41))
        self.label_7.setFont(QFont("Segoe UI", 12))
        self.label_7.setStyleSheet("color: rgb(255, 255, 255); font: 12pt \"Segoe UI\";")
        self.label_7.setText("Consultar lista de historial de precios")
        self.label_7.setWordWrap(True)

        self.setCentralWidget(self.centralwidget)

    def conectar_a_base_de_datos(self):
        return conectar()

    def consulta_precio_articulo(self):
        nombre_articulo = self.lineEdit.text()
        if not nombre_articulo:
            QMessageBox.warning(self, "Error", "Por favor ingrese un nombre de artículo.")
            return

        try:
            connection = self.conectar_a_base_de_datos()
            cursor = connection.cursor()
            cursor.execute(
                "SELECT Nombre, MAX(`Precio de Venta`) AS 'Precio más caro', MIN(`Precio de Venta`) AS 'Precio más barato' "
                "FROM articulos WHERE Nombre = %s GROUP BY Nombre",
                (nombre_articulo,))
            result = cursor.fetchone()
            connection.close()
            if result:
                QMessageBox.information(self, "Resultado",
                                        f"Nombre: {result[0]}\nPrecio más caro: {result[1]}\nPrecio más barato: {result[2]}")
            else:
                QMessageBox.information(self, "Resultado",
                                        f"No se encontraron registros para el artículo '{nombre_articulo}'.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Ocurrió un error al ejecutar la consulta: {str(e)}")

    def historial_de_precios(self):
        from HistorialDePrecios import Ui_HistorialPrecios
        self.historial_de_precios = QtWidgets.QMainWindow()
        self.ui_historial = Ui_HistorialPrecios()
        self.ui_historial.setupUi(self.historial_de_precios)
        self.historial_de_precios.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MenuEstadisticas()
    window.show()
    sys.exit(app.exec())
