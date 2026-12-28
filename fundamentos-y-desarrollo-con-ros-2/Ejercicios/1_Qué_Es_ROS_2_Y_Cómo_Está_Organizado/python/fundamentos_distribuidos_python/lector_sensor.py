import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Int32


class LectorSensor(Node):
    def __init__(self) -> None:
        super().__init__("lector_sensor_python")
        self._siguiente_medida = 1
        self._publisher = self.create_publisher(Int32, "/fundamentos/lectura", 10)
        self._timer = self.create_timer(1.0, self._publicar_medida)

    def _publicar_medida(self) -> None:
        mensaje = Int32()
        mensaje.data = self._siguiente_medida
        self._siguiente_medida += 1
        self._publisher.publish(mensaje)
        self.get_logger().info(f"Medida simulada publicada: {mensaje.data}")


def main(args=None) -> None:
    rclpy.init(args=args)
    nodo = LectorSensor()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
