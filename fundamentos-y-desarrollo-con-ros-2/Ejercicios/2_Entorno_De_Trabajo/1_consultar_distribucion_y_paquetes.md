# Consultar la distribución y los paquetes disponibles

Con ROS 2 Jazzy activo en la terminal, consulta la distribución que cargó el entorno:

```bash
printenv ROS_DISTRO
```

En la instalación local del proyecto, el resultado es:

```text
jazzy
```

Para revisar la plataforma Ubuntu de la máquina:

```bash
. /etc/os-release
printf '%s\n' "$PRETTY_NAME"
```

El resultado de esta comprobación fue `Ubuntu 24.04.5 LTS` (Noble).

## Inventario visible en el entorno

Lista los paquetes que ROS 2 encuentra y cuenta sus nombres:

```bash
ros2 pkg list | wc -l
```

La instalación base local mostró `351`. El número describe los paquetes visibles en ese entorno al comprobarlo; puede cambiar con otra instalación o al cargar overlays.

`ros2 --help` muestra los comandos principales de la CLI, no el inventario de paquetes. Para ver la versión de un paquete concreto, consulta su manifiesto:

```bash
ros2 pkg xml rclcpp
```

Dentro del XML aparece la etiqueta `<version>`. En esta instalación, `rclcpp` declara `28.1.21`. Esto es una versión de paquete; `jazzy` identifica la distribución cargada. No debe inferirse la versión de todos los paquetes a partir de ese único ejemplo.

## Qué comprobar

- `ROS_DISTRO` identifica la distribución activa en la terminal.
- `/etc/os-release` identifica el sistema operativo anfitrión.
- `ros2 pkg list` enumera paquetes visibles, mientras que `ros2 --help` enumera comandos de la CLI.
- Las versiones pertenecen a paquetes individuales; el nombre de la distribución no las reemplaza.

La activación de la terminal se explica en [2.2, Activación y variables de entorno](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s22). La prueba de ejecución y comunicación se realiza en [2.3, Comprobaciones iniciales](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s23).
