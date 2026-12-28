#include <chrono>
#include <cstdint>
#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/int32.hpp"

using namespace std::chrono_literals;

class LectorSensor : public rclcpp::Node
{
public:
  LectorSensor()
  : Node("lector_sensor_cpp"), siguiente_medida_(1)
  {
    publisher_ = create_publisher<std_msgs::msg::Int32>("/fundamentos/lectura", 10);
    timer_ = create_wall_timer(1s, [this]() { publicar_medida(); });
  }

private:
  void publicar_medida()
  {
    std_msgs::msg::Int32 mensaje;
    mensaje.data = siguiente_medida_++;
    publisher_->publish(mensaje);
    RCLCPP_INFO(get_logger(), "Medida simulada publicada: %d", mensaje.data);
  }

  std::int32_t siguiente_medida_;
  rclcpp::Publisher<std_msgs::msg::Int32>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<LectorSensor>());
  rclcpp::shutdown();
  return 0;
}
