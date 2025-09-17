import tkinter as tk
from tkinter import messagebox

class MozoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Interfaz de Mozo")
        self.root.geometry("500x400")

        self.mesas = [
            {"numero": 1, "estado": "Pendiente", "pedido": []},
            {"numero": 2, "estado": "Listo para servir", "pedido": ["1/4 pollo a la leña", "2L Coca-Cola"]},
            {"numero": 3, "estado": "Pendiente", "pedido": []},
            {"numero": 4, "estado": "Listo para servir", "pedido": ["2 Pollos a la brasa", "1 Ensalda fresca"]},
        ]

        self.create_widgets()

    def create_widgets(self):
        # Título
        tk.Label(self.root, text="Interfaz de Mozo", font=("Helvetica", 16)).pack(pady=10)

        # Lista de mesas
        self.mesas_listbox = tk.Listbox(self.root, height=10, width=50, selectmode=tk.SINGLE)
        self.update_mesas_listbox()
        self.mesas_listbox.pack(pady=10)

        # Botón para generar nueva comanda
        self.new_order_button = tk.Button(self.root, text="Generar Nueva Comanda", command=self.generar_comanda)
        self.new_order_button.pack(pady=10)

        # Notificación de cambios de estado de pedidos
        self.notification_label = tk.Label(self.root, text="Notificaciones: Ninguna", font=("Helvetica", 10))
        self.notification_label.pack(pady=10)

    def update_mesas_listbox(self):
        """ Actualiza la lista de mesas con su estado actual """
        self.mesas_listbox.delete(0, tk.END)
        for mesa in self.mesas:
            self.mesas_listbox.insert(tk.END, f"Mesa {mesa['numero']} - Estado: {mesa['estado']}")

    def generar_comanda(self):
        """ Genera una nueva comanda para la mesa seleccionada """
        selected_mesa_index = self.mesas_listbox.curselection()
        if not selected_mesa_index:
            messagebox.showerror("Error", "Por favor, seleccione una mesa.")
            return

        selected_mesa_index = selected_mesa_index[0]
        selected_mesa = self.mesas[selected_mesa_index]
        
        # Solicitar productos del cliente
        productos = self.pedir_productos()
        if productos:
            selected_mesa['pedido'] = productos
            selected_mesa['estado'] = "Pendiente"
            self.update_mesas_listbox()
            self.notification_label.config(text=f"Notificación: Comanda generada para la Mesa {selected_mesa['numero']}.")
        else:
            self.notification_label.config(text="Notificación: No se generó comanda.")

    def pedir_productos(self):
        """ Pide los productos de la comanda al usuario """
        productos = []
        while True:
            producto = simpledialog.askstring("Nueva Comanda", "Ingrese un producto (o 'done' para terminar):")
            if producto.lower() == 'done':
                break
            elif producto:
                productos.append(producto)
        return productos

if __name__ == "__main__":
    import tkinter.simpledialog as simpledialog
    root = tk.Tk()
    app = MozoApp(root)
    root.mainloop()
