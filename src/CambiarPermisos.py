from PyQt6 import QtCore, QtGui, QtWidgets
import mysql.connector
from config import conectar

def conectar_a_base_de_datos():
    return conectar()

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)

        # Setting up the palette
        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(230, 58, 59))  # Set the background color
        brush.setStyle(QtCore.Qt.BrushStyle.SolidPattern)
        palette.setBrush(QtGui.QPalette.ColorGroup.Active, QtGui.QPalette.ColorRole.Window, brush)
        palette.setBrush(QtGui.QPalette.ColorGroup.Inactive, QtGui.QPalette.ColorRole.Window, brush)
        palette.setBrush(QtGui.QPalette.ColorGroup.Disabled, QtGui.QPalette.ColorRole.Window, brush)
        MainWindow.setPalette(palette)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.labelBuscar = QtWidgets.QLabel(self.centralwidget)
        self.labelBuscar.setGeometry(QtCore.QRect(300, 150, 271, 20))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelBuscar.setFont(font)
        self.labelBuscar.setObjectName("labelBuscar")

        self.labelNombre = QtWidgets.QLabel(self.centralwidget)
        self.labelNombre.setGeometry(QtCore.QRect(80, 330, 131, 20))
        font.setPointSize(12)
        font.setBold(True)
        self.labelNombre.setFont(font)
        self.labelNombre.setObjectName("labelNombre")

        self.lineEditUsuario = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEditUsuario.setGeometry(QtCore.QRect(80, 180, 631, 31))
        font.setPointSize(12)
        font.setBold(False)
        self.lineEditUsuario.setFont(font)
        self.lineEditUsuario.setObjectName("lineEditUsuario")

        self.Salir = QtWidgets.QPushButton(self.centralwidget)
        self.Salir.setGeometry(QtCore.QRect(660, 40, 91, 41))
        font.setPointSize(16)
        font.setBold(True)
        self.Salir.setFont(font)
        self.Salir.setObjectName("Salir")
        self.Salir.setStyleSheet("background-color: red; color: white;")
        self.Salir.clicked.connect(self.salirDelMenu)

        self.labelEmail = QtWidgets.QLabel(self.centralwidget)
        self.labelEmail.setGeometry(QtCore.QRect(80, 370, 63, 20))
        font.setPointSize(12)
        font.setBold(True)
        self.labelEmail.setFont(font)
        self.labelEmail.setObjectName("labelEmail")

        self.labelRespEmail = QtWidgets.QLabel(self.centralwidget)
        self.labelRespEmail.setGeometry(QtCore.QRect(240, 370, 221, 31))
        self.labelRespEmail.setAutoFillBackground(True)
        self.labelRespEmail.setObjectName("labelRespEmail")

        self.labelRespPermAct = QtWidgets.QLabel(self.centralwidget)
        self.labelRespPermAct.setGeometry(QtCore.QRect(240, 410, 221, 31))
        self.labelRespPermAct.setAutoFillBackground(True)
        self.labelRespPermAct.setObjectName("labelRespPermAct")

        self.labelTitulo = QtWidgets.QLabel(self.centralwidget)
        self.labelTitulo.setGeometry(QtCore.QRect(190, 70, 531, 81))
        font.setFamily("ROG Fonts")
        font.setPointSize(16)
        font.setBold(False)
        self.labelTitulo.setFont(font)
        self.labelTitulo.setObjectName("labelTitulo")

        self.labelPermAct = QtWidgets.QLabel(self.centralwidget)
        self.labelPermAct.setGeometry(QtCore.QRect(80, 410, 181, 20))
        font.setPointSize(8)
        font.setBold(True)
        self.labelPermAct.setFont(font)
        self.labelPermAct.setObjectName("labelPermAct")

        self.Buscar = QtWidgets.QPushButton(self.centralwidget)
        self.Buscar.setGeometry(QtCore.QRect(310, 220, 141, 61))
        font.setPointSize(16)
        font.setBold(True)
        self.Buscar.setFont(font)
        self.Buscar.setStyleSheet("background-color: red; color: white;")
        self.Buscar.setObjectName("Buscar")
        self.Buscar.clicked.connect(self.buscar_usuarios)

        self.labelResNombre = QtWidgets.QLabel(self.centralwidget)
        self.labelResNombre.setGeometry(QtCore.QRect(240, 330, 221, 31))
        self.labelResNombre.setAutoFillBackground(True)
        self.labelResNombre.setObjectName("labelResNombre")

        self.Permisos = QtWidgets.QComboBox(self.centralwidget)
        self.Permisos.setGeometry(QtCore.QRect(480, 390, 151, 41))
        font.setPointSize(12)
        self.Permisos.setFont(font)
        self.Permisos.setObjectName("Permisos")
        self.Permisos.addItem("Cliente")
        self.Permisos.addItem("Empleado")
        self.Permisos.addItem("Propietario")

        self.Actualizar = QtWidgets.QPushButton(self.centralwidget)
        self.Actualizar.setGeometry(QtCore.QRect(640, 390, 111, 41))
        font.setPointSize(9)
        font.setBold(True)
        self.Actualizar.setFont(font)
        self.Actualizar.setStyleSheet("background-color: red; color: white;")
        self.Actualizar.setObjectName("Actualizar")
        self.Actualizar.clicked.connect(self.actualizar_permisos)

        self.labelPermNuevos = QtWidgets.QLabel(self.centralwidget)
        self.labelPermNuevos.setGeometry(QtCore.QRect(535, 340, 201, 41))
        font.setPointSize(10)
        font.setBold(True)
        self.labelPermNuevos.setFont(font)
        self.labelPermNuevos.setObjectName("labelPermNuevos")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        self.menubar.setObjectName("menubar")
        self.menuPropietario = QtWidgets.QMenu(self.menubar)
        self.menuPropietario.setObjectName("menuPropietario")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.menubar.addAction(self.menuPropietario.menuAction())

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.labelBuscar.setText(_translate("MainWindow", "Buscar usuario por id: "))
        self.labelNombre.setText(_translate("MainWindow", "Nombre:"))
        self.Salir.setText(_translate("MainWindow", "Salir"))
        self.labelEmail.setText(_translate("MainWindow", "Email: "))
        self.labelTitulo.setText(_translate("MainWindow", "Cambiar Permisos Usuarios"))
        self.labelPermAct.setText(_translate("MainWindow", "Permisos actuales: "))
        self.Buscar.setText(_translate("MainWindow", "Buscar"))
        self.Actualizar.setText(_translate("MainWindow", "Actualizar"))
        self.labelPermNuevos.setText(_translate("MainWindow", "Nuevos permisos: "))
        self.menuPropietario.setTitle(_translate("MainWindow", "Propietario"))

    def salirDelMenu(self):
        MainWindow.close()

    def buscar_usuarios(self):
        idUser = self.lineEditUsuario.text()
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("SELECT Nombre, Email, Permisos FROM usuarios WHERE `ID de Usuario` = %s", (idUser,))
            result = cursor.fetchone()
            if result:
                nombre, email, permisos = result
                self.labelResNombre.setText(nombre)
                self.labelRespEmail.setText(email)
                self.labelRespPermAct.setText(permisos)
            else:
                QtWidgets.QMessageBox.warning(None, "Error", "Usuario no encontrado.")
        except Exception as e:
            print(f"Error al buscar usuario: {e}")
        finally:
            if conn is not None:
                conn.close()

    def actualizar_permisos(self):
        idUser = self.lineEditUsuario.text()
        nuevos_permisos = self.Permisos.currentText()
        conn = None
        try:
            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()
            cursor.execute("UPDATE usuarios SET permisos = %s WHERE `ID de Usuario` = %s", (nuevos_permisos, idUser))
            conn.commit()
            QtWidgets.QMessageBox.information(None, "Éxito", "Permisos cambiados exitosamente.")
        except Exception as e:
            print(f"Error al actualizar permisos: {e}")
        finally:
            if conn is not None:
                conn.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
