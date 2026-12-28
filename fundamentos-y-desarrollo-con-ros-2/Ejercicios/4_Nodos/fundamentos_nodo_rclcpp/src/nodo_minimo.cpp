#include <memory>

#include "rclcpp/rclcpp.hpp"

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);

  const auto node = std::make_shared<rclcpp::Node>("nodo_rclcpp");
  RCLCPP_INFO(
    node->get_logger(), "Nodo '%s' iniciado y en espera.", node->get_name());

  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}
