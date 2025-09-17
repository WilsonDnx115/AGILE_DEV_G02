import tkinter as tk
from tkinter import messagebox

# Clase para la aplicación de la anfitriona
class AnfitrionaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Reservas - Anfitriona")
        self.root.geometry("600x400")
        
        # Crear el panel lateral
        self.create_sidebar()
        
        # Crear el panel principal
        self.create_main_panel()
        
        # Simulaciones de datos
        self.mesas_disponibles = [1, 2, 3, 4, 5]  # Mesas disponibles
        self.reservas = {}  # Diccionario de reservas {mesa: (cliente, personas)}

    def create_sidebar(self):
        """Crea el menú lateral con las opciones"""
        sidebar = tk.Frame(self.root, width=200, height=400, bg='#ef6b00')
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        
        # Botones del menú lateral
        self.btn_consultar = tk.Button(sidebar, text="Consultar Mesas", command=self.consultar_mesas)
        self.btn_consultar.pack(fill=tk.X, pady=10)
        
        self.btn_reservar = tk.Button(sidebar, text="Registrar Reserva", command=self.registrar_reserva)
        self.btn_reservar.pack(fill=tk.X, pady=10)
        
        self.btn_modificar = tk.Button(sidebar, text="Modificar Reserva", command=self.modificar_reserva)
        self.btn_modificar.pack(fill=tk.X, pady=10)
        
        self.btn_nuevo_cliente = tk.Button(sidebar, text="Registrar Cliente", command=self.registrar_cliente)
        self.btn_nuevo_cliente.pack(fill=tk.X, pady=10)

    def create_main_panel(self):
        """Crea el panel principal con la vista de mesas disponibles"""
        self.main_panel = tk.Frame(self.root)
        self.main_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.title_label = tk.Label(self.main_panel, text="Bienvenida, Anfitriona", font=("Arial", 16))
        self.title_label.pack(pady=20)

        self.mesas_label = tk.Label(self.main_panel, text="Mesas Disponibles", font=("Arial", 14))
        self.mesas_label.pack()

        # Lista de mesas disponibles
        self.mesas_listbox = tk.Listbox(self.main_panel)
        self.mesas_listbox.pack(pady=10, fill=tk.BOTH, expand=True)
        self.update_mesas_listbox()

    def update_mesas_listbox(self):
        """Actualiza la lista de mesas disponibles"""
        self.mesas_listbox.delete(0, tk.END)
        for mesa in self.mesas_disponibles:
            self.mesas_listbox.insert(tk.END, f"Mesa {mesa}")

    def consultar_mesas(self):
        """Consulta la disponibilidad de mesas"""
        selected_mesa = self.mesas_listbox.curselection()
        if selected_mesa:
            mesa_id = self.mesas_disponibles[selected_mesa[0]]
            messagebox.showinfo("Consulta Mesa", f"La mesa {mesa_id} está disponible.")
        else:
            messagebox.showwarning("Seleccionar Mesa", "Por favor, selecciona una mesa para consultar.")
    
    def registrar_reserva(self):
        """Simula el registro de una nueva reserva"""
        selected_mesa = self.mesas_listbox.curselection()
        if selected_mesa:
            mesa_id = self.mesas_disponibles[selected_mesa[0]]
            cliente = tk.simpledialog.askstring("Registrar Reserva", "Nombre del cliente:")
            cantidad_personas = tk.simpledialog.askinteger("Registrar Reserva", "Cantidad de personas:")
            
            if cliente and cantidad_personas:
                self.reservas[mesa_id] = (cliente, cantidad_personas)
                self.mesas_disponibles.remove(mesa_id)
                messagebox.showinfo("Reserva Confirmada", f"Reserva para {cliente} en la mesa {mesa_id} registrada.")
                self.update_mesas_listbox()
            else:
                messagebox.showwarning("Reserva Incompleta", "Por favor, ingrese todos los datos requeridos.")
        else:
            messagebox.showwarning("Seleccionar Mesa", "Por favor, selecciona una mesa para registrar la reserva.")
    
    def modificar_reserva(self):
        """Simula la modificación de una reserva"""
        selected_mesa = self.mesas_listbox.curselection()
        if selected_mesa:
            mesa_id = self.mesas_disponibles[selected_mesa[0]]
            if mesa_id in self.reservas:
                cliente, cantidad_personas = self.reservas[mesa_id]
                new_cliente = tk.simpledialog.askstring("Modificar Reserva", f"Nombre actual: {cliente}\nNuevo nombre del cliente:")
                new_personas = tk.simpledialog.askinteger("Modificar Reserva", f"Cantidad actual: {cantidad_personas}\nNueva cantidad de personas:")
                
                if new_cliente and new_personas:
                    self.reservas[mesa_id] = (new_cliente, new_personas)
                    messagebox.showinfo("Reserva Modificada", f"Reserva para {new_cliente} modificada en la mesa {mesa_id}.")
                else:
                    messagebox.showwarning("Modificación Incompleta", "Por favor, ingrese todos los datos requeridos.")
            else:
                messagebox.showwarning("Reserva No Encontrada", "No hay reserva para esta mesa.")
        else:
            messagebox.showwarning("Seleccionar Mesa", "Por favor, selecciona una mesa para modificar la reserva.")
    
    def registrar_cliente(self):
        """Simula el registro de un nuevo cliente"""
        cliente = tk.simpledialog.askstring("Registrar Cliente", "Nombre del cliente:")
        if cliente:
            messagebox.showinfo("Cliente Registrado", f"Cliente {cliente} registrado exitosamente.")
        else:
            messagebox.showwarning("Cliente Incompleto", "Por favor, ingrese el nombre del cliente.")

# Crear la ventana principal
root = tk.Tk()
app = AnfitrionaApp(root)

# Ejecutar la aplicación
root.mainloop()