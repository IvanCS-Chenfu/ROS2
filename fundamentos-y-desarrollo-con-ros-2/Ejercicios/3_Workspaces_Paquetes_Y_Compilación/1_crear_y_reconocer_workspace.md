# Crear y reconocer la estructura de un workspace

La práctica reutiliza el paquete C++ mínimo de 1.1 para observar cómo cambia el workspace al compilar. No crea un paquete nuevo ni explica las opciones de construcción; esos contenidos corresponden a [3.2](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s32) y [3.3](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s33).

> [!IMPORTANT]
> Trabaja en una ruta sin espacios, por ejemplo `~/ros2_ws_3_1`. Ya se observó que algunos setup scripts pueden interpretar mal prefijos con espacios en este entorno. Si la carpeta de la práctica ya existe, elige otro nombre para no mezclar resultados anteriores.

## 1. Crear el workspace y observar el estado inicial

Desde la raíz del clon local de ROS2, crea la carpeta `src` y copia el paquete existente:

```bash
WS="$HOME/ros2_ws_3_1"
mkdir -p "$WS/src"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/1_Qué_Es_ROS_2_Y_Cómo_Está_Organizado/cpp" "$WS/src/fundamentos_cpp"
```

Antes de compilar, comprueba los directorios:

```bash
find "$WS" -maxdepth 2 -mindepth 1 -type d -printf '%P/\n' | sort
```

Debe aparecer `src/` y, dentro, `fundamentos_cpp/`. El paquete contiene los archivos fuente; todavía no hay resultados de construcción en este workspace.

## 2. Construir y comparar

Activa Jazzy siguiendo [2.2, Activar y comprobar el entorno](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s22). Desde la raíz del workspace, construye el paquete:

```bash
cd "$WS"
colcon build
```

Vuelve a listar los directorios:

```bash
find "$WS" -maxdepth 2 -mindepth 1 -type d -printf '%P/\n' | sort
```

Ahora deben aparecer `build/`, `install/` y `log/`, además de `src/`. `build/` guarda archivos intermedios por paquete; `install/` contiene el resultado instalado y scripts como `setup.bash`; `log/` conserva registros de las invocaciones de `colcon`.

![Comparación de un workspace antes y después de compilar un paquete](https://raw.githubusercontent.com/IvanCS-Chenfu/ROS2/main/fundamentos-y-desarrollo-con-ros-2/Figuras/3_Workspaces_Paquetes_Y_Compilación/1_estructura_workspace.svg)

## Qué comprobar

- `src/` contiene fuentes; no es una carpeta de resultados de compilación.
- `build/`, `install/` y `log/` aparecen al construir el workspace.
- El workspace es la carpeta raíz que contiene esos espacios; no es sinónimo de un paquete.
- El script `install/setup.bash` permite cargar el resultado instalado como overlay, retomando lo visto en 2.2.

No añadas `build/`, `install/` ni `log/` al control de versiones del ejercicio: se regeneran a partir de las fuentes y de las herramientas de construcción.
