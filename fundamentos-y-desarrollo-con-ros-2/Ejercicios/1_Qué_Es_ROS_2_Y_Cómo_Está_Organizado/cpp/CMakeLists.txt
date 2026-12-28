cmake_minimum_required(VERSION 3.8)
project(fundamentos_distribuidos_cpp)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)

add_executable(lector_sensor src/lector_sensor.cpp)
ament_target_dependencies(lector_sensor rclcpp std_msgs)

add_executable(procesador_datos src/procesador_datos.cpp)
ament_target_dependencies(procesador_datos rclcpp std_msgs)

install(TARGETS
  lector_sensor
  procesador_datos
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
