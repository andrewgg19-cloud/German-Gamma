# Preparación editorial y procedencia

Este directorio es una propuesta de preparación para publicación. Los documentos y código originales del repositorio se preservan en sus rutas actuales.

## Fuentes utilizadas

- `README.md`: alcance, cadena de selección y ejemplo sintético.
- `NUCLEO.md`: definiciones, control, componentes, índice y apelación temporal.
- `german_gamma.py` y `test_german_gamma.py`: implementación y pruebas funcionales.
- Rama base consultada: `main`, commit `b897f8f25c55772dc3a0366008f7fbc90ae6d01a`.

## Comprobación reproducible

Desde la raíz del repositorio, ejecutar `python -m unittest -v` y `python -m preparacion_publicacion.ejemplo_sintetico`. El ejemplo requiere únicamente Python y el módulo del repositorio. Las pruebas funcionales no equivalen a validación externa.

## Pendientes para envío

1. Contrastar con el documento de marco designado por el autor y comprobar versiones anteriores y nomenclatura.
2. Añadir referencias pertinentes y comprobar afirmaciones de novedad frente a la literatura.
3. Completar calibración, comparación con métodos pertinentes y evaluación fuera de muestra.
4. Declarar procedimiento de construcción de controles, definición de elasticidad, sensibilidad a pesos, intervalos y umbrales.
5. Decidir la revista y adaptar formato, declaraciones, licencia y disponibilidad de materiales.

No se presenta el ejemplo sintético como evidencia de rendimiento en aplicaciones reales.
