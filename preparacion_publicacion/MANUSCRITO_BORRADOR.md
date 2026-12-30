# German-Gamma: un marco de diagnóstico de la selección y sus efectos sobre las distribuciones observadas

**Andrés Germán García** · Investigador independiente

**Estado:** borrador para revisión científica y editorial. Este documento se prepara a partir del núcleo y el código del repositorio; no presenta resultados empíricos nuevos ni sustituye el documento de marco del autor.

## Resumen

La selección de observaciones puede modificar la distribución sobre la que se calculan los resultados de un análisis. German-Gamma organiza la comparación entre un estado probabilístico basal, el estado condicionado por una regla de selección y controles definidos para el problema. Este manuscrito presenta la formulación de selección, la comparación composicional, medidas de divergencia y una regla operativa de revisión por ventanas. El código disponible implementa un núcleo discreto y contiene pruebas unitarias y un ejemplo sintético. La interpretación depende de la disponibilidad y adecuación de la referencia, del diseño de los controles y de la definición previa de escalas, pesos y umbrales. El método se presenta como un marco de diagnóstico en desarrollo; las pruebas funcionales y los ejemplos sintéticos no constituyen una validación empírica general.

**Palabras clave:** selección; distribución condicionada; control neutro; divergencia de Jensen-Shannon; reproducibilidad; German-Gamma.

## 1. Problema y objetivo

Una conclusión estadística se obtiene a partir de observaciones que pueden haber atravesado restricciones de acceso, medición y selección. El objetivo de German-Gamma es reconstruir esa cadena y estudiar cómo una regla declarada cambia una distribución o un funcional respecto a una referencia y a controles adecuados. El marco distingue la magnitud de un cambio de la atribución de su origen. Ni el cambio observado ni una alerta operativa establecen por sí solos intención, fraude o causalidad.

## 2. Estado basal y selección

Sea (Ω, ℱ, P) un espacio de probabilidad y E ∈ ℱ el evento de selección, con P(E) > 0. Se define Γ = 1_E y, para A ∈ ℱ,

\[
P_{\Gamma}(A)=P(A\mid E)=\frac{P(A\cap E)}{P(E)}. \tag{1}
\]

Si P(A) = 0, entonces P(A ∩ E) = 0. Por tanto, PΓ es absolutamente continua respecto a P, con densidad:

\[
\frac{dP_{\Gamma}}{dP}=\frac{1_E}{P(E)}. \tag{2}
\]

La ecuación (2) expresa una distribución condicionada; no la identifica con una media aritmética. Una media puede ser uno de los funcionales que se evalúen sobre esa distribución. Cuando el estado basal no se observe completamente, se debe declarar el horizonte accesible y limitar la inferencia a lo que permitan los datos.

## 3. Referencia, control y funcional

Sea X una variable de interés. La distribución de X bajo selección se compara con una distribución de control N definida sobre las mismas categorías. Un control neutro es una réplica construida bajo restricciones declaradas que neutraliza el rasgo que se desea examinar; su adecuación depende del diseño y no se obtiene automáticamente. Para un funcional F y K réplicas equiponderadas N₁*, …, Nₖ*, el contraste composicional firmado es:

\[
C_F=F(P_{\Gamma}^{X})-\frac{1}{K}\sum_{k=1}^{K}F(N_k^*). \tag{3}
\]

El funcional, la construcción del control y sus restricciones deben definirse antes de interpretar el resultado. Para X categórica, F puede ser la probabilidad de una categoría. Para otros funcionales debe especificarse una representación compatible con el código.

## 4. Divergencia, entropía y punto neutro

Para distribuciones R y N sobre categorías comunes, M=(R+N)/2 y logaritmos en base 2,

\[
D_{JS}(R,N)=\tfrac12 D_{KL}(R\|M)+\tfrac12 D_{KL}(N\|M). \tag{4}
\]

La divergencia está entre 0 y 1 bit. Para un punto neutro ν expresado como distribución compatible, la distancia utilizada en el núcleo es Ψ = √D_JS(R,ν). La entropía normalizada se define como H*(R)=H(R)/log₂(m), con m ≥ 2 categorías; la brecha |H*(R)−H*(N)| resume una diferencia de entropía, pero no indica por sí sola dónde cambió la composición. Las categorías y la pérdida de soporte deben examinarse explícitamente.

## 5. Índice operativo y revisión temporal

En una ventana Wₜ, el índice del núcleo integra cinco componentes normalizados:

\[
\Omega(W_t)=\alpha D_{JS}+\beta S^*+\gamma(1-E^*)+\delta\Delta H^*+\eta\Psi^*. \tag{5}
\]

Los pesos son no negativos y suman uno. Las escalas, el umbral y el cálculo de la elasticidad E* deben declararse antes del análisis. El núcleo no prescribe un estimador único de elasticidad; el código exige que se proporcione. Ω es un índice operativo, no un valor p. Su calibración requiere un control que represente las condiciones de aplicación.

Una primera excedencia del umbral activa revisión; la persistencia se evalúa mediante k ventanas consecutivas, según la regla y las unidades temporales declaradas. Sin serie temporal apropiada no corresponde inferir persistencia. En ventanas solapadas, el procedimiento debe calibrarse teniendo en cuenta su dependencia.

## 6. Ejemplo sintético reproducible

Se consideran cuatro registros equiprobables con categorías A, A, B y B. El filtro conserva los dos primeros: la distribución de categorías pasa de (0.5, 0.5) a (1, 0). Un control con un registro de cada categoría mantiene (0.5, 0.5) y tiene el mismo tamaño. Para F(p)=p(A), la diferencia composicional es 0.5 y D_JS((1,0),(0.5,0.5)) ≈ 0.311278 bits. El ejemplo ilustra una diferencia de composición bajo una regla concreta; no estima el desempeño del método en datos reales. El script `ejemplo_sintetico.py` reproduce los resultados mediante las funciones del repositorio.

## 7. Evaluación y límites

La implementación debe comprobarse con casos de dominio, controles conocidos y resultados reproducibles. Una evaluación empírica requiere especificar escenarios, alternativas, tamaños de muestra, datos retenidos y excluidos, controles y criterios de comparación con métodos pertinentes. La sensibilidad a categorías, pesos y umbrales debe documentarse. En la ausencia de soporte, el resultado pertinente puede ser «no evaluable», no un valor forzado. Una aplicación fuera de muestra y estudios de calibración son trabajo pendiente.

## 8. Disponibilidad y procedencia

Este borrador se basa en `NUCLEO.md`, `README.md` y `german_gamma.py` del repositorio German-Gamma. Los archivos originales se conservan. Las referencias bibliográficas externas, la versión del documento de marco y los detalles editoriales del destino deberán verificarse antes de una presentación. No se declara aceptación editorial ni validación independiente.
