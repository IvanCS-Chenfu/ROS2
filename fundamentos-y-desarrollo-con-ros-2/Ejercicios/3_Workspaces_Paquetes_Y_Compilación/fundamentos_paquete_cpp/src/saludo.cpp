#include <memory>

#include "rclcpp/rclcpp.hpp"

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  const auto node = std::make_shared<rclcpp::Node>("saludo_cpp");
  RCLCPP_INFO(node->get_logger(), "Hola desde el paquete ROS 2.");
  rclcpp::shutdown();
  return 0;
}
