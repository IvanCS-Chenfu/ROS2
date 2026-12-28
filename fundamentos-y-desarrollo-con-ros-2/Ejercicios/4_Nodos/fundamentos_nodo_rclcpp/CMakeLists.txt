cmake_minimum_required(VERSION 3.8)
project(fundamentos_nodo_rclcpp)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)

add_executable(nodo_minimo src/nodo_minimo.cpp)
ament_target_dependencies(nodo_minimo rclcpp)

install(TARGETS
  nodo_minimo
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
