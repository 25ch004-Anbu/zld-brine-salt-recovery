import pytest

from zld_brine.crystallizer import recover_glauber_cooling


def test_lever_rule_conservation():
    r = recover_glauber_cooling(1000.0, 0.22, 0.08, 5.0)
    assert r["glauber_crystal_kg"] + r["mother_liquor_kg"] == pytest.approx(1000.0, abs=1e-6)
    assert r["na2so4_recovery_pct"] > 50.0
