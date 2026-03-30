from nucleo.entidad import TareaObjeto

class GestorLogico:
    def __init__(self):
        self._coleccion = []
        self._auto_incremento = 1

    def registrar(self, texto):
        if texto.strip():
            nueva = TareaObjeto(self._auto_incremento, texto.strip())
            self._coleccion.append(nueva)
            self._auto_incremento += 1
            return True
        return False

    def finalizar(self, id_tarea):
        for t in self._coleccion:
            if t.identificador == id_tarea:
                t.esta_lista = True
                break

    def remover(self, id_tarea):
        self._coleccion = [t for t in self._coleccion if t.identificador != id_tarea]

    def obtener_todas(self):
        return self._coleccion