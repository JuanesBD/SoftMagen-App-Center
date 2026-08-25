import sys  # Permite interactuar con el sistema
from interfaz import iniciar_app  # Importa la función iniciar_app desde el archivo interfaz.py

from PySide6.QtWidgets import QApplication, QWidget, QLabel,QVBoxLayout
# Importa la aplicación, ventana y QLabel

from PySide6.QtGui import QPixmap
# Permite cargar imágenes
from PySide6.QtCore import Qt ,QTimer  # Importa las opciones de Qt 


def iniciar_splash():

    app = QApplication(sys.argv)  # Crea la aplicación

    splash = QWidget()  # Crea la ventana de inicio
    
    splash.setWindowFlags(Qt.FramelessWindowHint)  # Elimina los bordes y la barra de Windows
    
    splash.setStyleSheet("background-color: black;")  # Fondo negro de la Splash
    
    
    def abrir_app():
        global ventana_principal  # Permite usar esta variable fuera de esta función

        ventana_principal = iniciar_app()  # Guarda aquí la ventana principal
        splash.close()  # Cierra la Splash
        
        pantalla = QApplication.primaryScreen().availableGeometry()
        x = (pantalla.width() - ventana_principal.width()) // 2
        y = (pantalla.height() - ventana_principal.height()) // 2
        ventana_principal.move(x, y)

        ventana_principal.show()  # Muestra la ventana principal

    QTimer.singleShot(2000, abrir_app)  # Abre la aplicación después de 2 segundos

    splash.setWindowTitle("SoftMagen")  # Nombre de la ventana

    splash.resize(600, 350)  # Tamaño de la pantalla de inicio
    
    pantalla = app.primaryScreen().availableGeometry()
    x = (pantalla.width() - splash.width()) // 2 
    y = (pantalla.height() - splash.height()) // 2
    splash.move(x, y)
    
    logo = QLabel()  # Crea un espacio para mostrar el logo

    imagen = QPixmap("resources/softmagen.png")  # Carga el logo desde la carpeta resources

    logo.setPixmap(imagen)  # Coloca la imagen en el QLabel
    layout = QVBoxLayout()  # Crea un organizador vertical

    layout.addWidget(logo)  # Agrega el logo al organizador

    splash.setLayout(layout)  # Coloca el organizador dentro de la ventana
    
    splash.show()  # Muestra la pantalla de inicio

    sys.exit(app.exec())  # Mantiene la aplicación funcionando