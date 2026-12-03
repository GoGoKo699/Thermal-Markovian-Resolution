#!/usr/bin/env python3
"""Compare the finite-window witness in frequency and time representations."""

import json
import math

import numpy as np


TERMS = 100_000
ROUNDING_ALLOWANCE = 1.0e-12


def comb_check(gamma, beta, horizon, window):
    half = horizon / 2.0
    gap = window - horizon
    odd = np.arange(1, 2 * TERMS, 2, dtype=float)
    frequencies = np.pi * odd / window
    inverse_square = 1.0 / frequencies**2
    mode_weight = 2.0 * gamma / window

    free_exponents = []
    for time in (window / 3.0, horizon, window):
        exponent = 8.0 * mode_weight * np.dot(
            np.sin(frequencies * time / 2.0) ** 2, inverse_square
        )
        free_exponents.append(2.0 * gamma * time - float(exponent))

    coupled_weights = mode_weight * np.tanh(beta * frequencies / 2.0)
    finite_comb_phase = 4.0 * np.dot(
        coupled_weights * inverse_square,
        2.0 * np.sin(frequencies * half) - np.sin(frequencies * horizon),
    )

    thermal_rates = np.pi * odd / beta
    half_factor = -np.expm1(-thermal_rates * half)
    full_factor = -np.expm1(-thermal_rates * horizon)
    reference_terms = (half_factor / thermal_rates) ** 2
    image_terms = reference_terms * full_factor * (
        np.exp(-thermal_rates * gap) / (1.0 + np.exp(-thermal_rates * window))
    )
    reference_phase = 8.0 * gamma / beta * float(np.sum(reference_terms))
    image_shift = 8.0 * gamma / beta * float(np.sum(image_terms))
    time_image_phase = reference_phase + image_shift

    # A decreasing positive sum is at most the integral starting one index earlier.
    odd_tail = 1.0 / (2.0 * (2 * TERMS - 1))
    comb_tail = (window / np.pi) ** 2 * odd_tail
    image_tail = (beta / np.pi) ** 2 * odd_tail
    free_tail_bound = 8.0 * mode_weight * comb_tail
    phase_tail_bound = (
        12.0 * mode_weight * comb_tail + 16.0 * gamma / beta * image_tail
    )
    if min(free_exponents) < -ROUNDING_ALLOWANCE:
        raise AssertionError("truncating a positive spectrum increased a free exponent")
    if max(free_exponents) > free_tail_bound + ROUNDING_ALLOWANCE:
        raise AssertionError("free exponent deficit exceeds the comb tail bound")
    phase_error = abs(finite_comb_phase - time_image_phase)
    if phase_error > phase_tail_bound + ROUNDING_ALLOWANCE:
        raise AssertionError("spectral and image phases disagree beyond both tail bounds")

    thermal_scale = gamma * beta * math.exp(-math.pi * gap / beta)
    first_image_term = 8.0 * gamma / beta * float(image_terms[0])
    if not 0.0 < first_image_term <= image_shift <= thermal_scale:
        raise AssertionError("positive thermal image shift violates the analytic bounds")
    event_distance = math.exp(-gamma * horizon) * math.sin(image_shift / 2.0)
    operational_upper = (
        thermal_scale / 2.0 * (1.0 + 2.0 * beta / (math.pi * window))
    )
    if not 0.0 < event_distance <= operational_upper:
        raise AssertionError("one-contact witness violates the operational upper bound")

    return {
        "gamma": gamma,
        "beta": beta,
        "horizon": horizon,
        "calibration_window": window,
        "positive_modes_and_image_terms": TERMS,
        "maximum_free_exponent_deficit": max(free_exponents),
        "free_tail_bound": free_tail_bound,
        "finite_comb_phase": float(finite_comb_phase),
        "time_image_phase": time_image_phase,
        "phase_difference": float(phase_error),
        "phase_tail_bound": phase_tail_bound,
        "reference_to_comb_phase_shift": image_shift,
        "reference_to_comb_event_distance": event_distance,
        "operational_upper_bound": operational_upper,
    }


if __name__ == "__main__":
    cases = ((0.2, 1.0), (0.4, 1.4), (0.5, 2.0))
    reports = [comb_check(1.0, beta, 1.0, window) for beta, window in cases]
    print(json.dumps(reports, indent=2))
