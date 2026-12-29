# Germán Gamma y Forecaster

Aquí GG identifica predicciones de radio fuera de pliegue ya calculadas. El script compara esas predicciones con Forecaster. Los errores y las puntuaciones de esta aplicación no estiman el [horizonte German-Gamma](../NUCLEO.md). El entrenamiento original queda fuera del script.

Material de Andrés Germán García, procedente de [Sci-Data-Manuscripts](https://github.com/andrewgg19-cloud/Sci-Data-Manuscripts/tree/5a6a881255b369b6e1516aa23acc5ac7d6f137a3/Estadistica_y_probabilidad).

- [Código de comparación](gg_forecaster_comparacion_completa.py)
- [Datos de entrada: 897 planetas](datos_897_gg.csv)
- [Resumen de resultados y limitaciones](RESUMEN_FORECASTER_COMPLETO.json)
- [Informe de error individual](INFORME_ERROR_INDIVIDUAL.md)

La comparación es exploratoria. El intervalo del 95 % para la diferencia de CRPS incluye cero. El CSV de salida `resultados_forecaster_897.csv` se genera con el script; la [colección de origen](https://github.com/andrewgg19-cloud/Sci-Data-Manuscripts/blob/5a6a881255b369b6e1516aa23acc5ac7d6f137a3/Estadistica_y_probabilidad/INDICE_PUBLICACION.md) conserva el original como archivo reconstruible.
