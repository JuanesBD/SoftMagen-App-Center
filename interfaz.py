import sys  # Permite interactuar con el sistema

from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout , QLabel ,QSpacerItem
from PySide6.QtCore import Qt  # Importa la clase Qt para usar constantes de alineación
# Importa la aplicación, ventana y organizador vertical

from clientes import crear_clientes  # Importa la función que crea el botón   #AQUI SE IMPORTA CLIENTES
from estadisticas import crear_estadisticas  # Importa la función que crea el botón   #AQUI SE IMPORTA ESTADISTICAS 
from ideas import crear_ideas  # Importa la función que crea el botón   #AQUI SE IMPORTA IDEAS
from proyectos import crear_proyectos  # Importa la función que crea el botón   #AQUI SE IMPORTA PROYECTOS
from tareas import crear_tareas  # Importa la función que crea el botón   #AQUI SE IMPORTA TAREAS
from servicios import crear_servicios  # Importa la función que crea el botón   #AQUI SE IMPORTA SERVICIOS
from utilidades import crear_utilidades  # Importa la función que crea el botón   #AQUI SE IMPORTA UTILIDADES



def iniciar_app():


    ventana = QWidget()  # Crea una ventana
    ventana.setStyleSheet("""
    QWidget {
        background: qlineargradient(
            x1: 0, y1: 0,
            x2: 1, y2: 1,
            stop: 0 #080013,
            stop: 0.45 #17052B,
            stop: 1 #020308
        );
    }
""")  # Fondo oscuro con degradado morado hacia negro

    ventana.setWindowTitle("SoftMagen")  # Nombre de la ventana

    ventana.resize(1350, 800)  # Tamaño de la ventana

    
    
    titulo = QLabel("SOFTMAGEN")  # Crea un título para la ventana
    titulo.setStyleSheet("font-size: 59px; font-weight: bold; color: #333;")  # Estilo del título y tamaño

    # clientes ------------------------------------------

    clientes = crear_clientes()  # Crea el botón CLIENTES
    
    # estadisticas ------------------------------------------
    estadisticas = crear_estadisticas()  # Crea el botón ESTADISTICAS
    
    # ideas ------------------------------------------
    ideas = crear_ideas()  # Crea el botón IDEAS
    
    # proyectos ------------------------------------------
    proyectos = crear_proyectos()  # Crea el botón PROYECTOS
    
    # tareas ------------------------------------------
    tareas = crear_tareas()  # Crea el botón TAREAS
    
    # servicios ------------------------------------------
    servicios = crear_servicios()  # Crea el botón SERVICIOS

    # utilidades ------------------------------------------
    utilidades = crear_utilidades()  # Crea el botón UTILIDADES

    layout = QVBoxLayout()  # Crea un organizador vertical
    fila1 = QHBoxLayout()  # Crea un organizador horizontal para la primera fila
    fila2 = QHBoxLayout()  # Crea un organizador horizontal para la segunda fila
    
    
    layout.addWidget(titulo, alignment=Qt.AlignmentFlag.AlignCenter)  # Agrega el título al organizador y lo centra
    
    fila1.addWidget(clientes)  # Agrega el botón al organizador  # LAYOUT DE CLIENTES
    fila1.addWidget(estadisticas)  # Agrega el botón al organizador  # LAYOUT DE ESTADISTICAS
    fila1.addWidget(ideas)  # Agrega el botón al organizador  # LAYOUT DE IDEAS
    fila1.addWidget(proyectos)  # Agrega el botón al organizador  # LAYOUT DE PROYECTOS
    fila2.addWidget(tareas)  # Agrega el botón al organizador  # LAYOUT DE TAREAS
    fila2.addWidget(servicios)  # Agrega el botón al organizador  # LAYOUT DE SERVICIOS
    fila2.addWidget(utilidades)  # Agrega el botón al organizador  # LAYOUT DE UTILIDADES
    
    layout.addWidget(titulo)  # Agrega el título al organizador
    layout.addLayout(fila1)  # Agrega la primera fila al organizador vertical
    layout.addLayout(fila2)  # Agrega la segunda fila al organizador vertical

   
    # alineacion para jugar con las posiciones
    
    layout.setAlignment(Qt.AlignmentFlag.AlignTop)  # Alinea el organizador vertical en la parte superior
    
    #TAMAÑO DE LOS BOTONES
    clientes.setFixedSize(350, 200)  # Establece el tamaño del botón CLIENTES
    estadisticas.setFixedSize(350, 200)  
    ideas.setFixedSize(350, 200) 
    proyectos.setFixedSize(350, 200)  
    tareas.setFixedSize(350, 200)  
    servicios.setFixedSize(350, 200)  
    utilidades.setFixedSize(350, 200)  
    
    
   
    #ESTILO DE LOS BOTONES
    
    clientes.setStyleSheet("""
    background-color: rgba(255, 255, 255, 30);
    border: 1px solid rgba(255, 255, 255, 80);
    border-radius: 12px;
    font-size: 25px;
    color: #fff;
    """)  # Estilo del botón CLIENTES

    estadisticas.setStyleSheet("""
        background-color: rgba(255, 255, 255, 30);
        border: 1px solid rgba(255, 255, 255, 80);
        border-radius: 12px;
        font-size: 25px;
        color: #fff;
        """)  # Estilo del botón ESTADISTICAS

    ideas.setStyleSheet("""
        background-color: rgba(255, 255, 255, 30);
        border: 1px solid rgba(255, 255, 255, 80);
        border-radius: 12px;
        font-size: 25px;
        color: #fff;
        """)  # Estilo del botón IDEAS

    proyectos.setStyleSheet("""
        background-color: rgba(255, 255, 255, 30);
        border: 1px solid rgba(255, 255, 255, 80);
        border-radius: 12px;
        font-size: 25px;
        color: #fff;
        """)  # Estilo del botón PROYECTOS

    tareas.setStyleSheet("""
        background-color: rgba(255, 255, 255, 30);
        border: 1px solid rgba(255, 255, 255, 80);
        border-radius: 12px;
        font-size: 25px;
        color: #fff;
        """)  # Estilo del botón TAREAS

    servicios.setStyleSheet("""
        background-color: rgba(255, 255, 255, 30);
        border: 1px solid rgba(255, 255, 255, 80);
        border-radius: 12px;
        font-size: 25px;
        color: #fff;
        """)  # Estilo del botón SERVICIOS

    utilidades.setStyleSheet("""
        background-color: rgba(255, 255, 255, 30);
        border: 1px solid rgba(255, 255, 255, 80);
        border-radius: 12px;
        font-size: 25px;
        color: #fff;
        """)  # Estilo del botón UTILIDADES

    ventana.setLayout(layout)  # Coloca el organizador en la ventana
    ventana.show()  # Muestra la ventana
    return ventana  # Devuelve la ventana para mantenerla abierta

def centrar_ventana(ventana):
    # Obtiene el tamaño de la pantalla
    screen_geometry = QApplication.primaryScreen().geometry()
    screen_width = screen_geometry.width()
    screen_height = screen_geometry.height()

    # Obtiene el tamaño de la ventana
    window_width = ventana.width()
    window_height = ventana.height()

    # Calcula la posición para centrar la ventana
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2

    # Mueve la ventana a la posición calculada
    ventana.move(x, y   )