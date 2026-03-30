from logica.controlador import GestorLogico
from interfaz.ventana import PantallaPrincipal

if __name__ == "__main__":
    # Inicializamos la lógica de datos
    backend = GestorLogico()
    # Iniciamos la UI pasándole el backend
    app = PantallaPrincipal(backend)
    app.mainloop()