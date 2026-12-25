# PC-14783: Full-Wave 2D TE Backscattering Classification in Valley-Hall vs. Trivial W1 Waveguides

Reproducible partial solution to Physics Commons problem **[PC-14783](https://openrsi.foundation/openrsi-physics/#commons/p/PC-014783)** (*Which fabrication defects produce less backscattering in optical valley-Hall waveguides?*).

Full findings, defect classification table, methodology, mesh-convergence audit, caveats, legacy `solve.py` audit, and verified references are in [`proof.md`](proof.md). Development history and bugs caught during verification are recorded in [`log.md`](log.md).

## Key Result

In a common 220 nm SOI effective-index 2D TE slab ($n_{\mathrm{eff}} = 2.83$, common lattice constant $a$), comparing three valley-Hall waveguides (`VH-zz-large`, `VH-zz-small`, `VH-bd-small`; honeycomb $r_1 = 0.25a, r_2 = 0.09a$) against a trivial `W1` waveguide (triangular $r = 0.30a$) strictly below the air light line at matched group index ($n_g = 4.38$ four-way; strictly single-mode $n_{\mathrm{open}} = 1$ three-way at $n_g = 3.58$):

- **No continuous distributed fabrication disorder tested gives less backscattering in valley-Hall waveguides than in `W1`** (`7.9×` to `23,100×` higher $\langle R_{\mathrm{intra}} \rangle / L$, and still `4×` to `11,500×` higher per hole).
- **Valley-Hall wins only on two localized geometric/modal-overlap cases:** (1) plugging the *small* nearest hole (`r_2 = 0.09a` vs. `0.30a`: `17×–37×` lower $R$ in `VH-zz-small`, vanishing on the large sublattice `r_1`), and (2) centerline specks ($r_s = 0.08a$ at $y = L_y/2$, `552×–234,000×` lower in `VH-zz-large`, reversing to `17×–77×` **worse** at $y = L_y/2 + 0.30a$).
- **Non-perturbative effects:** single plugged-hole Fano peaks reach $R = 0.9833$ (`W1`) and $R = 0.9993$ (`VH-zz-large`); perimeter roughness correlation length $\ell_c: 0.03a \to 0.50a$ *increases* backscattering `14×–95×`; and tapered longitudinal smooth modulation *increases* backscattering `5.6×` in `VH-zz-large` (near the glide crossing $k_x = 0.891\pi/a$) while dropping `23,200×` in `W1` at $n_g = 3.58$.

## Repository Contents

- `proof.md` — full write-up, classification table, validation, scope boundaries, legacy audit, references.
- `maxwell2d.py` — 2D TE ($H_z$) FDFD engine with $C^1$-analytical Farjadpour (2006) subpixel smoothing, Lopez Sancho et al. (1985) lead decimation, and exact Fisher–Lee (1981) RGF scattering-matrix solver.
- `run_study.py` — generates Suites 1–6 (requires `numpy`, `scipy`).
- `run_smooth_tapered.py` — generates Suite 8: tapered longitudinal modulation, off-center specks, and `VH-zz-large` $\delta r$ dip scan (requires `numpy`, `scipy`).
- `data/suite1_operating_points.json.gz` … `data/suite8_tapered_and_specks.json.gz` — deterministic `gzip -9 -n` datasets with full per-realization samples and `data/MANIFEST.sha256`.
- `legacy/solve.py` — archived exploratory 1D PSD script audited in `data/suite7_legacy_solve_audit.json.gz`.
- `verify.py` / `verify.sh` — **pure Python 3 standard library** verifier (manifest SHA-256, exact recomputation of all stats/slopes/Poisson/mesh checks, legacy PSD audit, independent 1D RGF unitarity/reciprocity test, zero-leak & zero-bytecode scan).
- `tests/test_tamper.py` — 8-case negative tamper-detection test suite.
- `check_output.txt` — captured stdout of `./verify.sh`.
- `log.md` — chronological development and debugging log.

## Reproducing the Verification

```bash
./verify.sh
PYTHONDONTWRITEBYTECODE=1 python3 -B tests/test_tamper.py
```

`verify.sh` requires only Python 3 (zero third-party packages) and produces byte-identical output across repeated runs.

## License

Code is licensed under the Apache License, Version 2.0 (`LICENSE`). Text, proofs, and datasets are licensed under CC BY 4.0.
