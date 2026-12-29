# `J-05` — Textile Dye-House Brine Salt Recovery (Fractional Crystallization) TEA & Purity Assessment

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Waste Recovery & Circular Economy | **Tier:** Intermediate | **Priority Score:** 8.26/10 (Rank #26)  
> **Contribution Class:** `Integration + Indian ZLD Context` | **Data Provenance:** `literature_solubility_table`

## Engineering Problem
Tamil Nadu ZLD plants recover mixed NaCl + Na₂SO₄ salts from dye-house RO reject/MEE concentrate, yet mixed contaminated salt has near-zero resale value and accumulates as hazardous solid waste mounds!

## Scope & Implementation Summary
Fractional crystallization mass-balance simulator for Tirupur textile ZLD ternary brine (NaCl-Na2SO4-H2O) contrasting Glauber-salt cooling recovery vs evaporative NaCl crystallization.

## Mathematical Model & Governing Equations
- Lever-rule crystallization mass balance: $m_{crystal} = m_{feed}\frac{w_f - w_{sat}(T)}{w_{crystal} - w_{sat}(T)}$
- Glauber salt hydration: $\mathrm{Na_2SO_4 \cdot 10H_2O}$ ($44.1\%$ $\mathrm{Na_2SO_4}$ by mass)

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/zld-brine-salt-recovery.git
cd zld-brine-salt-recovery
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m zld_brine.cli --out-dir results
```

## Repository Layout
```text
zld-brine-salt-recovery/
├── src/zld_brine/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Linke, W. F., & Seidell, A. (1965). *Solubilities of Inorganic and Metal-Organic Compounds* (4th ed.). ACS.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/zld-brine-salt-recovery`.
