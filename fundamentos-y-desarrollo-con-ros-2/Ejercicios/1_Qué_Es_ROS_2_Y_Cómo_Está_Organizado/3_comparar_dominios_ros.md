# Comparar dominios ROS

Esta práctica reutiliza el publisher C++ y el subscriber Python del ejercicio. Ambos usan el topic `/fundamentos/lectura` y el tipo `std_msgs/msg/Int32`. No hace falta modificar ni reconstruir los paquetes.

Abre tres terminales con ROS 2 Jazzy y el overlay del ejercicio activados. Asigna el mismo `ROS_DOMAIN_ID` a los dos procesos que quieras que se descubran.

## 1. Publisher y subscriber en el mismo dominio

En la primera terminal, inicia el publisher C++ con el dominio 42:

```bash
ROS_DOMAIN_ID=42 ros2 run fundamentos_distribuidos_cpp lector_sensor
```

En la segunda terminal, inicia el subscriber Python con ese mismo dominio:

```bash
ROS_DOMAIN_ID=42 ros2 run fundamentos_distribuidos_python procesador_datos
```

Espera unos segundos a que los participantes se descubran. En la tercera terminal consulta el grafo del dominio 42:

```bash
ROS_DOMAIN_ID=42 ros2 node list
```

La salida debe incluir ambos nombres:

```text
/lector_sensor_cpp
/procesador_datos_python
```

La terminal del subscriber Python debe registrar medidas recibidas y resultados procesados. Así se observa el discovery y la comunicación entre nodos de distintos lenguajes cuando comparten dominio.

## 2. Reiniciar el subscriber en otro dominio

Detén el subscriber Python con `Ctrl+C` y vuelve a iniciarlo en la terminal 2 con el dominio 43:

```bash
ROS_DOMAIN_ID=43 ros2 run fundamentos_distribuidos_python procesador_datos
```

Mantén el publisher C++ en el dominio 42. Espera otra vez unos segundos. Consulta cada grafo indicando el dominio correspondiente:

```bash
ROS_DOMAIN_ID=42 ros2 node list
ROS_DOMAIN_ID=43 ros2 node list
```

El dominio 42 debe mostrar `/lector_sensor_cpp`; el dominio 43, `/procesador_datos_python`. El subscriber ya no debe registrar las medidas del publisher. Cada nodo sigue ejecutándose, pero los participantes están en dominios distintos y no se descubren entre sí.

## Interpretar lo observado

| Síntoma | Primera comprobación |
|---|---|
| Un nodo esperado no aparece en `ros2 node list`. | Comprueba que su proceso sigue activo y compara `ROS_DOMAIN_ID` en la terminal que inició cada nodo y en la terminal de consulta. Si la variable no está definida, ROS 2 usa el dominio 0. |
| El publisher y el subscriber aparecen en listas de dominios diferentes. | Igualar el `ROS_DOMAIN_ID` de los procesos y repetir la comprobación. |
| Los dos nodos aparecen en el mismo dominio, pero no llega el mensaje. | El discovery ya permite verlos; comprueba el nombre y tipo del topic y después las políticas QoS en el Tema 2. |

El dominio es una separación lógica de participantes, no un namespace. Compartir dominio permite discovery, pero no garantiza por sí solo que cualquier par de endpoints pueda intercambiar datos: también deben ser compatibles y la red debe permitir la comunicación.
