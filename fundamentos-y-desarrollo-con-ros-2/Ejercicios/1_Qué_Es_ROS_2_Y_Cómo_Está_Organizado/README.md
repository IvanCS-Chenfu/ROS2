# Responsabilidades separadas en una aplicación ROS 2

Este ejemplo usa dos nodos para representar dos responsabilidades: producir una medida simulada y procesarla. El nodo `lector_sensor` publica un entero cada segundo; `procesador_datos` recibe el valor, lo multiplica por dos y registra ambos números.

La medida no procede de un sensor físico. Se usa una secuencia generada para observar el reparto de responsabilidades sin añadir hardware, simulación ni algoritmos robóticos.

Hay una pareja equivalente en C++ y otra en Python. Ejecuta solo una pareja cada vez para mantener claro qué proceso envía los datos y cuál los recibe.

## Requisitos

- ROS 2 Jazzy instalado y activado en la terminal.
- `colcon` y los paquetes `rclcpp`, `rclpy` y `std_msgs` disponibles en esa instalación.

## Construir

Desde esta carpeta, con ROS 2 Jazzy ya activado:

```bash
colcon build
source install/setup.bash
```

En cada terminal nueva, activa primero Jazzy y luego este overlay:

```bash
source <ruta_a_ROS2_Jazzy>/setup.bash
source <ruta_a_este_ejercicio>/install/setup.bash
```

Sustituye los marcadores por las rutas de tu instalación y de esta carpeta.

## Ejecutar la pareja C++

En dos terminales con el overlay activado, ejecuta:

```bash
ros2 run fundamentos_distribuidos_cpp lector_sensor
```

```bash
ros2 run fundamentos_distribuidos_cpp procesador_datos
```

El lector registra cada medida simulada y el procesador muestra la medida recibida junto al resultado duplicado.

## Ejecutar la pareja Python

Detén la pareja C++ y, en dos terminales con el overlay activado, ejecuta:

```bash
ros2 run fundamentos_distribuidos_python lector_sensor
```

```bash
ros2 run fundamentos_distribuidos_python procesador_datos
```

## Qué observar

- El lector y el procesador son programas que se pueden iniciar por separado.
- El procesador necesita que exista un lector compatible para recibir medidas.
- La separación permite cambiar una responsabilidad sin reescribir la otra, pero introduce una conexión y un contrato de datos que habrá que mantener.

Para inspeccionar los nombres de los nodos, sus interfaces y los procesos que los alojan, sigue la guía [Inspeccionar nodos y procesos](2_inspeccionar_nodos.md). Las dos implementaciones son equivalentes; basta ejecutar una pareja cada vez.

Para observar cómo el dominio afecta al discovery entre C++ y Python, sigue la práctica [Comparar dominios ROS](3_comparar_dominios_ros.md).

El intercambio se realiza por un topic y usa `std_msgs/msg/Int32`. El ejercicio no explica todavía las políticas de QoS ni el diseño detallado de topics; esos conceptos se desarrollan en el tema de comunicación.
