# Cuaderno de investigación del problema 616

## Selección y objetivo · 23 de diciembre de 2026

Determinar, para todo entero r ≥ 3, la menor cota universal T(r) del número transversal de un hipergrafo r-uniforme en el que cada subfamilia no vacía cuya unión tiene a lo sumo 3r−3 puntos tiene un punto común. La condición se aplica a subfamilias de cualquier tamaño. El caso infinito admite una reducción finita por ramificación.

- [Erdős Problem a Day](https://erdosproblemaday.com/problem/616), [datos de teorth](https://github.com/teorth/erdosproblems/blob/8c7e3d57f3bfb070a10549d06c633df082e38017/data/problems.yaml#L11652-L11665) y [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/issues/831). El registro figura abierto y sin solución formal. La [ficha de Bloom](https://www.erdosproblems.com/616) se cotejó por transcripción en [la wiki](https://erdosproblems.ai/wiki/problems/extremal_graph_theory/E0616).
- [Erdős, Hajnal y Tuza, 1991](https://doi.org/10.1016/0097-3165(91)90074-Q). La [construcción con puntos privados](https://erdosproblemaday.com/report/616) da T(r) ≥ t+1 si r ≥ 5t+1+⌊(t−1)/3⌋.
- [Cinna Davis y OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-616-local-transversals/linear-errors/) y [simetría](https://itsdavis.com/solved-conjectures/results/erdos-616-local-transversals/split-symmetry/) introducen listas y pruebas de particiones. [Javi López](https://github.com/Javilop/erdos-616-local-transversals) usa intersecciones de pares y dos escalas. [Diego Roldan](https://github.com/nanolabs-studio/erdos-616-local-transversal-bound) y su [resultado posterior](https://erdosproblemaday.com/submission/uk2ps5) llegan a 5+1/40000 en el denominador y a valores exactos adicionales en rangos pequeños. [Hashimoto](https://doi.org/10.5281/zenodo.25547808) anuncia formalizaciones de resultados previos y de otros umbrales.
- La búsqueda incluyó los catálogos, DataCite, GitHub y las contribuciones de diciembre. No se encontró una solución general. El 1192, también examinado, quedó bloqueado por la pérdida de dimensión en las sumas del mismo color.

## Evolución

Intenté forzar el núcleo extremal de 3t+1 puntos desde un solo par de aristas con intersección grande. Las dos mitades de su intersección dan una tercera parte que depende de la partición. Una comparación de solo dos particiones deja sin controlar esa dependencia. El intento con tres pares independientes acumula la peor pérdida tres veces. Se ensayó medir conjuntamente los tres defectos mediante segundos momentos y comparar directamente las muestras de dos listas. En una matriz de cuatro intercambios las longitudes de los cuatro defectos se cancelan al contar intersecciones. La comparación directa omitía intersecciones entre el interior de una región y el exterior de otra. Quedó descartada. La prueba final conserva el promedio conjunto y divide la comparación de pares según el tamaño de sus intersecciones triples.

## Resultado parcial y límite

El [manuscrito](output/pdf/paper.pdf) propone T(r) ≤ ⌈5500(r+2)/27501⌉. Para cada k positivo y r = 27501k−2 la cota baja en ⌈34500k/200001⌉ frente al apartado B del envío de Roldan. El ejemplo más pequeño de esa progresión es r = 27499, con cota 5500 frente a 5501. Eso no determina T(27499). No se afirma prioridad absoluta.

La selección de tres pares se hace con una suma de segundos momentos. En las particiones se conserva la intersección sin recortarla para distinguir si contiene más de t puntos comunes con otra arista. Si todas las comparaciones de dos pares superan ese umbral se usan exclusiones complementarias. Tras la cancelación en la matriz de intercambios, bastan las dos direcciones de menor coste para producir las cuatro aristas finales.

La prueba necesita 4⌊t/2⌋ > t+20η+2 con η=250z, z=r+2−5t. El umbral de la construcción inferior permite que z se acerque a t/3, muy fuera de este intervalo. Para progresar hacia la respuesta exacta, el siguiente paso es estudiar las restricciones conjuntas de tres o más particiones que comparten una parte. El control negativo de check_exchange.py alcanza la igualdad 4⌊t/2⌋ = t+20η+2 con las restricciones de solape de una sola matriz. Es una obstrucción a esa estimación aislada, sin afirmar que la matriz provenga de un hipergrafo.

## Comprobaciones y revisión

Con Python 3.10, make check reproduce [los resultados](checks.txt). check_front.py usa fracciones en seis vértices para verificar las cotas afines de listas. check_exchange.py contrasta las comparaciones locales y ejemplos negativos. check_finish.py verifica la aritmética de los dos casos de recorte, las dos paridades del cuarto conjunto y un control negativo de la omisión de puntos. El razonamiento general se encuentra en [paper.tex](paper.tex). Las muestras no lo sustituyen.

Un agente de Codex GPT-6 distinto de los que desarrollaron el argumento recibió el manuscrito para buscar errores sin recibir un veredicto previo. Detectó que la triple intersección del final podía tener puntos en X fuera de W. Se añadieron a la exclusión y se abonó su contribución a la cuenta de incidencias. También detectó un fallo para t impar. La prueba separa ahora el caso b < t−y. Tras releer las correcciones y la comparación con Roldan, el revisor no dejó objeciones matemáticas pendientes. No hay revisión humana ni verificación formal de este manuscrito.
