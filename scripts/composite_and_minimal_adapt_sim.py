"""
Copyright (c) 2026 Abhishek Singh
Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
Repository: https://github.com/Abhishek1033ubuntu/servo-actuator-micronano-solid-lubrication-sim
License: MIT

Sub-100 nm Micro-Nano Solid Lubrication (No Thin Liquid Filming) +
Minimal Bolt-On Hardware Adaptation Margin & Sensitivity Model.
"""

import numpy as np


def evaluate_no_film_minimal_adapt(
    particle_diam_nm: float = 80.0,
    agglomeration_index: float = 0.10,
    liner_drag_factor: float = 0.65,
    ripple_attenuation: float = 0.12,
    dither_boost: float = 1.35,
    base_no_film_hyst_pct: float = 1.08,
    base_dust_wicking: float = 0.22,
    nominal_clearance_um: float = 3.0,
):
    """Evaluate cluster size, hysteresis (% FS), dust-wicking index, and jam risk."""
    cluster_um = (particle_diam_nm / 1000.0) * (1.0 + 4.0 * agglomeration_index)
    hyst_pct_fs = (
        base_no_film_hyst_pct
        * liner_drag_factor
        * (0.75 + 0.25 * (ripple_attenuation / 0.25))
        / max(dither_boost, 1e-6)
    )
    dust_wicking_index = base_dust_wicking * (1.0 + 0.40 * agglomeration_index)
    jam_risk = min(
        100.0,
        (cluster_um / max(nominal_clearance_um, 1e-6)) * 180.0 + agglomeration_index * 60.0,
    )
    return {
        "cluster_um": round(float(cluster_um), 3),
        "hyst_pct_fs": round(float(hyst_pct_fs), 2),
        "dust_wicking_index": round(float(dust_wicking_index), 2),
        "jam_risk": round(float(jam_risk), 1),
    }


if __name__ == "__main__":
    runs = [
        ("Minimal Adapt (Initial)", dict(agglomeration_index=0.06, liner_drag_factor=0.72, ripple_attenuation=0.15, dither_boost=1.25)),
        ("Lower Liner Drag Only", dict(agglomeration_index=0.06, liner_drag_factor=0.65, ripple_attenuation=0.15, dither_boost=1.25)),
        ("Dither 1.35 + Ripple 0.12", dict(agglomeration_index=0.06, liner_drag_factor=0.72, ripple_attenuation=0.12, dither_boost=1.35)),
        ("Combined Margin (Final)", dict(agglomeration_index=0.10, liner_drag_factor=0.65, ripple_attenuation=0.12, dither_boost=1.35)),
    ]
    print("=== NO-THIN-FILM + MINIMAL ADAPTATION SWEEP ===")
    for label, kw in runs:
        m = evaluate_no_film_minimal_adapt(**kw)
        verdict = "PASS (<0.50%)" if m["hyst_pct_fs"] < 0.50 else "ABOVE 0.50%"
        print(
            f"{label:28s} -> cluster={m['cluster_um']:.3f} um | "
            f"hyst={m['hyst_pct_fs']:.2f}% FS [{verdict}] | "
            f"dust={m['dust_wicking_index']:.2f} | jam={m['jam_risk']:.1f}/100"
        )
