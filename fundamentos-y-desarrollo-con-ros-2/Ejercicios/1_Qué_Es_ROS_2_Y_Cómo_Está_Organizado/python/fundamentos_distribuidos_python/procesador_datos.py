import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Int32


class ProcesadorDatos(Node):
    def __init__(self) -> None:
        super().__init__("procesador_datos_python")
        self._subscription = self.create_subscription(
            Int32,
            "/fundamentos/lectura",
            self._procesar_medida,
            10,
        )

    def _procesar_medida(self, mensaje: Int32) -> None:
        resultado = mensaje.data * 2
        self.get_logger().info(
            f"Medida recibida: {mensaje.data}; resultado procesado: {resultado}"
        )


def main(args=None) -> None:
    rclpy.init(args=args)
    nodo = ProcesadorDatos()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
