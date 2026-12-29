# German-Gamma

**Andrés Germán García** · Cita bibliográfica recomendada para el autor · Germán García, A.

German-Gamma audita cómo una selección, una ventana temporal o una regla de análisis modifica la distribución de los datos y la interpretación del resultado. El investigador elige el funcional estadístico según el experimento. La pregunta central es qué parte de la conclusión se mantiene al reconstruir la selección y compararla con controles adecuados.

**P → Γ → PΓ → F(PΓ) → interpretación científica o técnica**

El Estado MAYUSCULA es el espacio probabilístico basal. Γ determina qué observaciones se conservan. El Estado Natural es el conjunto observado tras la selección, representado por PΓ, la «media no estadística convencional» en la terminología del autor. Matemáticamente PΓ es una medida condicionada. Una media aritmética puede ser uno de los funcionales F.

- [Núcleo matemático para Paper 1 y criterios de interpretación](NUCLEO.md)
- [German-Gamma Evolutivo · extensión separada](EVOLUTIVO.md)
- [Implementación discreta](german_gamma.py) y [pruebas](test_german_gamma.py)
- [Aplicación exploratoria con Forecaster](forecaster/README.md)

## Ejemplo de control

En una ventana de cuatro registros equiprobables con categorías A, A, B, B, el filtro conserva los dos primeros. Al agrupar por categoría, la distribución pasa de (0.5, 0.5) a (1, 0). Un control que conserva un registro de cada categoría mantiene (0.5, 0.5). Ambos conjuntos tienen tamaño dos. La composición explica la diferencia en la proporción de A.

```python
from german_gamma import selected, compositional, js

p = selected([.25]*4, [1,1,0,0])
r = (sum(p[:2]), sum(p[2:]))
n = (.5,.5)
print(compositional(r, [n], lambda x: x[0]))  # 0.5
print(js(r, n))  # 0.311278... bits
```

Ejecutar `python -m unittest -v` desde la raíz con Python 3.12. El ejemplo es sintético. Las pruebas verifican cálculos y condiciones de dominio. La validación empírica depende del diseño de cada estudio.

> La analogía orienta; la métrica define.
