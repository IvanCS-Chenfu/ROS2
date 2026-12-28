import rclpy
from rclpy.node import Node


class NodoMinimo(Node):
    def __init__(self):
        super().__init__("nodo_rclpy")
        self.get_logger().info(
            f"Nodo '{self.get_name()}' iniciado y en espera."
        )


def main(args=None):
    rclpy.init(args=args)
    node = NodoMinimo()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
