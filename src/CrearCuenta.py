from PyQt6 import QtCore, QtGui, QtWidgets
import bcrypt
from main import conectar_a_base_de_datos, generar_id_usuario
from config import ruta_asset

class Ui_CrearCuenta(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(654, 442)
        MainWindow.setStyleSheet("background-color: rgb(202, 73, 67);")

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.label_4 = self.createLabel(self.centralwidget, 220, 10, 251, 26, "ROG Fonts", 16, "Crear Cuenta", "color: rgb(255, 255, 255);")

        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(380, 140, 271, 191))
        self.label.setPixmap(QtGui.QPixmap(ruta_asset("logo.png")))
        self.label.setScaledContents(True)
        self.label.setObjectName("label")

        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setGeometry(QtCore.QRect(10, 105, 411, 221))
        self.widget.setObjectName("widget")

        self.verticalLayout = QtWidgets.QVBoxLayout(self.widget)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setObjectName("verticalLayout")

        self.InsertUserName = self.createLabel(self.widget, font_family="Arial Black", font_size=11, text="Inserta un Nombre De Usuario:", stylesheet="color: rgb(255, 255, 255); font: 900 11pt 'Arial Black';")
        self.verticalLayout.addWidget(self.InsertUserName)
        self.LineEditUser = self.createLineEdit(self.widget, "font: 9pt 'Arial';")
        self.verticalLayout.addWidget(self.LineEditUser)

        self.InsertContrasenia = self.createLabel(self.widget, font_family="Arial Black", font_size=11, text="Inserta una Contraseña:", stylesheet="color: rgb(255, 255, 255); font: 900 11pt 'Arial Black';")
        self.verticalLayout.addWidget(self.InsertContrasenia)
        self.LineEditContr = self.createLineEdit(self.widget, "font: 9pt 'Arial';")
        self.verticalLayout.addWidget(self.LineEditContr)

        self.InsertEmail = self.createLabel(self.widget, font_family="Arial Black", font_size=11, text="Inserta un Email:", stylesheet="color: rgb(255, 255, 255); font: 900 11pt 'Arial Black';")
        self.verticalLayout.addWidget(self.InsertEmail)
        self.LineEditmail = self.createLineEdit(self.widget, "font: 9pt 'Arial';")
        self.verticalLayout.addWidget(self.LineEditmail)

        self.pushButton = self.createButton(self.centralwidget, 520, 350, 111, 31, "Guardar", "QPushButton{border-color: rgb(249, 249, 249); background-color: rgb(195, 69, 65); font: 11pt 'Arial Rounded MT Bold'; color: rgb(255, 255, 255);}")
        self.pushButton.clicked.connect(self.guardarDatos)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 654, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)

        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def createLabel(self, parent, x=None, y=None, width=None, height=None, font_family=None, font_size=None, text=None, stylesheet=None):
        label = QtWidgets.QLabel(parent)
        if x is not None and y is not None and width is not None and height is not None:
            label.setGeometry(QtCore.QRect(x, y, width, height))
        if font_family and font_size:
            font = QtGui.QFont()
            font.setFamily(font_family)
            font.setPointSize(font_size)
            label.setFont(font)
        if text:
            label.setText(text)
        if stylesheet:
            label.setStyleSheet(stylesheet)
        label.setWordWrap(True)
        label.setObjectName(text if text else "label")
        return label

    def createLineEdit(self, parent, stylesheet=None):
        lineEdit = QtWidgets.QLineEdit(parent)
        if stylesheet:
            lineEdit.setStyleSheet(stylesheet)
        lineEdit.setObjectName("lineEdit")
        return lineEdit

    def createButton(self, parent, x, y, width, height, text, stylesheet):
        button = QtWidgets.QPushButton(parent)
        button.setGeometry(QtCore.QRect(x, y, width, height))
        button.setText(text)
        button.setStyleSheet(stylesheet)
        button.setObjectName(text)
        return button

    def guardarDatos(self):
        nombre_de_usuario = self.LineEditUser.text()
        contrasenia = self.LineEditContr.text()
        email = self.LineEditmail.text()

        if nombre_de_usuario and contrasenia and email:
            tipo_usuario = "Cliente"
            id_usuario = generar_id_usuario(nombre_de_usuario, tipo_usuario)

            conn = conectar_a_base_de_datos()
            cursor = conn.cursor()

            # Encripta la contraseña antes de almacenarla
            contrasenia_encriptada = bcrypt.hashpw(contrasenia.encode('utf-8'), bcrypt.gensalt())

            try:
                cursor.execute("INSERT INTO usuarios (`ID de Usuario`, `Nombre`, `Contrasena`, `Permisos`, `Email`) "
                               "VALUES (%s, %s, %s, %s, %s)",
                               (id_usuario, nombre_de_usuario, contrasenia_encriptada, tipo_usuario, email))
                conn.commit()
                QtWidgets.QMessageBox.information(None, "Éxito", "Usuario creado exitosamente.")
            except Exception as e:
                print(f"Error al crear el usuario: {e}")
            finally:
                conn.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_CrearCuenta()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())

