import sys
from PyQt6 import QtCore, QtGui, QtWidgets
import mysql.connector
from config import conectar


def conectar_a_base_de_datos():
    return conectar()


class Ui_HistorialPrecios(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Historial de Precios"))

        # Establecer el color de fondo de la ventana
        palette = MainWindow.palette()
        brush = QtGui.QBrush(QtGui.QColor(202, 73, 67))  # Color #ca4943
        brush.setStyle(QtCore.Qt.BrushStyle.SolidPattern)
        palette.setBrush(QtGui.QPalette.ColorGroup.Active, QtGui.QPalette.ColorRole.Window, brush)
        palette.setBrush(QtGui.QPalette.ColorGroup.Inactive, QtGui.QPalette.ColorRole.Window, brush)
        palette.setBrush(QtGui.QPalette.ColorGroup.Disabled, QtGui.QPalette.ColorRole.Window, brush)
        MainWindow.setPalette(palette)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.TablaProductos = QtWidgets.QTableWidget(self.centralwidget)
        self.TablaProductos.setGeometry(QtCore.QRect(20, 70, 751, 401))
        self.TablaProductos.setObjectName("TablaProductos")
        self.TablaProductos.setColumnCount(6)
        self.TablaProductos.setRowCount(0)
        self.TablaProductos.setHorizontalHeaderLabels([
            "ID del Artículo", "Precio Compra Antiguo", "Precio Compra Nuevo", "Precio Venta Antiguo", "Precio Venta "
                                                                                                       "Nuevo",
            "Fecha de cambio"
        ])

        # Ajustar el ancho de las columnas
        self.TablaProductos.setColumnWidth(0, 84)  # Id del articulo
        self.TablaProductos.setColumnWidth(1, 144)  # Old Precio de Compra
        self.TablaProductos.setColumnWidth(2, 138)  # New Precio de Compra
        self.TablaProductos.setColumnWidth(3, 133)  # Old Precio de Venta
        self.TablaProductos.setColumnWidth(4, 130)  # New Precio de Venta
        self.TablaProductos.setColumnWidth(5, 115)  # Fecha


        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(190, 10, 391, 41))
        font = QtGui.QFont()
        font.setFamily("ROG Fonts")
        font.setPointSize(16)
        self.label_5.setFont(font)
        self.label_5.setStyleSheet("color: rgb(255, 255, 255);")
        self.label_5.setObjectName("label_5")
        self.label_5.setText("Historial de Precios")

        self.BotonBuscar = QtWidgets.QPushButton(self.centralwidget)
        self.BotonBuscar.setGeometry(QtCore.QRect(20, 490, 141, 41))
        self.BotonBuscar.setObjectName("BotonBuscar")
        self.BotonBuscar.setText("Buscar")

        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(190, 490, 581, 41))
        self.lineEdit.setObjectName("lineEdit")

        # Botón para mostrar todos los productos
        self.BotonMostrarTodos = QtWidgets.QPushButton(self.centralwidget)
        self.BotonMostrarTodos.setGeometry(QtCore.QRect(20, 540, 141, 41))
        self.BotonMostrarTodos.setObjectName("BotonMostrarTodos")
        self.BotonMostrarTodos.setText("Mostrar Todos")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        # Conectar el botón de búsqueda a la función de búsqueda
        self.BotonBuscar.clicked.connect(self.buscar_articulo)
        # Conectar el botón de mostrar todos los productos a la función correspondiente
        self.BotonMostrarTodos.clicked.connect(self.mostrar_historial_de_precios)

    def buscar_articulo(self):
        id = self.lineEdit.text()
        self.obtener_historial_por_articulo(id)

    def obtener_historial_por_articulo(self, id):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM historial_precios WHERE `ID del Artículo` LIKE %s",(f"%{id}%",))
            articulos_info = cursor.fetchall()

            self.TablaProductos.setRowCount(0)  # Limpiar la tabla

            for row_number, row_data in enumerate(articulos_info):
                self.TablaProductos.insertRow(row_number)
                for column_number, data in enumerate(row_data):
                    self.TablaProductos.setItem(row_number, column_number, QtWidgets.QTableWidgetItem(str(data)))

        except Exception as e:
            print(f"Error al buscar el artículo: {e}")
        finally:
            if conn is not None:
                conn.close()

    def mostrar_historial_de_precios(self):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM historial_precios")
            historial_precios_info = cursor.fetchall()

            self.TablaProductos.setRowCount(0)  # Limpiar la tabla

            for row_number, row_data in enumerate(historial_precios_info):
                self.TablaProductos.insertRow(row_number)
                for column_number, data in enumerate(row_data):
                    self.TablaProductos.setItem(row_number, column_number, QtWidgets.QTableWidgetItem(str(data)))

        except Exception as e:
            print(f"Error al obtener el historial de precios: {e}")
        finally:
            if conn is not None:
                conn.close()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = QtWidgets.QMainWindow()
    ui = Ui_HistorialPrecios()
    ui.setupUi(ventana)
    ventana.show()
    sys.exit(app.exec())