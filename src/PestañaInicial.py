from PyQt6 import QtCore, QtGui, QtWidgets
from config import ruta_asset

class Ui_PestañaInicial(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(821, 510)

        palette = QtGui.QPalette()
        palette.setColor(QtGui.QPalette.ColorGroup.Active, QtGui.QPalette.ColorRole.Window, QtGui.QColor(202, 73, 67))
        MainWindow.setPalette(palette)

        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.pushButton = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(20, 180, 201, 81))
        self.pushButton.setObjectName("pushButton")
        self.pushButton.setText("Registrarse")
        self.pushButton.clicked.connect(self.open_crear_cuenta)

        self.pushButton_2 = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(20, 310, 201, 81))
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_2.setText("Iniciar Sesión")
        self.pushButton_2.clicked.connect(self.open_iniciar_sesion)

        self.label_3 = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(0, 0, 841, 441))
        self.label_3.setPixmap(QtGui.QPixmap(ruta_asset("logo_grande.png")))
        self.label_3.setScaledContents(True)
        self.label_3.setObjectName("label_3")

        self.label_2 = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(460, 100, 381, 251))
        self.label_2.setPixmap(QtGui.QPixmap(ruta_asset("logo.png")))
        self.label_2.setScaledContents(True)
        self.label_2.setObjectName("label_2")

        self.label_4 = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(10, 40, 281, 81))
        self.label_4.setObjectName("label_4")

        self.pushButton_3 = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(690, 10, 111, 31))
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_3.setText("Salir")
        self.pushButton_3.clicked.connect(self.close_application)

        self.label_3.raise_()
        self.pushButton_2.raise_()
        self.label_2.raise_()
        self.label_4.raise_()
        self.pushButton_3.raise_()
        self.pushButton.raise_()

        MainWindow.setCentralWidget(self.centralwidget)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def open_crear_cuenta(self):
        from CrearCuenta import Ui_CrearCuenta
        self.crear_cuenta_window = QtWidgets.QMainWindow()
        self.ui =  Ui_CrearCuenta()
        self.ui.setupUi(self.crear_cuenta_window)
        self.crear_cuenta_window.show()

    def open_iniciar_sesion(self):
        from IniciarSesion import Ui_IniciarSesion
        self.iniciar_sesion_window = QtWidgets.QMainWindow()
        self.ui_iniciar_sesion = Ui_IniciarSesion()
        self.ui_iniciar_sesion.setupUi(self.iniciar_sesion_window)
        self.iniciar_sesion_window.show()

    def close_application(self):
        QtWidgets.QApplication.quit()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_PestañaInicial()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
