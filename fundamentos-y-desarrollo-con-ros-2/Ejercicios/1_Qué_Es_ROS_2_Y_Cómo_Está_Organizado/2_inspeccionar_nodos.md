# Inspeccionar nodos, conexiones y procesos

Esta práctica usa los paquetes C++ y Python del README de este ejercicio. Ejecuta una sola pareja cada vez: un `lector_sensor` y un `procesador_datos`.

## 1. Ver los nodos descubiertos

Con la pareja en marcha, abre una tercera terminal con ROS 2 Jazzy y el overlay del ejercicio activados. Ejecuta:

```bash
ros2 node list
```

La pareja C++ de este ejemplo aparece como:

```text
/lector_sensor_cpp
/procesador_datos_cpp
```

La pareja Python usa los nombres `/lector_sensor_python` y `/procesador_datos_python`. El comando muestra nombres ROS visibles en el grafo, no nombres de ejecutables del sistema operativo.

## 2. Inspeccionar un nodo

Consulta el lector:

```bash
ros2 node info /lector_sensor_cpp
```

Entre otras cosas, la salida muestra el topic publicado (`/fundamentos/lectura`), su tipo (`std_msgs/msg/Int32`) y las interfaces de parámetros y logging del nodo. Para el procesador, prueba:

```bash
ros2 node info /procesador_datos_cpp
```

Debe aparecer como suscriptor de `/fundamentos/lectura`. La opción Python presenta las mismas relaciones con el sufijo `_python` en los nombres de los nodos.

## 3. Comparar nodos con procesos del sistema

En Linux, lista los procesos del ejercicio:

```bash
ps -eo pid,comm,args | grep -E 'lector_sensor|procesador_datos' | grep -v grep
```

Relaciona cada PID y ejecutable con el nodo que aparece en `ros2 node list`. En la ejecución de esta práctica cada ejecutable inicia un nodo, por lo que se observan dos procesos y dos nodos. Esa correspondencia describe cómo se ha lanzado este ejemplo; ROS 2 también permite alojar varios nodos en un mismo proceso mediante composición.

## 4. Ver la conexión en el grafo

Con los dos nodos activos, abre:

```bash
ros2 run rqt_graph rqt_graph
```

En `rqt_graph`, selecciona **Nodes only** para centrar la vista en los nodos y sus conexiones. Si el panel aparece vacío aunque `ros2 node list` ya muestre los nodos, pulsa el botón de refresco de la esquina superior izquierda para volver a consultar el grafo. En esta práctica debe verse `lector_sensor_cpp` conectado con `procesador_datos_cpp` a través de `/fundamentos/lectura` (los nombres `_python` si usas Python).

![Captura de rqt_graph con la pareja C++ del ejercicio](../../Figuras/1_Qué_Es_ROS_2_Y_Cómo_Está_Organizado/2_captura_rqt_graph.png)

La herramienta muestra relaciones ROS; no delimita por sí sola los procesos del sistema operativo.

## Qué demuestra la práctica

- `ros2 node list` identifica los nodos visibles en el ROS Graph.
- `ros2 node info` enseña las interfaces que ofrece o usa un nodo.
- `ps` permite comprobar qué procesos del sistema están ejecutándose.
- `rqt_graph` ayuda a relacionar nodos mediante sus conexiones.

Un nodo es una unidad funcional de ROS 2. Un proceso es una unidad de ejecución del sistema operativo. Este ejemplo inicia un nodo por proceso, pero la relación no es una regla general.
