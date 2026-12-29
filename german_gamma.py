"""German-Gamma. Núcleo discreto para una ventana y apelación temporal."""
from math import ceil, fsum, isclose, isfinite, log, log2, sqrt


def _unit(x):
    if not isfinite(x) or not 0 <= x <= 1:
        raise ValueError("Se requiere un valor finito en [0,1]")
    return x


def _law(p, m):
    p = tuple(_unit(x) for x in p)
    if m < 2 or len(p) != m or not isclose(fsum(p), 1, rel_tol=1e-12):
        raise ValueError("Distribución incompatible o sin normalizar")
    return p


def selected(p, gamma):
    """Condiciona sobre átomos. Para datos repetidos agregar después por categoría."""
    p = _law(p, len(p))
    if len(gamma) != len(p) or any(b not in (0, 1) for b in gamma):
        raise ValueError("Una decisión binaria por átomo")
    kept = [x*b for x, b in zip(p, gamma)]
    mass = fsum(kept)
    if not mass:
        raise ValueError("Selección de masa nula")
    return tuple(x/mass for x in kept)


def _entropy(p):
    return -fsum(x*log2(x) for x in p if x)


def js(p, q):
    p, q = _law(p, len(p)), _law(q, len(p))
    mix = [(x+y)/2 for x, y in zip(p, q)]
    d = _entropy(mix) - (_entropy(p)+_entropy(q))/2
    return min(1., max(0., d))


def geometric(r00, r01, r10, r11):
    a, b, c, d = (log(_unit(x)) for x in (r00, r01, r10, r11))
    return abs(fsum((a, d, -b, -c)))


def compositional(real, clones, functional):
    """Réplicas equiponderadas del clon neutro, bajo un diseño declarado."""
    real = _law(real, len(real))
    values = [functional(_law(c, len(real))) for c in clones]
    if not values:
        raise ValueError("Faltan réplicas")
    return functional(real) - fsum(values)/len(values)


def audit(real, neutral, point, *, elasticity, weights, tau_shadow,
          tau_point, dg=None, cf=None):
    """Distribuciones de X alineadas. N y el punto local se especifican por separado."""
    m = len(real)
    r, n, v = (_law(p, m) for p in (real, neutral, point))
    w = _law(weights, 5)
    if (dg is None) == (cf is None):
        raise ValueError("Elegir exactamente una sombra")
    shadow = dg if dg is not None else abs(cf)
    if not isfinite(shadow) or shadow < 0:
        raise ValueError("Sombra inválida")
    if any(not isfinite(t) or t <= 0 for t in (tau_shadow, tau_point)):
        raise ValueError("Escalas positivas finitas")
    gap = abs(_entropy(r)-_entropy(n))/log2(m)
    psi = sqrt(js(r, v))
    components = dict(js=js(r, n), shadow=min(1, shadow/tau_shadow),
                      one_minus_e=1-_unit(elasticity), gap=min(1, gap),
                      psi_scaled=min(1, psi/tau_point))
    return dict(components=components, psi=psi,
                omega=fsum(a*b for a, b in zip(w, components.values()))/fsum(w))


def persistence(scores, threshold, *, k=None, correlation=None, step=None):
    """Devuelve (alerta, confirmación) al cierre de cada ventana consecutiva."""
    _unit(threshold)
    if correlation is not None or step is not None:
        if (k is not None or correlation is None or step is None or
                not isfinite(correlation) or correlation < 0 or
                not isfinite(step) or step <= 0):
            raise ValueError("Especificar k o bien longitud y paso")
        k = max(2, ceil(correlation/step))
    if type(k) is not int or k < 2:
        raise ValueError("Se requiere k entero >= 2")
    run, out = 0, []
    for x in scores:
        alert = _unit(x) > threshold
        run = run + 1 if alert else 0
        out.append((alert, run >= k))
    return out
