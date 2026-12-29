"""Glauber-salt cooling crystallization and evaporative NaCl recovery balance."""
from __future__ import annotations


def na2so4_solubility_wt_pct(temp_c: float) -> float:
    """Piecewise solubility approximation for Na2SO4 (anhydrous basis, wt%) in water."""
    if temp_c <= 32.4:
        return float(4.8 + 0.85 * temp_c)
    return float(32.5 - 0.045 * (temp_c - 32.4))


def recover_glauber_cooling(
    feed_kg: float = 1000.0, w_na2so4_feed: float = 0.22, w_nacl_feed: float = 0.08, t_cool_c: float = 5.0
) -> dict[str, float]:
    w_salt_in_glauber = 142.04 / 322.20  # 0.44084
    w_sat = na2so4_solubility_wt_pct(t_cool_c) / 100.0
    m_cryst = feed_kg * max(0.0, (w_na2so4_feed - w_sat) / max(w_salt_in_glauber - w_sat, 1e-6))
    m_ml = feed_kg - m_cryst
    m_na2so4_rec = m_cryst * w_salt_in_glauber
    recovery_pct = 100.0 * m_na2so4_rec / (feed_kg * w_na2so4_feed)
    return {
        "glauber_crystal_kg": float(m_cryst),
        "mother_liquor_kg": float(m_ml),
        "na2so4_recovered_kg": float(m_na2so4_rec),
        "na2so4_recovery_pct": float(recovery_pct),
        "nacl_remaining_kg": float(feed_kg * w_nacl_feed),
    }
