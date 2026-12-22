# HLTH-20134: Pure Lean 4 Formal Resolution of HLTH-20134: Grand Challenges in Nutritional Methodology, Attenuation Bias, and Biomarker Calibration

[![Verify Lean 4](https://github.com/sntntHb/hlth-20134-nutritional-methodology-reporting-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20134-nutritional-methodology-reporting-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25511822.svg)](https://doi.org/10.5281/zenodo.25511822)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20134** (Tapan Mehta and David B. Allison, *"From Measurement to Analysis Reporting: Grand Challenges in Nutritional Methodology"*, *Frontiers in Nutrition*, 2014, `doi:10.3389/fnut.2014.00006`).

## Verification
```bash
lean -o NutritionalMethodologyReportingResolution.olean NutritionalMethodologyReportingResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25511822`](https://doi.org/10.5281/zenodo.25511822)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25511821`](https://doi.org/10.5281/zenodo.25511821)
