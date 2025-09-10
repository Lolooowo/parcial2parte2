import tkinter as tk
class Notify:
    def MostrarMensaje(self, producto):
        pass

class Pedido:
    def __init__(self,codigo, nombreC, producto, cantidad, prioridad):
        self.codigo = codigo
        self.nombreC = nombreC
        self.producto = producto
        self.cantidad = cantidad
        self.prioridad = prioridad
class Mod_Pedidos:
    def __init__(self,):
        self.pedidos = {}
        self.cargarPedidos()


    def cargarPedidos(self):
        with open('pedidos.txt', 'r',encoding="UTF-8") as archivo:
            try:
                for linea in archivo:
                    linea=linea.strip()
                    if linea:
                        codPedido,nombreC,producto,cantidad,prioridad = linea.split(':')
                        self.pedidos[codPedido]={
                            "nombreC":nombreC,
                            "producto":producto,
                            "cantidad":cantidad,
                            "prioridad":prioridad
                        }
                print("Se han importado los pedidos correctamente")
            except(FileNotFoundError):
                print("No se ha encontrado el archivo, se creará uno al guardar.")
    def guardarPedidos(self):
        with open('pedidos.txt', 'w', encoding="UTF-8") as archivo:
            for codigo, valor in self.pedidos.items():
                archivo.write(f"{codigo}:{valor['nombreC']}:{valor["producto"]}:{valor["cantidad"]}:{valor["prioridad"]}\n")
class Prioridad:
    def __init__(self,):
        self.PrioridadPedidos = {}
        self.mostrarPedidos()
    def mostrarPedidos(self):
        for codigo, valor in modPedidos.pedidos.items():
            if valor["prioridad"]=="urgente":
                self.PrioridadPedidos[codigo]={
                    "nombreC":valor["nombreC"],
                    "producto":valor["producto"],
                    "cantidad":valor["cantidad"],
                    "prioridad":valor["prioridad"]
                }
        for codigo, valor in modPedidos.pedidos.items():
            if valor["prioridad"]!="urgente":
                self.PrioridadPedidos[codigo]={
                    "nombreC":valor["nombreC"],
                    "producto":valor["producto"],
                    "cantidad":valor["cantidad"],
                    "prioridad":valor["prioridad"]
                }

class NotificarPorVentana(Notify):
    def MostrarMensaje(self, pedido ):
        if pedido.prioridad=="urgente":
            ventana = tk.Tk()
            ventana.geometry("800x600")
            ventana.title("PEDIDO URGENTE")
            ventana.mainloop()
            titulo = tk.Label(ventana, text="Se ha recibido un producto urgente.", font=("Arial", 20, "bold"), fg="red")
            titulo.pack(padx=10,pady=10)
            nombre = tk.Label(ventana, text=f"Nombre del cliente: {pedido.nombreC}", font=("Arial", 16))
            nombre.pack(padx=10,pady=10)
            orden = tk.Label(ventana, text=f"{pedido.cantidad} X {pedido.producto}", font=("Arial", 16))
            orden.pack(padx=10,pady=10)
            hecho = tk.Button(ventana, text="Entregado.", font=("Arial", 12, "bold"), command=ventana.destroy)
            hecho.pack(padx=10,pady=10)
            ventana.mainloop()

        else:
            ventana = tk.Tk()
            ventana.geometry("800x600")
            ventana.title("PEDIDO INGRESADO")
            titulo = tk.Label(ventana, text="Se ha registrado correctamente el pedido sin urgencia.", font=("Arial", 20, "bold"), fg="red")
            titulo.pack(padx=10,pady=10)
            aceptar= tk.Button(ventana, text="Aceptar.", font=("Arial", 12, "bold"), command=ventana.destroy)
            aceptar.pack(padx=10,pady=10)
            ventana.mainloop()





notificacion = Notify()
modPedidos = Mod_Pedidos()
prioridad = Prioridad()
nofiticacion = NotificarPorVentana()
while True:
    try:
        print("Cafetería Cuatro Noches.")
        print("1. Ingresar un pedido.")
        print("2. Mostrar los pedidos.")
        print("3. SALIR")
        opcion = int(input("Ingrese una opcion: "))
        match opcion:
            case 1:
                codigo = input("Ingrese el codigo del pedido: ")
                nombreC=input("Ingrese el nombre del cliente: ")
                producto=input("Ingrese el producto: ")
                cantidad=input("Ingrese la cantidad del producto: ")
                prioridad=input("Ingrese la prioridad del producto (urgente o normal): ")
                nuevoPedido = Pedido(codigo,nombreC,producto,cantidad,prioridad)
                modPedidos.pedidos[codigo]={
                    "nombreC":nombreC,
                    "producto":producto,
                    "cantidad":cantidad,
                    "prioridad":prioridad
                }
                modPedidos.guardarPedidos()
                modPedidos.cargarPedidos()
                notificacion.MostrarMensaje(nuevoPedido)
                print("Se ha ingresado el pedido correctamente")
            case 2:
                print("Mostrando pedidos en orden de prioridad.")
                for cod,valor in prioridad.PrioridadPedidos.items():
                    print(f"{valor["prioridad"].upper()}")
                    print(f"{valor['nombreC']}")
                    print(f"{valor['cantidad']} X {valor['producto']}")
                    print(f"")
            case 3:
                print("Saliendo del programa...")
                modPedidos.guardarPedidos()
                break
    except(ValueError):
        print("Ingrese una opcion correcta.")