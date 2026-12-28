cmake_minimum_required(VERSION 3.8)
project(fundamentos_paquete_cpp)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)

add_executable(saludo_cpp src/saludo.cpp)
ament_target_dependencies(saludo_cpp rclcpp)

install(TARGETS
  saludo_cpp
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
