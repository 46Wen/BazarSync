from PyQt6 import QtWidgets, QtGui, QtCore
import sys
import mysql.connector
from mysql.connector import Error
from config import conectar

class Ui_PrecioVentaAct(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)

        # Configuración del color de fondo
        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(230, 58, 59))  # Color #e63a3b
        brush.setStyle(QtCore.Qt.BrushStyle.SolidPattern)
        palette.setBrush(QtGui.QPalette.ColorRole.Window, brush)
        MainWindow.setPalette(palette)

        # Creación del widget central
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Etiqueta para el precio
        self.labelPrecio = QtWidgets.QLabel(parent=self.centralwidget)
        self.labelPrecio.setGeometry(QtCore.QRect(275, 240, 251, 20))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelPrecio.setFont(font)
        self.labelPrecio.setObjectName("labelPrecio")

        # Campo de entrada para el precio
        self.lineEditPrecio = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEditPrecio.setGeometry(QtCore.QRect(240, 270, 291, 26))
        self.lineEditPrecio.setObjectName("lineEditPrecio")

        # Etiqueta para el título
        self.labelTitulo = QtWidgets.QLabel(parent=self.centralwidget)
        self.labelTitulo.setGeometry(QtCore.QRect(125, 60, 751, 81))
        self.labelTitulo.setMinimumSize(QtCore.QSize(481, 81))
        font = QtGui.QFont()
        font.setFamily("ROG Fonts")
        font.setPointSize(16)
        font.setBold(False)
        self.labelTitulo.setFont(font)
        self.labelTitulo.setObjectName("labelTitulo")

        # Botón de actualización
        self.Actualizar = QtWidgets.QPushButton(parent=self.centralwidget)
        self.Actualizar.setGeometry(QtCore.QRect(310, 340, 141, 61))
        font.setPointSize(11)
        font.setBold(True)
        self.Actualizar.setFont(font)
        self.Actualizar.setObjectName("Actualizar")
        self.Actualizar.clicked.connect(self.actualizar_precio)

        # Campo de entrada para el ID del artículo
        self.lineEditID = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEditID.setGeometry(QtCore.QRect(90, 200, 631, 31))
        font.setPointSize(12)
        font.setBold(False)
        self.lineEditID.setFont(font)
        self.lineEditID.setObjectName("lineEditID")

        # Etiqueta para el ID del artículo
        self.LabelID = QtWidgets.QLabel(parent=self.centralwidget)
        self.LabelID.setGeometry(QtCore.QRect(90, 170, 631, 20))
        font.setPointSize(12)
        font.setBold(True)
        self.LabelID.setFont(font)
        self.LabelID.setObjectName("LabelID")

        MainWindow.setCentralWidget(self.centralwidget)

        # Configuración de la barra de menú
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        self.menubar.setObjectName("menubar")
        self.menuEmpleado = QtWidgets.QMenu(parent=self.menubar)
        self.menuEmpleado.setObjectName("menuEmpleado")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.menubar.addAction(self.menuEmpleado.menuAction())

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.labelPrecio.setText(_translate("MainWindow", "Nuevo precio de venta:"))
        self.labelTitulo.setText(_translate("MainWindow", "Actualizar Precio de Venta Articulo"))
        self.Actualizar.setText(_translate("MainWindow", "Actualizar"))
        self.LabelID.setText(_translate("MainWindow", "Introduce el ID del artículo:"))
        self.menuEmpleado.setTitle(_translate("MainWindow", "Empleado"))

    def actualizar_precio(self):
        articulo_id = self.lineEditID.text()
        nuevo_precio = self.lineEditPrecio.text()
        if articulo_id and nuevo_precio:
            try:
                nuevo_precio = float(nuevo_precio)
                self.actualizar_precioVenta(articulo_id, nuevo_precio)
            except ValueError:
                print("El precio debe ser un número.")

    def actualizar_precioVenta(self, articulo_id, nuevo_precio):
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("UPDATE articulos SET `Precio de Venta` = %s WHERE `ID del Artículo` = %s",
                           (nuevo_precio, articulo_id))
            conn.commit()
            QtWidgets.QMessageBox.information(None, "Éxito", "Precio de Venta actualizado exitosamente.")
        except Error as e:
            print(f"Error al actualizar el precio de venta: {e}")
        finally:
            if conn is not None and conn.is_connected():
                conn.close()

def conectar_a_base_de_datos():
    try:
        # Actualiza los parámetros de conexión según tu configuración
        return conectar()
    except Error as e:
        print(f"Error al conectar a la base de datos: {e}")
        return None

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_PrecioVentaAct()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
