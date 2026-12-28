# Comparar paquetes C++ y Python

Estos dos paquetes producen la misma salida observable: cada nodo escribe `Hola desde el paquete ROS 2.` y termina. La comparación se centra en cómo cada lenguaje declara el paquete y registra su ejecutable, no en la sintaxis de los lenguajes.

## Archivos

| Archivo | `ament_cmake` (C++) | `ament_python` (Python) |
|---|---|---|
| `package.xml` | Declara el nombre, `ament_cmake` como herramienta de build y `rclcpp` como dependencia. | Declara el nombre, `ament_python` como herramienta de build y `rclpy` como dependencia de ejecución. |
| Configuración del build | `CMakeLists.txt` encuentra `rclcpp`, declara e instala `saludo_cpp`. | `setup.py` instala el módulo y asocia `saludo_python` con `fundamentos_paquete_python.saludo:main`. |
| Configuración adicional | No se necesita un archivo de empaquetado Python. | `setup.cfg` coloca el script instalado bajo el directorio del paquete. |
| Código fuente | `src/saludo.cpp`. | `fundamentos_paquete_python/saludo.py`, dentro del módulo Python. |
| Índice de paquetes | `ament_package()` registra e instala los metadatos declarados. | `resource/fundamentos_paquete_python` y `package.xml` se incluyen en `data_files` para el índice de ament. |

## Crear el esqueleto

En una carpeta `src/` vacía, `ros2 pkg create` genera una estructura inicial según el build type:

```bash
ros2 pkg create --build-type ament_cmake fundamentos_paquete_cpp
ros2 pkg create --build-type ament_python fundamentos_paquete_python
```

Los directorios incluidos en esta práctica muestran esos dos paquetes completos con un nodo mínimo. Compara los archivos con el esqueleto generado y observa qué responsabilidades son comunes y cuáles dependen del build type. No ejecutes estos comandos en el workspace de prueba descrito abajo, porque allí copiarás los paquetes completos que ya incluye la práctica.

## Preparar el workspace de prueba

Desde la raíz del clon local de ROS2, crea un workspace nuevo en una ruta sin espacios y copia los dos paquetes completos:

```bash
WS="$HOME/ros2_ws_3_2"
mkdir -p "$WS/src"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/3_Workspaces_Paquetes_Y_Compilación/fundamentos_paquete_cpp" "$WS/src/"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/3_Workspaces_Paquetes_Y_Compilación/fundamentos_paquete_python" "$WS/src/"
```

Si esa ruta ya contiene los paquetes, usa otro nombre de workspace para mantener la prueba limpia.

## Construir y ejecutar los ejemplos incluidos

Activa Jazzy siguiendo [2.2, Activar y comprobar el entorno](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s22). Construye el workspace y activa el resultado:

```bash
cd "$WS"
colcon build
source install/setup.bash
```

Ejecuta cada paquete:

```bash
ros2 run fundamentos_paquete_cpp saludo_cpp
ros2 run fundamentos_paquete_python saludo_python
```

Ambos comandos deben mostrar el mismo texto de saludo. El detalle general de construcción y sus opciones se desarrolla en [3.3, ament, colcon y construcción](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s33).

## Paquetes de ejemplo

- [`fundamentos_paquete_cpp`](fundamentos_paquete_cpp/): `package.xml`, `CMakeLists.txt` y `src/saludo.cpp`.
- [`fundamentos_paquete_python`](fundamentos_paquete_python/): `package.xml`, `setup.py`, `setup.cfg`, marcador de recurso y módulo Python.
