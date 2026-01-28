from enum import Enum

class EstadoPedido(Enum):
    CREADO = "creado"
    PAGADO = "pagado"
    ENVIADO = "enviado"

class Producto:
    def __init__(self, nombre: str, precio: float):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self.__nombre = nombre
        self.__precio = precio

    @property
    def nombre(self):
        return self.__nombre

    @property
    def precio(self):
        return self.__precio

class Pedido:
    def __init__(self):
        self.__productos = []
        self.__estado = EstadoPedido.CREADO
        self.__total = 0.0

    def agregar_producto(self, producto: Producto):
        if self.__estado != EstadoPedido.CREADO:
            raise Exception("Solo se pueden agregar productos si el pedido está en estado creado.")
        self.__productos.append(producto)
        self.__total += producto.precio

    def pagar(self):
        if self.__estado == EstadoPedido.PAGADO:
            raise Exception("El pedido ya ha sido pagado.")
        if self.__estado != EstadoPedido.CREADO:
            raise Exception("El pedido no está en estado creado, no se puede pagar.")
        if self.__total <= 0:
            raise Exception("El importe total no puede ser negativo o cero para pagar.")
        self.__estado = EstadoPedido.PAGADO

    def enviar(self):
        if self.__estado != EstadoPedido.PAGADO:
            raise Exception("El pedido no puede enviarse si no está pagado.")
        self.__estado = EstadoPedido.ENVIADO

    @property
    def estado(self):
        return self.__estado.value

    @property
    def total(self):
        return self.__total

    def mostrar_pedido(self):
        print(f"Estado del pedido: {self.estado}")
        print(f"Total: {self.total:.2f}")
        print("Productos:")
        for p in self.__productos:
            print(f"- {p.nombre}: {p.precio:.2f}")

def main():
    pedido = Pedido()
    p1 = Producto("Camiseta", 15.50)
    p2 = Producto("Pantalón", 35.40)

    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    pedido.mostrar_pedido()

    print("\nPagando pedido...")
    pedido.pagar()
    pedido.mostrar_pedido()

    print("\nEnviando pedido...")
    pedido.enviar()
    pedido.mostrar_pedido()

if __name__ == "__main__":
    main()