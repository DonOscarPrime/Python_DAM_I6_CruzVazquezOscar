El sistema es una gestión de pedidos que controla el ciclo de vida de un pedido desde su creación, pasando por el pago, hasta el envío. Permite agregar productos a un pedido y asegura que las acciones se realicen en el orden correcto y bajo condiciones válidas.

Las clases que componen el sistema son tres: EstadoPedido, Producto y Pedido.

La clase EstadoPedido es un enumerado que representa los posibles estados de un pedido: creado, pagado y enviado.

La clase Producto representa un producto con dos atributos: nombre y precio. Además, valida que el precio no sea negativo cuando se crea una instancia.

La clase Pedido representa un pedido que contiene una lista de productos, controla su estado actual y mantiene el total acumulado del pedido. Sus responsabilidades incluyen gestionar la lista de productos, controlar el cambio de estado para que las operaciones (agregar productos, pagar, enviar) se realicen en el orden correcto, calcular el total del pedido y mostrar toda la información relevante. También protege la integridad del pedido mediante validaciones que evitan estados inconsistentes.

El estado que se protege con la clase Pedido es el ciclo de vida del pedido: solo se pueden agregar productos cuando el pedido está en estado creado; el pedido solo puede pagarse si está creado y tiene un total mayor que cero; y el pedido solo puede enviarse si ya ha sido pagado. Esto garantiza que no se repitan o se salten estados, manteniendo la coherencia del proceso.