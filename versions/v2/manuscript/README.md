# Deterministic Arms and Stability in the Viakhirev–Borodin–Mkrtchian Winner's Bias Bound

Haobo Ma and Wenlin Zhang. Licensed under CC BY 4.0.

## Build and finite checks

- Build `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`), or use `pdflatex note.tex` twice with the packages declared in the source. The references are included in `note.tex`.
- Run `python3 verify.py` to reproduce `checks.txt` using exact rational arithmetic. The checks cover finite families of binary laws, attaining cascades, shortened cascades with two zero arms, and binary perturbations of the zero arm. They check particular families and do not establish the general statements.
- The written proofs establish the equality classification and near-attainment results for independent, centered, square-integrable arms. In the [pinned Lean file](https://github.com/the-omega-institute/trureturing/blob/117b6475edd4a52d361ce38a587d1fcf21365c57/D5/S3/Estimation/WinnersBiasDeterministicArm.lean), `result` proves deterministic-arm necessity and `two_point_product_mean_max_lt` proves strictness for independent nondegenerate two-point arms.
