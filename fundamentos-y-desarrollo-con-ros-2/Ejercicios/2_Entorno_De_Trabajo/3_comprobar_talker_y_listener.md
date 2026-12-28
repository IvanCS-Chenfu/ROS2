# Comprobar ROS 2 con un talker y un listener

Esta prueba confirma, de forma local, que la CLI encuentra los demos y que dos nodos pueden intercambiar mensajes. Usa el ejemplo oficial `demo_nodes_cpp` y `demo_nodes_py`; no requiere crear ni compilar código. En el entorno Jazzy del proyecto se comprobó que ambos paquetes están disponibles.

## 1. Comprobar la CLI y los paquetes

Activa Jazzy siguiendo la guía [2.2, Activar y comprobar el entorno](https://github.com/IvanCS-Chenfu/ROS2/wiki/Fundamentos-y-desarrollo-con-ROS-2#s22). Después consulta:

```bash
ros2 --help
ros2 pkg prefix demo_nodes_cpp
ros2 pkg prefix demo_nodes_py
```

La ayuda debe mostrar los verbos de la CLI y cada consulta de paquete debe devolver un prefijo de instalación. Si un paquete no se encuentra, la prueba de comunicación todavía no puede empezar.

## 2. Ejecutar el talker C++

En la primera terminal, con Jazzy activado:

```bash
ros2 run demo_nodes_cpp talker
```

Debe aparecer periódicamente una línea parecida a:

```text
[talker]: Publishing: 'Hello World: 1'
```

Deja el talker en ejecución mientras preparas la segunda terminal.

## 3. Ejecutar el listener Python

Abre otra terminal, activa la misma distribución y ejecuta:

```bash
ros2 run demo_nodes_py listener
```

El listener debe mostrar los mensajes que recibe:

```text
[listener]: I heard: [Hello World: 1]
```

El contador exacto depende de cuándo arrancó el listener. Si aparecen varios mensajes con valores crecientes, esta prueba confirma que el publisher y el subscriber se descubrieron y comunicaron en esas condiciones. Detén cada proceso con `Ctrl+C`.

## Si no funciona

- Si `ros2` no se encuentra, vuelve a la comprobación de entorno de 2.2.
- Si `ros2 pkg prefix` no encuentra un demo, comprueba que está instalado y que la terminal cargó la instalación correcta.
- Si el talker publica pero el listener no imprime mensajes, confirma que ambas terminales usan la misma distribución y el mismo `ROS_DOMAIN_ID`; si no se ha configurado, deja el valor por defecto en ambas. Espera unos segundos para permitir el discovery.

Esta prueba no certifica comunicación entre máquinas ni valida todas las configuraciones de red o QoS. Para repetirla con nodos propios, sigue la práctica [Responsabilidades separadas en una aplicación ROS 2](../1_Qué_Es_ROS_2_Y_Cómo_Está_Organizado/README.md); la inspección de nodos, procesos y `rqt_graph` ya está en [Inspeccionar nodos y procesos](../1_Qué_Es_ROS_2_Y_Cómo_Está_Organizado/2_inspeccionar_nodos.md).
