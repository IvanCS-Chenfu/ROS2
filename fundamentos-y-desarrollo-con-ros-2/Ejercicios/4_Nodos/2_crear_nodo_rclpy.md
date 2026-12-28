# Crear un nodo con `rclpy`

Esta práctica crea en Python un nodo equivalente al de 4.1. El programa registra un mensaje al arrancar, queda activo con `rclpy.spin` y libera el nodo y el contexto al cerrar. No publica mensajes ni crea timers: esos comportamientos se trabajan en los siguientes subapartados.

## Preparar el workspace

Activa ROS 2 Jazzy y, desde la raíz del repositorio ROS2, copia el paquete a un workspace de prueba:

```bash
WS="$HOME/ros2_ws_4_2"
mkdir -p "$WS/src"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/4_Nodos/fundamentos_nodo_rclpy" "$WS/src/"
cd "$WS"
```

Si ya existe ese workspace, elige otro nombre para empezar con resultados limpios.

## Construir y ejecutar

Construye el paquete y activa su instalación:

```bash
colcon build --symlink-install
source install/setup.bash
```

Ejecuta el nodo dentro de un dominio propio para que la inspección no se mezcle con otros nodos ROS 2 de la máquina:

```bash
ROS_DOMAIN_ID=42 ros2 run fundamentos_nodo_rclpy nodo_minimo
```

El proceso imprime un mensaje de inicio y permanece activo. En una segunda terminal, activa Jazzy como en 2.2, carga el mismo overlay, asigna el mismo dominio y consulta el nodo:

```bash
source "$HOME/ros2_ws_4_2/install/setup.bash"
export ROS_DOMAIN_ID=42
ros2 node list
ros2 node info /nodo_rclpy
```

`ros2 node list` debe incluir `/nodo_rclpy`. `ros2 node info` confirma su nombre y muestra las entidades integradas de logging y parámetros; el programa todavía no crea publishers, subscriptions, services ni actions propios. Vuelve a la primera terminal y pulsa `Ctrl+C`; espera unos segundos y consulta otra vez la lista: el nodo debe haber desaparecido y el proceso debe terminar sin traceback de Python.

## Cambiar el nombre desde la línea de comandos

El nombre inicial se establece en el constructor de la clase. ROS 2 también permite remapearlo sin editar ni reconstruir el código:

```bash
ROS_DOMAIN_ID=42 ros2 run fundamentos_nodo_rclpy nodo_minimo --ros-args -r __node:=nodo_personalizado
```

En la segunda terminal, `ros2 node list` debe mostrar `/nodo_personalizado`; el logger también usa ese nombre efectivo.

## Comparar las dos client libraries

| Idea | C++ (`rclcpp`) | Python (`rclpy`) |
|---|---|---|
| Inicializar | `rclcpp::init(argc, argv)` | `rclpy.init(args=args)` |
| Crear el nodo | `std::make_shared<rclcpp::Node>(...)` | Instanciar una clase derivada de `Node` |
| Obtener el logger | `node->get_logger()` | `self.get_logger()` |
| Mantener ejecución | `rclcpp::spin(node)` | `rclpy.spin(node)` |
| Limpiar | `rclcpp::shutdown()` | `node.destroy_node()` y `rclpy.try_shutdown()` |

En el paquete Python, `setup.py` registra `nodo_minimo` como entry point para `ros2 run`; `setup.cfg` coloca el ejecutable en la ubicación que ROS 2 busca. Ese empaquetado forma parte de lo que necesita el código para ser ejecutable desde un workspace.

## Errores habituales

| Observación | Qué revisar |
|---|---|
| `ros2 run` no encuentra el paquete | Confirma que el build terminó, que cargaste `install/setup.bash` y que `setup.py` registra el entry point. |
| `ros2 node list` no muestra el nodo | Comprueba que el proceso sigue activo y que ambas terminales usan el mismo `ROS_DOMAIN_ID`. |
| El proceso termina inmediatamente | Verifica que `rclpy.spin(node)` se ejecuta y que no se envía una señal de cierre. |
| Aparece un traceback al pulsar `Ctrl+C` | Asegura que la interrupción se captura y que la limpieza del nodo y el contexto está dentro de `finally`. |
| El remapping no cambia el nombre | Coloca `--ros-args -r __node:=...` después del ejecutable y consulta el resultado con `ros2 node list`. |

## Contenido relacionado

- [Crear nodos con `rclcpp`](1_crear_nodo_rclcpp.md): compara el mismo ciclo en C++.
- [Crear paquetes C++ y Python](../3_Workspaces_Paquetes_Y_Compilación/2_comparar_paquetes_cpp_python.md): explica la estructura y el entry point de `ament_python`.
- [Callbacks y timers, 4.3](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s43): continúa con el trabajo que el nodo atiende durante `spin`.

