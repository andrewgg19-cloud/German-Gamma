# German-Gamma | Núcleo para Paper 1

Andrés Germán García · 29 de diciembre de 2026

## De la observación al dictamen

La estrategia **Cooperación-Ruptura** parte de la interpretación declarada. El auditor reconstruye la selección, aplica controles neutros, temporales o geométricos y revisa la interpretación si encuentra una desviación persistente y cuantificable. Debe conservar la regla, los datos de origen, las exclusiones, las ventanas, las restricciones del control y el funcional aplicado.

1. **Estado MAYUSCULA.** El espacio (Ω, ℱ, P) describe la situación previa a la selección. Si el alcance de observación ya está acotado, declarar esa restricción basal.
2. **Selección.** Para un evento medible E, Γ = 𝟙_E. Si P(E) > 0, PΓ(A) = P(A ∩ E)/P(E). De P(A) = 0 se sigue PΓ(A) = 0, así que PΓ ≪ P y dPΓ/dP = Γ/P(E).
3. **Estado Natural.** Los registros retenidos constituyen la observación efectiva. La «media no estadística convencional» PΓ representa probabilísticamente la selección. Para una variable X y una ventana Wₜ, Rₜ es la ley de X condicionada a Wₜ ∩ E, siempre que su probabilidad sea positiva.
4. **Funcional e interpretación.** F actúa sobre la distribución elegida. Registrar sus unidades, estimación e incertidumbre. En v5.8 se usaba F también para el conjunto final. Aquí F designa el funcional.

## Controles y sombras

El **clon neutro** NΓ* conserva las restricciones declaradas por el responsable del diseño. Especificar qué rasgo se neutraliza, cómo se generan las réplicas y cómo se obtiene la distribución de referencia Nₜ. El **punto neutro** νₜ es el origen local de mínima deformación. Declarar su criterio de elección independientemente del resultado.

Con categorías comunes y m ≥ 2, H(p) = −Σ pᵢ log₂ pᵢ, con 0 log 0 = 0. H* = H/log₂ m. La brecha es |H*(Rₜ) − H*(Nₜ)|. Su magnitud no identifica dónde se redistribuyó la masa. Examinar también las categorías y los excluidos.

Para M = (R + N)/2, D_JS = [KL(R‖M) + KL(N‖M)]/2 en bits. La divergencia está en [0,1]. La distancia al punto neutro es Ψ = √D_JS(R,ν). En coordenadas físicas normalizadas puede emplearse la distancia euclídea entre z(R) y z(ν), declarando la transformación.

- **Sombra geométrica.** Para r_ab = P(Γ=1 | a,b) con cuatro estratos observables y tasas positivas, I_G = r₀₀r₁₁/(r₀₁r₁₀) y D_G = |ln I_G|. Las tasas nulas requieren tratamiento explícito. El código rechaza ese caso.
- **Sombra composicional geométrica.** C_F = F(PΓ) − E[F(NΓ*)], sobre la misma variable. Conservar el signo al informar. El código promedia los funcionales de réplicas equiponderadas.

## Horizonte y apelación temporal

Ω(Wₜ) = α D_JS(Rₜ,Nₜ) + β S* + γ(1−E*) + δ ΔH* + η Ψ*.

Los cinco pesos son no negativos y suman uno. Fijarlos con antelación junto con el umbral Ωc y escalas positivas. Elegir S* = min(1,D_G/τ_G) o min(1,|C_F|/τ_C). ΔH* es la brecha normalizada anterior y Ψ* = min(1,Ψ/τ_ν). E* es la elasticidad geométrica espejo en [0,1]. El documento de marco no aporta un estimador único. La aplicación debe declarar su cálculo y proporcionarlo a la función audit. No reajustar pesos tras observar resultados.

La combinación convexa garantiza 0 ≤ Ω(Wₜ) ≤ 1. El símbolo Ω sin argumento también designa el espacio muestral. El horizonte numérico difiere del dominio observable H de v5.8.

La primera ventana con Ω > Ωc activa revisión inmediata. Se confirma persistencia al cerrar k ventanas consecutivas por encima del umbral. Una igualdad interrumpe la racha. Si falta una ventana, analizar los tramos por separado. Usar k = max(2,⌈ℓc/s⌉), con longitud de correlación del clon y paso en las mismas unidades. Si se desconoce ℓc, prefijar k y evaluar sensibilidad. Un ejemplo es k = 3.

> En German-Gamma, La instancia de apelación se incluye para corregir errores al momento, además de que de ninguna manera se usen para actividades ilícitas

La hipótesis de referencia es ausencia de persistencia crítica frente a la alternativa de una racha de al menos k excedencias. Una alerta aislada queda pendiente. Registrar correcciones, responsables y justificación. La regla constituye un criterio operativo. Para atribuir significación, calibrar el procedimiento completo bajo el control, incluido el solapamiento entre ventanas. Bonferroni y Holm controlan el error familiar con valores p válidos. Benjamini–Hochberg controla la tasa esperada de falsos descubrimientos bajo sus supuestos de dependencia. Ω no es un valor p.

> El resultado final no se interpreta solo por su valor numérico, sino por la cadena de expresión probabilística que lo hizo visible.
