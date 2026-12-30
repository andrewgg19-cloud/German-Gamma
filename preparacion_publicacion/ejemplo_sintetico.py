"""Ejemplo de la documentación original: ejecutar desde la raíz del repositorio."""
from german_gamma import selected, compositional, js

p = selected([0.25] * 4, [1, 1, 0, 0])
observada = (sum(p[:2]), sum(p[2:]))
control = (0.5, 0.5)
sombra = compositional(observada, [control], lambda distribution: distribution[0])
divergencia = js(observada, control)
assert abs(sombra - 0.5) < 1e-12
assert abs(divergencia - 0.3112781244591328) < 1e-12
print(f"distribución seleccionada: {observada}")
print(f"control: {control}")
print(f"diferencia composicional: {sombra:.6f}")
print(f"divergencia Jensen-Shannon: {divergencia:.6f} bits")
