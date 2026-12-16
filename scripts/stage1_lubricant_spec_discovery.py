"""
Copyright (c) 2026 Abhishek Singh
Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
Repository: https://github.com/Abhishek1033ubuntu/servo-actuator-micronano-solid-lubrication-sim
License: MIT

Stage 1 Lubricant Rheology, Thermal, Squeeze-Film & Hysteresis Screening Model
for 210 bar Precision Hydraulic Servo-Actuators (Zero Core Redesign).
"""

import numpy as np


def evaluate_lubricant_candidate(
    name: str,
    eta_40_mpas: float,
    b_temp_k: float,
    alpha_p_gpa_inv: float,
    mu_boundary: float,
    ripple_amp_bar: float = 10.0,
    ripple_attenuation: float = 0.25,
    dither_boost: float = 1.0,
    temp_c: float = 55.0,
    nominal_clearance_um: float = 3.0,
):
    """Evaluate film thickness, hysteresis (% FS), and ripple attenuation for a candidate fluid."""
    t_kelvin = temp_c + 273.15
    t_ref_k = 313.15  # 40 C reference
    visc_temp_factor = np.exp(b_temp_k * (1.0 / t_kelvin - 1.0 / t_ref_k))
    eff_visc_mpas = eta_40_mpas * visc_temp_factor

    # Piezoviscous & squeeze-film support at ~210 bar (0.21 GPa)
    piezo_boost = np.exp(min(alpha_p_gpa_inv * 0.21, 1.5))
    h_min_um = (
        1.15
        * (eff_visc_mpas / 42.0) ** 0.22
        * (piezo_boost / 1.45) ** 0.35
        * (3.0 / max(nominal_clearance_um, 0.5)) ** 0.15
    )

    eff_ripple_bar = ripple_amp_bar * ripple_attenuation
    hyst_pct_fs = (
        (mu_boundary / 0.045)
        * (0.68 + 0.045 * eff_ripple_bar)
        * (1.0 / max(dither_boost, 0.5))
        * (1.50 / max(h_min_um, 0.4))
    )

    return {
        "candidate": name,
        "eff_visc_mpas": round(float(eff_visc_mpas), 2),
        "h_min_um": round(float(h_min_um), 2),
        "hyst_pct_fs": round(float(hyst_pct_fs), 2),
        "eff_ripple_bar": round(float(eff_ripple_bar), 2),
    }


if __name__ == "__main__":
    candidates = [
        evaluate_lubricant_candidate("Unmitigated Baseline Fluid", 32.0, 1150.0, 11.0, 0.140, 10.0, 1.00, 1.00),
        evaluate_lubricant_candidate("PAO/POE ISO VG 46 (Fluid Only)", 44.0, 1600.0, 16.5, 0.045, 10.0, 0.25, 1.00),
        evaluate_lubricant_candidate("PAO/POE + Ripple Damper + Dither", 44.0, 1600.0, 16.5, 0.032, 10.0, 0.15, 1.25),
    ]
    print("=== STAGE 1 LUBRICANT & BOUNDARY SCREENING ===")
    for c in candidates:
        print(
            f"{c['candidate']:34s} | visc={c['eff_visc_mpas']:5.2f} mPa*s | "
            f"h_min={c['h_min_um']:4.2f} um | hyst={c['hyst_pct_fs']:5.2f}% FS | "
            f"ripple={c['eff_ripple_bar']:4.2f} bar"
        )
