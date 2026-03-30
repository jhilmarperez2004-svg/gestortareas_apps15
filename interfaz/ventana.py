import tkinter as tk
from tkinter import ttk

class PantallaPrincipal(tk.Tk):
    def __init__(self, motor_logico):
        super().__init__()
        self.motor = motor_logico
        self.title("Mis Pendientes v1.0")
        self.geometry("500x450")
        self.config(padx=20, pady=20)

        # Campo de escritura
        self.input_texto = ttk.Entry(self, font=("Arial", 12))
        self.input_texto.pack(fill=tk.X, pady=10)
        # EVENTO TECLADO: Enter para agregar
        self.input_texto.bind("<Return>", lambda e: self.accion_guardar())

        # Botonera
        marco_btns = ttk.Frame(self)
        marco_btns.pack(pady=10)
        
        ttk.Button(marco_btns, text="Agregar", command=self.accion_guardar).pack(side=tk.LEFT, padx=5)
        ttk.Button(marco_btns, text="Completar", command=self.accion_completar).pack(side=tk.LEFT, padx=5)
        ttk.Button(marco_btns, text="Borrar", command=self.accion_borrar).pack(side=tk.LEFT, padx=5)

        # Lista visual (Treeview)
        self.tabla = ttk.Treeview(self, columns=("ID", "Tarea", "Estado"), show="headings")
        self.tabla.heading("ID", text="#")
        self.tabla.heading("Tarea", text="Descripción")
        self.tabla.heading("Estado", text="Situación")
        self.tabla.column("ID", width=40)
        self.tabla.pack(fill=tk.BOTH, expand=True)

        # EVENTO RATÓN: Doble clic para completar
        self.tabla.bind("<Double-1>", lambda e: self.accion_completar())

    def accion_guardar(self):
        if self.motor.registrar(self.input_texto.get()):
            self.input_texto.delete(0, tk.END)
            self.refrescar_tabla()

    def accion_completar(self):
        seleccion = self.tabla.selection()
        if seleccion:
            item_id = self.tabla.item(seleccion[0])['values'][0]
            self.motor.finalizar(item_id)
            self.refrescar_tabla()

    def accion_borrar(self):
        seleccion = self.tabla.selection()
        if seleccion:
            item_id = self.tabla.item(seleccion[0])['values'][0]
            self.motor.remover(item_id)
            self.refrescar_tabla()

    def refrescar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        
        for t in self.motor.obtener_todas():
            status = "✅ FINALIZADA" if t.esta_lista else "⏳ Pendiente"
            self.tabla.insert("", tk.END, values=(t.identificador, t.texto_tarea, status))