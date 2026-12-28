# Resolver dependencias con rosdep

Esta práctica reutiliza los paquetes C++ y Python de 1.1. Ambos declaran `std_msgs` porque publican o reciben `std_msgs/msg/Int32`; no se añade una dependencia que el código no utilice.

## Preparar el workspace

Con Jazzy activado, crea un workspace temporal en una ruta sin espacios y copia los dos paquetes:

```bash
WS="$HOME/ros2_ws_3_4"
mkdir -p "$WS/src"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/1_Qué_Es_ROS_2_Y_Cómo_Está_Organizado/cpp" "$WS/src/fundamentos_distribuidos_cpp"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/1_Qué_Es_ROS_2_Y_Cómo_Está_Organizado/python" "$WS/src/fundamentos_distribuidos_python"
cd "$WS"
```

Si ese workspace ya existe, elige otro nombre para que la práctica empiece limpia.

## Leer las declaraciones

`package.xml` declara las dependencias y el papel que cumplen. En el paquete C++, `rclcpp` y `std_msgs` aparecen con `<depend>` porque se necesitan al compilar y al ejecutar. En Python, `rclpy` y `std_msgs` aparecen con `<exec_depend>`; `ament_python` es el build tool declarado aparte.

```bash
rg '<buildtool_depend>|<depend>|<exec_depend>' src/*/package.xml
rosdep keys --from-paths src --rosdistro jazzy
```

`rosdep keys` recopila las claves declaradas. El manifiesto sigue siendo la fuente de qué necesita el paquete; `rosdep` no lo reemplaza.

## Resolver y comprobar

Actualiza el índice local cuando necesites datos recientes. Después, consulta cómo se resuelve la dependencia compartida y comprueba las dependencias de build y ejecución que ya proporciona el Jazzy activo:

```bash
rosdep update
rosdep resolve std_msgs --rosdistro jazzy
rosdep check --from-paths src --ignore-src --rosdistro jazzy --dependency-types build --dependency-types exec
```

En Ubuntu Noble con ROS 2 Jazzy, la resolución de `std_msgs` muestra la regla `apt` y el paquete `ros-jazzy-std-msgs`. En esta instalación binaria, `rosdep check` informa que las dependencias de build y ejecución están satisfechas por el entorno activo. `--ignore-src` omite paquetes disponibles en el workspace o en los prefijos ROS cargados; `--dependency-types` limita qué grupos del manifiesto se comprueban.

Si una comprobación en otra máquina señala dependencias ausentes, `rosdep install` puede solicitarlas al gestor de paquetes del sistema:

```bash
rosdep install --from-paths src --ignore-src --rosdistro jazzy --dependency-types build --dependency-types exec -y
```

Ese comando puede cambiar paquetes instalados en Ubuntu. En esta práctica no hace falta ejecutarlo: la comprobación anterior no encontró faltantes. No conviertas una clave desconocida en una instalación manual sin revisar primero si el manifiesto declara el nombre correcto.

## Construir los paquetes

Después de comprobar las dependencias, construye ambos paquetes y activa el overlay:

```bash
colcon build --symlink-install
source install/setup.bash
```

La construcción debe completar los paquetes `fundamentos_distribuidos_cpp` y `fundamentos_distribuidos_python`. Cada uno usa `std_msgs/msg/Int32`; los ejemplos funcionales y su ejecución se explican en [1.1, Responsabilidades separadas](../1_Qué_Es_ROS_2_Y_Cómo_Está_Organizado/README.md).

El diagrama resume la cadena desde el manifiesto hasta el build:

![Flujo desde las dependencias declaradas hasta la construcción del workspace](../../Figuras/3_Workspaces_Paquetes_Y_Compilación/4_resolucion_dependencias.svg)

## Interpretar errores

| Observación | Qué revisar |
|---|---|
| `Cannot locate rosdep definition` | Comprueba si la dependencia es una clave conocida para Jazzy y Ubuntu Noble, o si el nombre del manifiesto está mal escrito. |
| `rosdep check` indica faltantes aunque el paquete se encuentre en el workspace | Verifica que `--from-paths` apunte al directorio fuente correcto y conserva `--ignore-src`. |
| La clave resuelve a un paquete del sistema que no está disponible en la plataforma | Revisa la clave, la plataforma detectada y la regla de rosdep antes de sustituirla por una instalación manual. |
| `colcon build` falla después de una resolución correcta | La declaración y la instalación no garantizan que el código compile; examina el primer error de configuración o compilación. |

## Contenido relacionado

- [Crear paquetes C++ y Python](2_comparar_paquetes_cpp_python.md): localiza `package.xml` en ambos build types.
- [Construir paquetes con colcon](3_construir_paquetes_colcon.md): explica la fase de construcción posterior a la resolución.
