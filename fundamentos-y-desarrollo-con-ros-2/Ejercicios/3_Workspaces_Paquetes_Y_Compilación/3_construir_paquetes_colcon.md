# Construir paquetes con colcon

Esta práctica reutiliza los paquetes C++ y Python de 3.2 para observar el ciclo de construcción de un workspace. Se centra en qué paquetes selecciona `colcon`, qué genera y cuándo hace falta volver a construir.

## Preparar el workspace

Desde la raíz del clon local de ROS2, crea una copia de trabajo nueva en una ruta sin espacios. Mantén activo Jazzy como se explica en [2.2, Activación y comprobación del entorno](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s22).

```bash
WS="$HOME/ros2_ws_3_3"
mkdir -p "$WS/src"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/3_Workspaces_Paquetes_Y_Compilación/fundamentos_paquete_cpp" "$WS/src/"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/3_Workspaces_Paquetes_Y_Compilación/fundamentos_paquete_python" "$WS/src/"
cd "$WS"
```

Si ya existe ese workspace, elige otro nombre para que los resultados de esta práctica empiecen limpios.

## Descubrir y construir

`colcon list` muestra los paquetes que reconoce bajo `src/`. `colcon build` procesa los paquetes detectados y deja el resultado en `build/`, `install/` y `log/`.

```bash
colcon list
colcon build
```

El build type declarado en cada `package.xml` determina los pasos específicos: `ament_cmake` configura y compila el target C++; `ament_python` instala el módulo y su entry point. `colcon` coordina ambos procesos y sus dependencias.

Al terminar, activa la instalación de este workspace y ejecuta los dos nodos:

```bash
source install/setup.bash
ros2 run fundamentos_paquete_cpp saludo_cpp
ros2 run fundamentos_paquete_python saludo_python
```

Cada comando debe imprimir `Hola desde el paquete ROS 2.` y finalizar.

## Seleccionar paquetes

Para construir solo un paquete, usa su nombre de `package.xml`:

```bash
colcon build --packages-select fundamentos_paquete_cpp
```

`--packages-select` selecciona los nombres indicados. `--packages-up-to` selecciona también las dependencias del workspace que necesita construir:

```bash
colcon build --packages-up-to fundamentos_paquete_python
```

Los dos paquetes de esta práctica no dependen entre sí, así que aquí ambas opciones procesan solo el paquete indicado. La diferencia se vuelve visible en un workspace donde un paquete declara dependencias sobre otros paquetes fuente.

## Iterar con `--symlink-install`

Para probar la instalación enlazada sin reutilizar los resultados anteriores, prepara otro workspace:

```bash
WS_LINK="$HOME/ros2_ws_3_3_symlink"
mkdir -p "$WS_LINK/src"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/3_Workspaces_Paquetes_Y_Compilación/fundamentos_paquete_cpp" "$WS_LINK/src/"
cp -a "repo/fundamentos-y-desarrollo-con-ros-2/Ejercicios/3_Workspaces_Paquetes_Y_Compilación/fundamentos_paquete_python" "$WS_LINK/src/"
cd "$WS_LINK"
colcon build --symlink-install
source install/setup.bash
```

Comprueba a qué archivo resuelve el módulo Python instalado:

```bash
MODULO_PY="$(python3 -c 'import fundamentos_paquete_python.saludo as m; print(m.__file__)')"
readlink -f "$MODULO_PY"
readlink -f "$WS_LINK/src/fundamentos_paquete_python/fundamentos_paquete_python/saludo.py"
```

Si ambas rutas resuelven al mismo archivo de `src/`, cambia temporalmente el texto del log en `fundamentos_paquete_python/saludo.py` y vuelve a ejecutar `saludo_python`: el cambio se refleja sin reconstruir. Si la primera ruta sigue dentro de `install/`, ese build instaló una copia; vuelve a construir con `--symlink-install` y repite la comprobación.

Haz una comparación equivalente con el texto de `fundamentos_paquete_cpp/src/saludo.cpp`. Ejecutar `saludo_cpp` antes de reconstruir conserva el binario anterior; después, compila el paquete y vuelve a ejecutarlo:

```bash
colcon build --packages-select fundamentos_paquete_cpp --symlink-install
ros2 run fundamentos_paquete_cpp saludo_cpp
```

Mantén `--symlink-install` en cada build posterior de esta práctica; omitirlo puede sustituir la instalación enlazada por una instalación copiada. La opción no convierte el código C++ en código interpretado ni elimina la compilación del ejecutable. Trabajar en una copia limpia permite descartar el workspace al acabar y conservar intactos los ejemplos publicados de 3.2.

## Leer el resultado

| Observación | Qué indica | Siguiente comprobación |
|---|---|---|
| `colcon list` no muestra un paquete | El paquete no se detectó en las rutas fuente | Comprueba que esté bajo `src/` y que contenga `package.xml`. |
| El build falla | Alguna configuración, dependencia o compilación no terminó | Busca el primer error del paquete que falló; el resumen final solo informa el resultado. |
| `ros2 run` no encuentra el paquete | El entorno activo no está usando la instalación esperada | Activa el `install/setup.bash` del workspace recién construido y consulta `ros2 pkg prefix <paquete>`. |
| Un cambio C++ no aparece | El ejecutable instalado sigue siendo el último binario compilado | Reconstruye el paquete y ejecuta otra vez. |

El recorrido está resumido en [3, flujo de construcción e instalación](../../Figuras/3_Workspaces_Paquetes_Y_Compilación/3_flujo_de_construccion.svg).

## Relación con los otros ejemplos

- [Paquete C++](fundamentos_paquete_cpp/) y [paquete Python](fundamentos_paquete_python/): fuentes reutilizadas por la práctica.
- [Crear y reconocer la estructura de un workspace](1_crear_y_reconocer_workspace.md): ubica `src/`, `build/`, `install/` y `log/`.
- [Comparar paquetes C++ y Python](2_comparar_paquetes_cpp_python.md): explica sus archivos de configuración.
