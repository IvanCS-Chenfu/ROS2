#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/int32.hpp"

class ProcesadorDatos : public rclcpp::Node
{
public:
  ProcesadorDatos()
  : Node("procesador_datos_cpp")
  {
    subscription_ = create_subscription<std_msgs::msg::Int32>(
      "/fundamentos/lectura", 10,
      [this](const std_msgs::msg::Int32 & mensaje) { procesar_medida(mensaje); });
  }

private:
  void procesar_medida(const std_msgs::msg::Int32 & mensaje)
  {
    const auto resultado = mensaje.data * 2;
    RCLCPP_INFO(
      get_logger(), "Medida recibida: %d; resultado procesado: %d",
      mensaje.data, resultado);
  }

  rclcpp::Subscription<std_msgs::msg::Int32>::SharedPtr subscription_;
};

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<ProcesadorDatos>());
  rclcpp::shutdown();
  return 0;
}
