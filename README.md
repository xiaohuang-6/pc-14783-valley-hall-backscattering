# PC-14783: Full-Wave 2D TE Backscattering Classification in Valley-Hall vs. Trivial W1 Waveguides

Reproducible partial solution to Physics Commons problem **[PC-14783](https://openrsi.foundation/openrsi-physics/#commons/p/PC-014783)** (*Which fabrication defects produce less backscattering in optical valley-Hall waveguides?*).

Full findings, defect classification table, methodology, mesh/grid-offset convergence audit, caveats, legacy `solve.py` audit, and verified references are in [`proof.md`](proof.md). Development history, bugs caught during verification, and Revision 1–2 fixes are recorded in [`log.md`](log.md).

## Key Result

In a common 220 nm SOI effective-index 2D TE slab ($n_{\mathrm{eff}} = 2.83$, common lattice constant $a$), comparing three valley-Hall waveguides (`VH-zz-large`, `VH-zz-small`, `VH-bd-small`; honeycomb $r_1 = 0.25a, r_2 = 0.09a$; minimum inter-hole gap $0.07735a \approx 32.5\,\mathrm{nm}$ in `VH-zz-large` and $0.23735a \approx 99.7\,\mathrm{nm}$ in `VH-zz-small`/`VH-bd-small` at $a = 420\,\mathrm{nm}$) against a trivial `W1` waveguide (triangular $r = 0.30a$; minimum gap $0.400a \approx 168\,\mathrm{nm}$) strictly below the air light line at matched group index ($n_g = 4.38$ four-way; strictly single-mode $n_{\mathrm{open}} = 1$ three-way at $n_g = 3.58$) with **flux-normalized Bloch-mode S-matrix projection** (restoring defect-free $T_{mm} \ge 0.9999999985$, off-diagonal $|T_{mn}| \le 6.8\times 10^{-17}$, and $R_{mn} \le 5.5\times 10^{-17}$ across all 14 operating points):

- **No uniform continuous distributed fabrication disorder tested gives less backscattering in valley-Hall waveguides than in `W1`** (`4.48×` to `4,936×` higher $\langle R_{\mathrm{intra}} \rangle / L$ under zero-mean per-hole roughness, `2.24×` to `2,468×` per core hole; `6.55×` to `128.9×` under the stationary $m=0$-retained control in `Suite 9`). Dilute radius errors (`dilute_r_0.02_0.03`) are likewise higher in all three VH guides: `1.09×` (`VH-bd-small`, `29.6×` worse total $\ell_B^{-1}$ due to inter-mode leakage), `3.09×` (`VH-zz-large`), and `7.78×` (`VH-zz-small`).
- **Tapered longitudinal modulation (`Suite 8a`, $n = 256$ at $\ell_x = 0.25a, 0.50a$) spans `0.666×` to `23,107×` in $\langle R_{\mathrm{intra}} \rangle / L$:** at $\ell_x = 0.25a$, `VH-zz-large` gives `(1.569 ± 0.096)e-5` vs. `W1` `(2.356 ± 0.146)e-5` (`0.666×`, Welch $t = -4.50$, $p = 8.8\times 10^{-6}$, Mann–Whitney $p = 2.0\times 10^{-4}$; note finite-supercell total $\ell_B^{-1}$ is `8.0×` worse in `VH-zz-large` due to outer-wall leakage $1.72\times 10^{-4}/a$). At $\ell_x = 0.50a$, the two guides are statistically indistinguishable (`0.946×`, $t = -0.63$, $p = 0.53$), and `VH-zz-large` rises to `2.72×` ($1.00a$), `593×` ($2.00a$), and `799×` ($4.00a$).
- **Localized single-defect wins verified across mesh & grid offset are geometric/modal-overlap effects, not universal protection:** (1) plugging the *small* nearest hole at $n_g = 4.38$ (`17×` lower $R$ in `VH-zz-small`, `0.053×–0.073×` across $N_x = 14\text{–}32$ and offsets; `181×` lower direct $R_{\mathrm{intra}}$ in `VH-bd-small`, `0.0050×–0.0075×`, with `2.8%` inter-mode loss; reversing/equalizing on the $r_1$ sublattice at $n_g = 4.38$: `0.958×` in `VH-zz-small`, `0.285×` in `VH-bd-small`), and (2) centerline specks in `VH-zz-large` (`>1.1\times 10^4\times` lower `air_x05` across all tested grids/offsets, reversing to `17.1×–148.3×` worse for `air_x05_y030` and `36.0×–119.5×` worse for `hi_x05_y030`).
- **Revision 2 corrections:** (1) Projected all multi-mode S-matrices (`VH-zz-large` at $n_g \ge 4.38$, `VH-bd-small` at $n_g \ge 4.38$, and `plug_spectrum`) onto flux-normalized Bloch modes, eliminating the false mode mixing of the broadening-matrix eigenvectors; (2) **Withdrew** the small single-hole claims from Sections 2(c) (`VH-zz-large` $\delta r = +0.010a\text{–}+0.020a$ dip) and 2(d) (`n_g = 3.58` `VH-zz-small` $\delta y$ and `VH-bd-small` $\delta r$) after `Suite 10` proved they fluctuate across `1.0×` under $N_x = 14 \to 32$ and quarter-cell grid offsets; and (3) Expanded `Suite 8a` `W1`/`VH-zz-large` at $\ell_x = 0.25a, 0.50a$ from $n = 16$ to $n = 256$ realizations each with exact Welch $t$-tests.

## Repository Contents

- `proof.md` — full write-up, classification table, validation, mesh/grid-offset limits, caveats, legacy `solve.py` audit, references.
- `maxwell2d.py` — 2D TE ($H_z$) FDFD engine with $C^1$-analytical Farjadpour (2006) subpixel smoothing, Lopez Sancho et al. (1985) lead decimation, flux-normalized Bloch-mode projection (`bloch_modes_basis`), and exact Fisher–Lee (1981) RGF scattering-matrix solver (`rgf_smatrix_bloch`).
- `run_study.py` — generates Suites 1–6 (requires `numpy`, `scipy`).
- `run_smooth_tapered.py` — generates Suite 8: tapered longitudinal modulation ($n = 256$ for `W1`/`VH-zz-large` at $\ell_x = 0.25a, 0.50a$), off-center specks, and single-grid `VH-zz-large` $\delta r$ dip diagnostic (requires `numpy`, `scipy`).
- `run_roughness_controls.py` — generates Suite 9: roughness profile audit, non-roughness regression check, and stationary ($m=0$-retained) controls (requires `numpy`, `scipy`).
- `run_mesh_offset_audit.py` — generates Suite 10: mesh-refinement ($N_x = 14\text{–}32$) and grid-offset ($\Delta x/4$, $(\Delta x/4, \Delta y/4)$, $(\Delta x/2, \Delta y/2)$) audit of single defects and distributed ensembles (requires `numpy`, `scipy`).
- `data/suite1_operating_points.json.gz` … `data/suite10_mesh_offset_audit.json.gz` — deterministic `gzip -9 -n` datasets with full per-realization samples and `data/MANIFEST.sha256`.
- `legacy/solve.py` — archived exploratory 1D PSD script audited in `data/suite7_legacy_solve_audit.json.gz`.
- `verify.py` / `verify.sh` — **pure Python 3 standard library** verifier (manifest SHA-256, Bloch-mode unitarity & mode-resolved clean $R_{mn}, T_{mn}$, hole-gap geometry, exact recomputation of all stats/slopes/Poisson/Welch/mesh/offset checks, roughness non-degeneracy & Suite 9 profile audit, legacy PSD audit, independent 1D RGF unitarity/reciprocity test, zero-leak & zero-bytecode scan).
- `tests/test_tamper.py` — 15-case negative tamper-detection test suite.
- `check_output.txt` — captured stdout of `./verify.sh`.
- `log.md` — chronological development, debugging, and Revision 1–2 log.

## Reproducing the Verification

```bash
./verify.sh
PYTHONDONTWRITEBYTECODE=1 python3 -B tests/test_tamper.py
```

`verify.sh` requires only Python 3 (zero third-party packages) and produces byte-identical output across repeated runs.

## License

Code is licensed under the Apache License, Version 2.0 (`LICENSE`). Text, proofs, and datasets are licensed under CC BY 4.0.
