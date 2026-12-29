from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from zld_brine.crystallizer import na2so4_solubility_wt_pct, recover_glauber_cooling


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ts = np.linspace(0, 60, 80)
    sol = [na2so4_solubility_wt_pct(float(t)) for t in ts]
    tc = np.linspace(0, 25, 26)
    recs = [recover_glauber_cooling(t_cool_c=float(t))["na2so4_recovery_pct"] for t in tc]
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=180)
    axes[0].plot(ts, sol, lw=2, color="#2563eb")
    axes[0].axvline(32.4, color="#dc2626", ls="--", label="Transition 32.4°C")
    axes[0].set(xlabel="Temperature (°C)", ylabel="Solubility (wt% Na₂SO₄)", title="Na₂SO₄ Solubility Curve")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].plot(tc, recs, lw=2, color="#0f766e")
    axes[1].set(xlabel="Cooling Temperature (°C)", ylabel="Na₂SO₄ Recovery (%)", title="Glauber Salt Recovery vs Chiller T")
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    d5 = recover_glauber_cooling(t_cool_c=5.0)
    (out_dir / "summary.json").write_text(json.dumps({"project_id": "J-05", "data_origin": "literature_solubility_table", "at_5C": d5}, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# J-05 Verification Report\n\n- **Cooling to 5°C (1000 kg feed, 22 wt% Na₂SO₄):** {d5['glauber_crystal_kg']:.1f} kg Glauber salt ({d5['na2so4_recovery_pct']:.1f}% recovery)\n", encoding="utf-8")


if __name__ == "__main__":
    main()
