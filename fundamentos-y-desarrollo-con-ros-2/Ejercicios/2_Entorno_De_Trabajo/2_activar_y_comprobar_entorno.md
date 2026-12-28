# Activar y comprobar el entorno ROS 2

Esta práctica muestra qué cambia en una terminal al cargar la instalación Jazzy. `source` ejecuta el script de configuración dentro de la shell actual: prepara rutas y variables para que esa sesión encuentre ROS 2. No instala paquetes ni inicia nodos.

## 1. Comprobar una terminal nueva

Abre una terminal nueva y consulta:

```bash
printenv ROS_DISTRO || echo "ROS_DISTRO no está definida"
command -v ros2 || echo "ros2 no aparece en PATH"
```

En una sesión sin ROS 2 cargado, `ROS_DISTRO` no está definida y `ros2` no se localiza. Si tu configuración activa ROS 2 automáticamente, abre una shell aislada con el entorno mínimo:

```bash
env -i HOME="$HOME" PATH=/usr/bin:/bin bash --noprofile --norc
```

Ejecuta ahí las dos comprobaciones anteriores. Al terminar la práctica, escribe `exit` para cerrar esa shell temporal.

## 2. Cargar Jazzy

En el equipo de referencia, el bundle local está en esta ruta. Si lo instalaste en otra ubicación, cambia la ruta por la de tu `setup.bash`:

```bash
source "$HOME/Instalaciones Realizadas/ROS2Jazzy/ros2-linux/ros2-linux/setup.bash"
```

Comprueba qué quedó disponible:

```bash
printf 'ROS_DISTRO=%s\n' "$ROS_DISTRO"
command -v ros2
printf 'AMENT_PREFIX_PATH=%s\n' "$AMENT_PREFIX_PATH"
```

En la máquina de referencia, `ROS_DISTRO` da `jazzy`, `ros2` se encuentra dentro de `ros2-linux/bin` y `AMENT_PREFIX_PATH` contiene el prefijo del bundle. Las rutas exactas dependen de dónde esté instalada la distribución.

Cada terminal mantiene su propio entorno. Al abrir otra, vuelve a cargar el setup o configura la shell de inicio de forma deliberada. Si alternas entre distribuciones o workspaces, activar explícitamente la que corresponda suele dejar más claro qué entorno está en uso.

## 3. Entender el overlay

Cuando construyas un workspace, este puede cargarse por encima de Jazzy. Sustituye ambas rutas por las ubicaciones reales:

```bash
source "<ruta_a_ROS2_Jazzy>/setup.bash"
source "<ruta_a_workspace>/install/setup.bash"
```

Sustituye los marcadores por las rutas reales y conserva las comillas, sobre todo si alguna carpeta contiene espacios. La instalación base es el **underlay** y el workspace es el **overlay**. El overlay añade sus paquetes y puede tener prioridad si hay paquetes con el mismo nombre. La creación y compilación del workspace se desarrolla en [3.1, Estructura de un workspace](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s31).

![Diagrama del underlay y overlay de ROS 2: orden de activación en la shell y prioridad de búsqueda de paquetes](https://raw.githubusercontent.com/IvanCS-Chenfu/ROS2/main/fundamentos-y-desarrollo-con-ros-2/Figuras/2_Entorno_De_Trabajo/2_underlay_overlay.svg)

## Qué comprobar

- Si `ros2` no aparece, confirma primero que existe la instalación y que cargaste su `setup.bash` en esa terminal.
- Si un paquete propio no aparece, confirma que compilaste el workspace y que cargaste el overlay correcto después del underlay.
- Si se encuentra una versión inesperada de un paquete duplicado, revisa el orden de los prefijos en el entorno activo.

La práctica presupone una instalación Jazzy disponible. No modifica `.bashrc`; la activación automática depende de cómo se configuren las shells en cada equipo.
