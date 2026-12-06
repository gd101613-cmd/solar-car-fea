"""Closed-form reference and a simple markdown report."""


def cantilever_tip_deflection(P, L, E, b, h):
    """Euler-Bernoulli tip deflection magnitude: P L^3 / (3 E I)."""
    I = b * h**3 / 12.0
    return abs(P) * L**3 / (3.0 * E * I)


def max_bending_stress(P, L, b, h):
    """Peak bending stress at the clamped root: M c / I."""
    I = b * h**3 / 12.0
    return abs(P) * L * (h / 2.0) / I


def make_report(case, fea_defl, analytic_defl, sigma_max, yield_strength):
    err = (fea_defl - analytic_defl) / analytic_defl * 100.0
    sf = yield_strength / sigma_max
    return (
        f"# {case['title']}\n\n"
        f"| Quantity | Value |\n|---|---|\n"
        f"| Tip deflection (FEA) | {fea_defl * 1e3:.4f} mm |\n"
        f"| Tip deflection (Euler-Bernoulli) | {analytic_defl * 1e3:.4f} mm |\n"
        f"| Difference | {err:+.2f} % |\n"
        f"| Peak bending stress (analytic) | {sigma_max / 1e6:.2f} MPa |\n"
        f"| Safety factor vs yield | {sf:.2f} |\n"
    )
