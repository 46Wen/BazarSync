from PyQt6 import QtWidgets, QtGui, QtCore
import bcrypt  # Importar bcrypt para la verificación de contraseñas
from main import conectar_a_base_de_datos
import sys
from config import ruta_asset


class Ui_IniciarSesion(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.centralwidget.setStyleSheet("background-color: #ca4943;")

        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(230, 0, 351, 241))
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap(ruta_asset("logo.png")))
        self.label.setScaledContents(True)
        self.label.setObjectName("label")

        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(300, 210, 251, 26))
        font = QtGui.QFont()
        font.setFamily("ROG Fonts")
        font.setPointSize(16)
        self.label_5.setFont(font)
        self.label_5.setStyleSheet("color: rgb(255, 255, 255);")
        self.label_5.setObjectName("label_5")
        self.label_5.setText("Iniciar Sesion")

        self.layoutWidget = QtWidgets.QWidget(self.centralwidget)
        self.layoutWidget.setGeometry(QtCore.QRect(200, 260, 411, 221))
        self.layoutWidget.setObjectName("layoutWidget")

        self.verticalLayout = QtWidgets.QVBoxLayout(self.layoutWidget)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setObjectName("verticalLayout")

        self.InsertUserName = QtWidgets.QLabel(self.layoutWidget)
        font = QtGui.QFont()
        font.setFamily("Arial Black")
        font.setPointSize(11)
        self.InsertUserName.setFont(font)
        self.InsertUserName.setStyleSheet("color: rgb(255, 255, 255);\n"
                                          "font: 900 11pt \"Arial Black\";")
        self.InsertUserName.setWordWrap(True)
        self.InsertUserName.setObjectName("InsertUserName")
        self.InsertUserName.setText("Inserta tu Nombre de Usuario:")
        self.verticalLayout.addWidget(self.InsertUserName)

        self.LineEditUser = QtWidgets.QLineEdit(self.layoutWidget)
        self.LineEditUser.setStyleSheet("font: 9pt \"Arial\";")
        self.LineEditUser.setObjectName("LineEditUser")
        self.verticalLayout.addWidget(self.LineEditUser)

        self.InsertContrasenia = QtWidgets.QLabel(self.layoutWidget)
        font = QtGui.QFont()
        font.setFamily("Arial Black")
        font.setPointSize(11)
        self.InsertContrasenia.setFont(font)
        self.InsertContrasenia.setStyleSheet("color: rgb(255, 255, 255);\n"
                                             "font: 900 11pt \"Arial Black\";")
        self.InsertContrasenia.setWordWrap(True)
        self.InsertContrasenia.setObjectName("InsertContrasenia")
        self.InsertContrasenia.setText("Inserta tu Contraseña:")
        self.verticalLayout.addWidget(self.InsertContrasenia)

        self.LineEditContr = QtWidgets.QLineEdit(self.layoutWidget)
        self.LineEditContr.setStyleSheet("font: 9pt \"Arial\";")
        self.LineEditContr.setObjectName("LineEditContr")
        self.LineEditContr.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.verticalLayout.addWidget(self.LineEditContr)

        self.MostContrBox = QtWidgets.QCheckBox(self.centralwidget)
        self.MostContrBox.setGeometry(QtCore.QRect(200, 500, 171, 22))
        self.MostContrBox.setStyleSheet("color: rgb(255, 255, 255);\n"
                                        "font: 11pt \"Segoe UI\";")
        self.MostContrBox.setObjectName("MostContrBox")
        self.MostContrBox.setText("Mostrar Contraseña")

        self.Siguientemenu = QtWidgets.QPushButton(self.centralwidget)
        self.Siguientemenu.setGeometry(QtCore.QRect(610, 510, 151, 31))
        self.Siguientemenu.setStyleSheet("QPushButton{\n"
                                         "    border-color: rgb(249, 249, 249);\n"
                                         "    background-color: rgb(195, 69, 65);\n"
                                         "    font: 12pt \"Arial Rounded MT Bold\";\n"
                                         "    color: rgb(255, 255, 255);\n"
                                         "}")
        self.Siguientemenu.setObjectName("Siguientemenu")
        self.Siguientemenu.setText("Siguiente")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # Connect the checkbox to the function to show/hide the password
        self.MostContrBox.stateChanged.connect(self.toggle_password_visibility)
        # Connect the login button to the authentication function
        self.Siguientemenu.clicked.connect(self.login)

        self.MainWindow = MainWindow  # Mantener una referencia a la ventana principal

    def toggle_password_visibility(self, state):
        if state == QtCore.Qt.CheckState.Checked.value:
            self.LineEditContr.setEchoMode(QtWidgets.QLineEdit.EchoMode.Normal)
        else:
            self.LineEditContr.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)

    def autenticar_usuario(self, nombre_de_usuario, contrasenia):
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
            return None
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def login(self):
        nombre_de_usuario = self.LineEditUser.text()
        contrasenia = self.LineEditContr.text()

        # Autenticar al usuario
        permisos = self.autenticar_usuario(nombre_de_usuario, contrasenia)

        # Manejar los permisos obtenidos
        if permisos == "Cliente":
            self.mostrar_menu_cliente()
            self.MainWindow.close()
        elif permisos == "Empleado":
            self.mostrar_menu_empleado()
            self.MainWindow.close()
        elif permisos == "Propietario":
            self.mostrar_menu_propietario()
            self.MainWindow.close()
        else:
            QtWidgets.QMessageBox.warning(self.MainWindow, "Error", "Nombre de usuario o contraseña incorrectos")

    def mostrar_menu_cliente(self):
        from VistaCliente import Ui_VistaCliente
        self.menu_cliente = QtWidgets.QMainWindow()
        self.ui_cliente = Ui_VistaCliente()
        self.ui_cliente.setupUi(self.menu_cliente)
        self.menu_cliente.show()

    def mostrar_menu_empleado(self):
        from VistaEmpleado import Ui_VistaEmpleado
        self.menu_empleado = QtWidgets.QMainWindow()
        self.ui_empleado = Ui_VistaEmpleado()
        self.ui_empleado.setupUi(self.menu_empleado)
        self.menu_empleado.show()

    def mostrar_menu_propietario(self):
        from MenuPropietario import Ui_MenuPropietario
        self.menu_propietario = QtWidgets.QMainWindow()
        self.ui_propietario = Ui_MenuPropietario()
        self.ui_propietario.setupUi(self.menu_propietario)
        self.menu_propietario.show()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_IniciarSesion()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())