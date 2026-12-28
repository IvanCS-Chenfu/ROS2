# Crear un nodo con `rclcpp`

Esta práctica crea un nodo C++ mínimo y permite observar cuándo está activo y cómo termina. El nodo no publica mensajes ni crea timers todavía: `spin` mantiene el contexto de ejecución listo para atender callbacks, que se introducirán en 4.3.

## Preparar el workspace

Activa ROS 2 Jazzy y, desde la raíz del repositorio ROS2, copia el paquete a un workspace de prueba:

```bash
WS="$HOME/ros2_ws_4_1"
mkdir -p "$WS/src"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/4_Nodos/fundamentos_nodo_rclcpp" "$WS/src/"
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
ROS_DOMAIN_ID=42 ros2 run fundamentos_nodo_rclcpp nodo_minimo
```

El proceso imprime un mensaje de inicio y permanece activo. En una segunda terminal, activa Jazzy como en 2.2, carga el mismo overlay, asigna el mismo dominio y consulta el nodo:

```bash
source "$HOME/ros2_ws_4_1/install/setup.bash"
export ROS_DOMAIN_ID=42
ros2 node list
ros2 node info /nodo_rclcpp
```

`ros2 node list` debe incluir `/nodo_rclcpp`. `ros2 node info` confirma su nombre y muestra las entidades integradas de logging y parámetros; el programa todavía no crea publishers, subscriptions, services ni actions propios. Vuelve a la primera terminal y pulsa `Ctrl+C`; espera unos segundos y consulta otra vez la lista: el nodo debe haber desaparecido.

## Cambiar el nombre desde la línea de comandos

El nombre inicial se establece al crear el objeto `Node`. ROS 2 también permite remapearlo sin editar ni reconstruir el código:

```bash
ROS_DOMAIN_ID=42 ros2 run fundamentos_nodo_rclcpp nodo_minimo --ros-args -r __node:=nodo_personalizado
```

En la segunda terminal, `ros2 node list` debe mostrar `/nodo_personalizado`. Al remapear el nombre, el logger asociado al nodo también aparece con ese nombre.

## Leer el ciclo del programa

| Llamada | Función en este ejemplo |
|---|---|
| `rclcpp::init(argc, argv)` | Inicializa el contexto y deja que ROS 2 procese sus argumentos. |
| `std::make_shared<rclcpp::Node>(...)` | Crea el objeto de nodo con un nombre inicial. |
| `RCLCPP_INFO(...)` | Registra un mensaje con el logger del nodo. |
| `rclcpp::spin(node)` | Mantiene el nodo atendiendo callbacks hasta que se solicita el cierre. |
| `rclcpp::shutdown()` | Finaliza el contexto ROS 2 después de que `spin` retorna. |

El ejemplo se construye como el ejecutable `nodo_minimo` del paquete `fundamentos_nodo_rclcpp`. El nombre del ejecutable es el que recibe `ros2 run`; el nombre visible del nodo ROS es `nodo_rclcpp` o el nombre indicado mediante remapping.

## Guion para el vídeo

1. Mostrar el paquete y ejecutar `colcon build --symlink-install`.
2. Lanzar el nodo y señalar el mensaje de inicio y que el proceso queda activo.
3. En otra terminal, usar `ros2 node list` y `ros2 node info` para mostrar el nodo sin interfaces de comunicación propias.
4. Finalizarlo con `Ctrl+C` y comprobar que desaparece de la lista.
5. Volver a iniciarlo con `-r __node:=nodo_personalizado` y comprobar el nuevo nombre en el log y en `ros2 node list`.

**TODO — vídeo (grabación a cargo del usuario):** mostrar el build, el mensaje de arranque, la inspección con `ros2 node list` y `ros2 node info`, el cierre con `Ctrl+C` y el remapping del nombre. Debe hacer visible el ciclo de ejecución y distinguir el nombre del ejecutable del nombre del nodo ROS.

## Errores habituales

| Observación | Qué revisar |
|---|---|
| `ros2 run` no encuentra el paquete | Confirma que el build terminó y que cargaste `install/setup.bash` en esa terminal. |
| `ros2 node list` no muestra el nodo | Comprueba que el proceso sigue activo y que ambas terminales usan el mismo `ROS_DOMAIN_ID`. |
| El proceso termina inmediatamente | Verifica que `rclcpp::spin(node)` se ejecuta y que no se envía una señal de cierre. |
| El nombre no cambia | Coloca `--ros-args -r __node:=...` después del ejecutable y revisa el nombre recibido por `ros2 node list`. |

## Contenido relacionado

- [Crear paquetes C++ y Python](../3_Workspaces_Paquetes_Y_Compilación/2_comparar_paquetes_cpp_python.md): estructura del paquete `ament_cmake`.
- [Construir paquetes con colcon](../3_Workspaces_Paquetes_Y_Compilación/3_construir_paquetes_colcon.md): construcción y activación del overlay.
- [Nodos y ROS Graph, 1.2](../1_Qué_Es_ROS_2_Y_Cómo_Está_Organizado/2_inspeccionar_nodos.md): inspección de nombres y entidades del grafo.

