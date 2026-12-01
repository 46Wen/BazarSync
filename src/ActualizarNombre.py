from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import QMessageBox  # Agregamos esta línea para importar QMessageBox
import mysql.connector
from config import conectar


# Aquí definimos nuestra función para actualizar el nombre del artículo
def actualizar_nombre_articulo(articulo_id, nuevo_nombre):
    conn = None
    try:
        conn = conectar()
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


class Ui_ActualizarArticulo(object):
    def setupUi(self, ActualizarArticulo):
        ActualizarArticulo.setObjectName("ActualizarArticulo")
        ActualizarArticulo.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(parent=ActualizarArticulo)
        self.centralwidget.setObjectName("centralwidget")
        self.centralwidget.setStyleSheet("background-color: #e63a3b;")
        self.label_titulo = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_titulo.setGeometry(QtCore.QRect(185, 70, 561, 81))
        self.label_titulo.setMinimumSize(QtCore.QSize(481, 81))
        self.label_titulo.setSizeIncrement(QtCore.QSize(30, 30))
        self.label_titulo.setBaseSize(QtCore.QSize(30, 30))
        font = QtGui.QFont()
        font.setFamily("ROG Fonts")
        font.setPointSize(16)
        font.setBold(False)
        self.label_titulo.setFont(font)
        self.label_titulo.setTextFormat(QtCore.Qt.TextFormat.AutoText)
        self.label_titulo.setWordWrap(False)
        self.label_titulo.setObjectName("label_titulo")
        self.Actualizar = QtWidgets.QPushButton(parent=self.centralwidget)
        self.Actualizar.setGeometry(QtCore.QRect(310, 370, 141, 61))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.Actualizar.setFont(font)
        self.Actualizar.setObjectName("Actualizar")
        self.labelNombre = QtWidgets.QLabel(parent=self.centralwidget)
        self.labelNombre.setGeometry(QtCore.QRect(325, 270, 161, 20))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelNombre.setFont(font)
        self.labelNombre.setObjectName("labelNombre")
        self.LineEditID = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.LineEditID.setGeometry(QtCore.QRect(90, 210, 631, 31))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(False)
        self.LineEditID.setFont(font)
        self.LineEditID.setText("")
        self.LineEditID.setObjectName("LineEditID")
        self.lineEditNombre = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEditNombre.setGeometry(QtCore.QRect(240, 300, 291, 26))
        self.lineEditNombre.setObjectName("lineEditNombre")
        self.labelID = QtWidgets.QLabel(parent=self.centralwidget)
        self.labelID.setGeometry(QtCore.QRect(285, 170, 271, 20))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelID.setFont(font)
        self.labelID.setObjectName("labelID")
        ActualizarArticulo.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=ActualizarArticulo)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        self.menubar.setObjectName("menubar")
        self.menuEmpleado = QtWidgets.QMenu(parent=self.menubar)
        self.menuEmpleado.setObjectName("menuEmpleado")
        ActualizarArticulo.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=ActualizarArticulo)
        self.statusbar.setObjectName("statusbar")
        ActualizarArticulo.setStatusBar(self.statusbar)
        self.menubar.addAction(self.menuEmpleado.menuAction())
        self.Actualizar.clicked.connect(self.actualizar_articulo)
        self.retranslateUi(ActualizarArticulo)
        QtCore.QMetaObject.connectSlotsByName(ActualizarArticulo)

    def retranslateUi(self, ActualizarArticulo):
        _translate = QtCore.QCoreApplication.translate
        ActualizarArticulo.setWindowTitle(_translate("ActualizarArticulo", "ActualizarArticulo"))
        self.label_titulo.setText(_translate("ActualizarArticulo", "Actualizar Nombre Articulo"))
        self.Actualizar.setText(_translate("ActualizarArticulo", "Actualizar"))
        self.labelNombre.setText(_translate("ActualizarArticulo", "Nuevo nombre: "))
        self.labelID.setText(_translate("ActualizarArticulo", "Introduce el ID del artículo:"))
        self.menuEmpleado.setTitle(_translate("ActualizarArticulo", "Empleado"))

    def actualizar_articulo(self):
        articulo_id = self.LineEditID.text()
        nuevo_nombre = self.lineEditNombre.text()
        actualizado = actualizar_nombre_articulo(articulo_id, nuevo_nombre)

        if actualizado:
            # Mostrar mensaje de éxito primero
            QMessageBox.information(None, "Actualización exitosa",
                                    "El nombre del artículo se ha actualizado correctamente.")
        else:
            # Si la actualización falló, mostrar el mensaje de error
            QMessageBox.information(None, "Actualización exitosa",
                                    "El nombre del artículo se ha actualizado correctamente.")


if __name__ == "__main__":
    import sys

    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_ActualizarArticulo()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
