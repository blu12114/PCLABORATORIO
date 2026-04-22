import socket
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


# ---------------- SOCKET ----------------

def enviar_al_servidor(mensaje):
    host = "4.229.234.111"
    port = 5005

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            s.sendall((mensaje + "\n").encode("utf-8"))
            s.shutdown(socket.SHUT_WR)
            return s.recv(4096).decode("latin-1")
    except Exception as e:
        return f"Error: {e}"

# ---------------- ACCIONES ----------------

def accion_consultar():
    id_cli = entry_cliente.get().strip()
    if not id_cli:
        messagebox.showwarning("Advertencia", "Ingrese un ID de cliente")
        return
    mostrar_resultado(enviar_al_servidor(f"CONSULTA|{id_cli}"))

def accion_registrar_producto():
    nombre = entry_prod_nombre.get().strip()
    precio = entry_prod_precio.get().strip()
    if not nombre or not precio:
        messagebox.showwarning("Advertencia", "Complete todos los campos")
        return
    try:
        float(precio)
    except ValueError:
        messagebox.showerror("Error", "Precio inválido")
        return
    mostrar_resultado(enviar_al_servidor(f"REGISTRO_PROD|{nombre}|{precio}"))

def accion_pedido_simple():
    mostrar_resultado(
        enviar_al_servidor(
            f"NUEVO_PEDIDO|{entry_ps_cliente.get()}|{entry_ps_empleado.get()}|{entry_ps_fecha.get()}"
        )
    )

def accion_pedido_stock():
    mostrar_resultado(
        enviar_al_servidor(
            f"REGISTRAR_PEDIDO|{entry_pk_cliente.get()}|{entry_pk_empleado.get()}|{entry_pk_producto.get()}|{entry_pk_cantidad.get()}"
        )
    )

def mostrar_resultado(texto):
    text_area.delete(1.0, tk.END)
    text_area.insert(tk.END, texto)

# ---------------- VENTANA ----------------

ventana = tk.Tk()
ventana.title("Sistema Neptuno - Cliente Python")
ventana.geometry("700x450")

tabs = ttk.Notebook(ventana)
tabs.pack(expand=True, fill="both")

# ---------- PESTAÑA CONSULTAR ----------
tab1 = ttk.Frame(tabs)
tabs.add(tab1, text="Consultar Pedidos")

ttk.Label(tab1, text="ID Cliente:").pack(pady=5)
entry_cliente = ttk.Entry(tab1)
entry_cliente.pack()
ttk.Button(tab1, text="Consultar", command=accion_consultar).pack(pady=10)

# ---------- PESTAÑA PRODUCTO ----------
tab2 = ttk.Frame(tabs)
tabs.add(tab2, text="Registrar Producto")

ttk.Label(tab2, text="Nombre Producto:").pack(pady=5)
entry_prod_nombre = ttk.Entry(tab2)
entry_prod_nombre.pack()

ttk.Label(tab2, text="Precio:").pack(pady=5)
entry_prod_precio = ttk.Entry(tab2)
entry_prod_precio.pack()

ttk.Button(tab2, text="Registrar Producto", command=accion_registrar_producto).pack(pady=10)

# ---------- PESTAÑA PEDIDO SIMPLE ----------
tab3 = ttk.Frame(tabs)
tabs.add(tab3, text="Pedido Simple")

entry_ps_cliente = ttk.Entry(tab3)
entry_ps_empleado = ttk.Entry(tab3)
entry_ps_fecha = ttk.Entry(tab3)

ttk.Label(tab3, text="ID Cliente").pack()
entry_ps_cliente.pack()
ttk.Label(tab3, text="ID Empleado").pack()
entry_ps_empleado.pack()
ttk.Label(tab3, text="Fecha").pack()
entry_ps_fecha.pack()

ttk.Button(tab3, text="Registrar Pedido", command=accion_pedido_simple).pack(pady=10)

# ---------- PESTAÑA PEDIDO CON STOCK ----------
tab4 = ttk.Frame(tabs)
tabs.add(tab4, text="Pedido con Stock")

entry_pk_cliente = ttk.Entry(tab4)
entry_pk_empleado = ttk.Entry(tab4)
entry_pk_producto = ttk.Entry(tab4)
entry_pk_cantidad = ttk.Entry(tab4)

ttk.Label(tab4, text="ID Cliente").pack()
entry_pk_cliente.pack()
ttk.Label(tab4, text="ID Empleado").pack()
entry_pk_empleado.pack()
ttk.Label(tab4, text="ID Producto").pack()
entry_pk_producto.pack()
ttk.Label(tab4, text="Cantidad").pack()
entry_pk_cantidad.pack()

ttk.Button(tab4, text="Registrar Pedido con Stock", command=accion_pedido_stock).pack(pady=10)

# ---------- RESULTADOS ----------
text_area = tk.Text(ventana, height=6)
text_area.pack(fill="x", padx=10, pady=5)

ventana.mainloop()

