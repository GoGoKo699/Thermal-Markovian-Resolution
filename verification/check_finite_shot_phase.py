#!/usr/bin/env python3
"""Verify the finite midpoint baths and the Ramsey estimator identities.

Requires mpmath. Run with python verify_thermal_kms_ramsey.py.
"""

import mpmath as mp


def phase_kernel(omega, context):
    contact = context.mpf("0.4")
    exponential = context.exp(-omega)
    thermal_factor = (1 - exponential) / (1 + exponential)
    return (
        4 * thermal_factor
        * (2 * context.sin(contact * omega) - context.sin(2 * contact * omega))
        / omega**2
    )


def midpoint_baths(k, context):
    band = 2 * context.pi
    shared = [(context.pi / 2, context.mpf("0.5"))]
    positive, negative = list(shared), list(shared)
    for index in range(2 * k):
        angle = (index + context.mpf("0.5")) * context.pi / (2 * k)
        atom = (band * context.cos(angle / 2), context.mpf(1) / (2 * k))
        target = positive if index % 4 in (0, 3) else negative
        target.append(atom)
    return positive, negative


def integrate(bath, kernel):
    return sum(weight * kernel(omega) for omega, weight in bath)


def verify_intervals():
    ctx = mp.iv
    ctx.dps = 60
    cases = [
        (4, "0.02141490488", "2.7270e-4", "2.014e3"),
        (6, "0.002955951479", "4.4832e-9", "1.225e8"),
        (8, "0.0004294126642", "7.8871e-15", "6.964e13"),
        (10, "0.00006263615747", "2.4281e-21", "2.262e20"),
        (12, "0.000009138375319", "1.7896e-28", "3.069e27"),
    ]
    print("k  phase gap       KL upper      necessary shots")
    for k, rounded_gap, rounded_kl, shot_floor in cases:
        plus, minus = midpoint_baths(k, ctx)
        for degree in range(k):
            moment = lambda omega: (omega / (2 * ctx.pi)) ** (2 * degree)
            assert 0 in integrate(plus, moment) - integrate(minus, moment)
        gap = abs(integrate(plus, lambda omega: phase_kernel(omega, ctx))
                  - integrate(minus, lambda omega: phase_kernel(omega, ctx)))
        assert abs(gap - ctx.mpf(rounded_gap)) < ctx.mpf(rounded_gap) * ctx.mpf("1e-9")
        ratio = (ctx.pi / (2 * k + 3)) ** (4 * k)
        kl = 32 * ctx.pi ** (4 * k) / (
            (1 - ctx.exp(-16 / ctx.pi**2)) * ctx.factorial(2 * k + 2)**2 * (1 - ratio)**2
        )
        assert kl < ctx.mpf(rounded_kl)
        assert ctx.log(3) / (2 * kl) > ctx.mpf(shot_floor)
        print(f"{k:2} {rounded_gap:>16} {rounded_kl:>12} {shot_floor:>15}")


def cosine_coeffs(values, degree):
    count = len(values)
    angles = [(j + mp.mpf("0.5")) * mp.pi / count for j in range(count)]
    return [
        (1 if order == 0 else 2) * mp.fsum(
            value * mp.cos(order * angle) for value, angle in zip(values, angles)
        ) / count
        for order in range(degree + 1)
    ]


def approximation(degree):
    h = mp.mpf(1) / (degree + 1)
    delta_h = 1 - mp.cos(h * 2 * mp.pi)

    def weight(omega):
        return (mp.sin(h * omega / 2) / (h * omega / 2)) ** 2

    nodes = 12 * (degree + 1)
    sample_values = []
    for index in range(nodes):
        y = mp.cos((index + mp.mpf("0.5")) * mp.pi / nodes)
        omega = mp.acos(1 - delta_h * (1 + y) / 2) / h
        sample_values.append(phase_kernel(omega, mp) / weight(omega))
    cheb_coeffs = cosine_coeffs(sample_values, degree)

    def polynomial(y):
        return mp.fsum(value * mp.chebyt(order, y) for order, value in enumerate(cheb_coeffs))

    # A degree-m polynomial in cos(angle) has an exact m+1-node midpoint DCT.
    cosine_terms = []
    for index in range(degree + 1):
        cosine = mp.cos((index + mp.mpf("0.5")) * mp.pi / (degree + 1))
        cosine_terms.append(polynomial(2 * (1 - cosine) / delta_h - 1))
    return h, weight, polynomial, cosine_coeffs(cosine_terms, degree)


def verify_estimator():
    mp.mp.dps = 70
    bath, _ = midpoint_baths(8, mp)
    exact_phase = integrate(bath, lambda omega: phase_kernel(omega, mp))
    print("\nDegree  noiseless likelihood error  coefficient l1 on Gamma")
    for degree in (3, 6, 9, 12):
        h, weight, polynomial, coeffs = approximation(degree)

        def decay(index):
            return 4 * integrate(bath, lambda omega: (1 - mp.cos(index * h * omega)) / omega**2)

        # Exact means exercise the same clipping and log used for empirical shots.
        exponent = [-mp.log(min(1, max(mp.exp(-2), mp.exp(-decay(j)))))
                    for j in range(degree + 2)]
        time_coeffs = [mp.mpf(0)] * (degree + 2)
        estimate = mp.mpf(0)
        for index, coefficient in enumerate(coeffs):
            moment = (exponent[index + 1] - 2 * exponent[index]
                      + exponent[abs(index - 1)]) / (4 * h**2)
            spectral = integrate(bath, lambda omega: weight(omega) * mp.cos(index * h * omega))
            assert abs(moment - spectral) < mp.mpf("1e-60")
            estimate += coefficient * moment
            time_coeffs[index + 1] += coefficient / (4 * h**2)
            time_coeffs[index] -= coefficient / (2 * h**2)
            time_coeffs[abs(index - 1)] += coefficient / (4 * h**2)
        delta_h = 1 - mp.cos(h * 2 * mp.pi)
        direct = integrate(
            bath, lambda omega: weight(omega) * polynomial(2 * (1 - mp.cos(h * omega)) / delta_h - 1)
        )
        assert abs(estimate - direct) < mp.mpf("1e-45")
        error = abs(estimate - exact_phase)
        norm = mp.fsum(abs(value) for value in time_coeffs[1:])
        print(f"{degree:6d} {mp.nstr(error, 8):>26} {mp.nstr(norm, 8):>24}")


if __name__ == "__main__":
    verify_intervals()
    verify_estimator()
