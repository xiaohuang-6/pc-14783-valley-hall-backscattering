# PC-14783: Full-Wave 2D TE Backscattering Classification in Valley-Hall vs. Trivial W1 Waveguides

Reproducible partial solution to Physics Commons problem **[PC-14783](https://openrsi.foundation/openrsi-physics/#commons/p/PC-014783)** (*Which fabrication defects produce less backscattering in optical valley-Hall waveguides?*).

Full findings, defect classification table, methodology, mesh-convergence audit, caveats, legacy `solve.py` audit, and verified references are in [`proof.md`](proof.md). Development history, bugs caught during verification, and Revision 1 fixes are recorded in [`log.md`](log.md).

## Key Result

In a common 220 nm SOI effective-index 2D TE slab ($n_{\mathrm{eff}} = 2.83$, common lattice constant $a$), comparing three valley-Hall waveguides (`VH-zz-large`, `VH-zz-small`, `VH-bd-small`; honeycomb $r_1 = 0.25a, r_2 = 0.09a$; minimum inter-hole gap $0.07735a \approx 32.5\,\mathrm{nm}$ in `VH-zz-large` and $0.23735a \approx 99.7\,\mathrm{nm}$ in `VH-zz-small`/`VH-bd-small` at $a = 420\,\mathrm{nm}$) against a trivial `W1` waveguide (triangular $r = 0.30a$; minimum gap $0.400a \approx 168\,\mathrm{nm}$) strictly below the air light line at matched group index ($n_g = 4.38$ four-way; strictly single-mode $n_{\mathrm{open}} = 1$ three-way at $n_g = 3.58$):

- **No uniform continuous distributed fabrication disorder tested gives less backscattering in valley-Hall waveguides than in `W1`** (`7.90×` to `4,930×` higher $\langle R_{\mathrm{intra}} \rangle / L$ under zero-mean per-hole roughness, `3.95×` to `2,465×` per core hole; `7.00×` to `128.7×` under the stationary $m=0$-retained control in `Suite 9`). Dilute radius errors (`dilute_r_0.02_0.03`) are also worse (`2.93×` to `17.1×`).
- **Tapered longitudinal modulation (`Suite 8a`) spans `0.608×` to `23,107×`:** `VH-zz-large` beats `W1` at $\ell_x = 0.25a$ (`0.608×`), is comparable at $0.50a$ (`1.09×`), and rises to `2.71×` ($1.00a$), `596×` ($2.00a$), and `796×` ($4.00a$), while `VH-zz-small` and `VH-bd-small` stay `8.68×` to `23,107×` worse.
- **Localized single-defect wins are geometric/modal-overlap effects, not universal protection:** (1) plugging the *small* nearest hole (`17×–37×` lower $R$ in `VH-zz-small`, reversing on the $r_1$ sublattice at $n_g = 4.38$; `0.23×–0.44×` at $n_g = 3.58$ near `W1`'s Fano peak); (2) centerline specks (`552×–234,000×` lower in `VH-zz-large`, reversing to `17.4×–76.5×` **worse** at $x = 0.5a, y = L_y/2 + 0.30a$, while $x = 0.0a, y = +0.30a$ stays `< 1×`); (3) the narrow `VH-zz-large` $\delta r$ destructive-interference dip at $n_g = 4.38$ (`0.024×` at `+0.020a`); and (4) at $n_g = 3.58$, small nearest-hole $y$-shifts in `VH-zz-small` (`0.166×–0.638×` for `0.002a–0.020a`) and nearest-hole radius errors in `VH-bd-small` (`0.387×–0.981×` for $|\delta r| \le 0.020a$, `0.044×` at `+0.050a`).
- **Revision 1 sidewall-roughness correction:** Removing the angular mean prior to scaling by `np.std(dr_arr)` eliminated the inflated RMS at large $\ell_c$ and withdrew the prior `14×–95×` claim. Over $\ell_c: 0.03a \to 0.50a$ at $n_g = 4.38$, zero-mean `gauss_edge` drops `8.6×` in `W1`, shifts `0.78×` in `VH-zz-small`, and rises `4.68×` (`VH-zz-large`) and `3.61×` (`VH-bd-small`).

## Repository Contents

- `proof.md` — full write-up, classification table, validation, scope boundaries, legacy audit, references.
- `maxwell2d.py` — 2D TE ($H_z$) FDFD engine with $C^1$-analytical Farjadpour (2006) subpixel smoothing, Lopez Sancho et al. (1985) lead decimation, and exact Fisher–Lee (1981) RGF scattering-matrix solver.
- `run_study.py` — generates Suites 1–6 (requires `numpy`, `scipy`).
- `run_smooth_tapered.py` — generates Suite 8: tapered longitudinal modulation, off-center specks, and `VH-zz-large` $\delta r$ dip scan (requires `numpy`, `scipy`).
- `run_roughness_controls.py` — generates Suite 9: roughness profile audit, non-roughness regression check, and stationary ($m=0$-retained) controls (requires `numpy`, `scipy`).
- `data/suite1_operating_points.json.gz` … `data/suite9_roughness_controls.json.gz` — deterministic `gzip -9 -n` datasets with full per-realization samples and `data/MANIFEST.sha256`.
- `legacy/solve.py` — archived exploratory 1D PSD script audited in `data/suite7_legacy_solve_audit.json.gz`.
- `verify.py` / `verify.sh` — **pure Python 3 standard library** verifier (manifest SHA-256, hole-gap geometry, exact recomputation of all stats/slopes/Poisson/mesh checks, roughness non-degeneracy & Suite 9 profile audit, legacy PSD audit, independent 1D RGF unitarity/reciprocity test, zero-leak & zero-bytecode scan).
- `tests/test_tamper.py` — 13-case negative tamper-detection test suite.
- `check_output.txt` — captured stdout of `./verify.sh`.
- `log.md` — chronological development, debugging, and Revision 1 log.

## Reproducing the Verification

```bash
./verify.sh
PYTHONDONTWRITEBYTECODE=1 python3 -B tests/test_tamper.py
```

`verify.sh` requires only Python 3 (zero third-party packages) and produces byte-identical output across repeated runs.

## License

Code is licensed under the Apache License, Version 2.0 (`LICENSE`). Text, proofs, and datasets are licensed under CC BY 4.0.
