import rclpy
from rclpy.node import Node


def main(args=None):
    rclpy.init(args=args)
    node = Node("saludo_python")
    node.get_logger().info("Hola desde el paquete ROS 2.")
    node.destroy_node()
    rclpy.shutdown()
