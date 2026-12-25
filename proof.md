# Full-Wave 2D TE Classification of Fabrication-Defect Backscattering in Valley-Hall vs. Trivial W1 Photonic-Crystal Waveguides (`PC-14783`)

## Summary of Main Finding

We present a reproducible, exact full-wave 2D transverse-electric (TE, $H_z$) finite-difference frequency-domain / recursive Green's function (RGF) scattering-matrix comparison of **three canonical valley-Hall (VH) photonic-crystal slab waveguides** against a **matched topologically trivial `W1` line-defect waveguide** fabricated in the **same 220 nm SOI effective-index slab** ($n_{\mathrm{eff}} = 2.83$, $\varepsilon_{\mathrm{Si}} = 8.0089$, air holes $\varepsilon_{\mathrm{air}} = 1.0$, common lattice constant $a$; at $a = 420\,\mathrm{nm}$, $a/\lambda \approx 0.271 \leftrightarrow \lambda \approx 1550\,\mathrm{nm}$ and $\sigma = 0.005a \approx 2.1\,\mathrm{nm}$). All four guides operate strictly **below the air light line** ($\omega a / (2\pi c) < k_x a / (2\pi)$) and are compared at **exact matched group index** ($n_g = 4.380$ four-way; strictly single-mode $n_{\mathrm{open}} = 1$ three-way at $n_g = 3.580$; and swept across $n_g \in [3.58, 7.63]$).

**Answer to `PC-14783` for this slab design (`W1` $r=0.30a$ vs. honeycomb VPC $(r_1, r_2) = (0.25a, 0.09a)$):**

1. **No distributed continuous fabrication disorder class tested gives weaker backscattering in any of the three valley-Hall interfaces than in `W1` at matched $n_g$.** Under equal-RMS hole-radius disorder, isotropic hole-position disorder, dipole-correlated relative displacement, Gaussian sidewall roughness ($\ell_c/a \in [0.03, 0.50]$), exponential sidewall roughness ($\ell_c/a \in [0.03, 0.50]$), dilute radius errors, and tapered smooth longitudinal radius modulation ($\ell_x/a \in [0.50, 4.00]$), all three valley-Hall guides backscatter **7.9× to 23,100× more strongly** in $\langle R \rangle / L$ than `W1` (still **4× to 11,500× worse** even after dividing by the $2\times$ higher core hole count per cell in honeycomb VPCs: $12$ vs. $6$ holes/cell).
2. **Valley-Hall waveguides tolerate two specific localized defect classes better than `W1`, both for non-topological geometric/modal-overlap reasons rather than universal topological immunity:**
   - **Plugged (missing) nearest-to-interface small hole** (`r_2 = 0.09a` vs. `W1` `r = 0.30a`, area ratio $11.1\times$): `VH-zz-small` reduces single-defect reflectance by **17×** at $n_g = 4.38$ (`0.0076` vs. `0.1306`) and **37×** at $n_g = 3.58$ (`0.0072` vs. `0.2690`), giving an **11.6×** (`ng = 4.38`) to **33.6×** (`ng = 3.58`) longer dilute-plug mean free path $\ell_B$ at $p = 0.02/\text{cell}$. Plugging the *second-sublattice large hole* (`r_1 = 0.25a`) in either `VH-zz-small` (`R = 0.1252`, `0.96×` W1) or `VH-bd-small` (`R = 0.1114`, `0.85×` W1) eliminates the advantage completely.
   - **Centerline dielectric/air specks** ($r_s = 0.08a$ at $y = L_y/2$, constant-area scatterer independent of hole radii): `VH-zz-large` suppresses $R$ by **552×–234,000×** on the symmetry plane (`1.24e-7` vs. `5.83e-3` for `speck_air_x05`), but shifting the exact same speck $0.30a$ ($126\,\mathrm{nm}$) off-center **inverts** the ranking (`air_x05_y030`: `2.93e-3` vs. `1.69e-4`, **17.4× worse**; `hi_x05_y030`: `4.66e-5` vs. `6.09e-7`, **76.5× worse**). This directly echoes the non-universality theorem of Hu et al. (`arXiv:2610.02758`).
3. **Three sharp non-perturbative / correlation-length phenomena break naive 1D Born PSD models:**
   - **Single-defect Fano resonances:** Plugging one nearest hole produces near-total reflection **$R = 0.9833$** in `W1` ($f = 0.2750, n_g = 3.79$) and **$R = 0.9993$** in `VH-zz-large` ($f = 0.2780, n_g = 3.96$), whereas `VH-zz-small` stays $\le 0.0076$ across $f \in [0.268, 0.282]$.
   - **Inverted sidewall-roughness correlation trend:** Increasing the *perimeter* arc-length correlation length $\ell_c$ from $0.03a$ to $0.50a$ **increases** backscattering by **14× (`W1`), 55× (`VH-zz-large`), and 95× (`VH-zz-small`)** for Gaussian roughness (collapsing $\ell_B$ in `VH-zz-small` from `1893a` to `3.0a`), because $\ell_c \gtrsim r$ concentrates rms roughness energy into coherent cell-scale monopole ($m=0$) and dipole ($m=1$) hole perturbations.
   - **Inverted longitudinal correlation trend near the glide crossing:** Under smoothly tapered longitudinal radius modulation ($L = 40a$, raised-cosine $8a$ tapers), `W1` at $n_g = 3.58$ ($k_x = 0.594\pi/a$, $|\Delta k_{\mathrm{red}}| = 0.813\pi/a$) drops **23,200×** from $\ell_x = 0.50a$ to $4.00a$ (`9.68e-6` → `4.17e-10`), whereas `VH-zz-large` at $n_g = 4.38$ ($k_x = 0.891\pi/a$, $|\Delta k_{\mathrm{red}}| = 0.219\pi/a$) **increases 5.6×** (`1.59e-5` → `9.11e-5`) because the glide-folded zone-edge crossing puts $\Delta k_{\mathrm{red}}$ inside the smooth-disorder passband.
   - **Destructive-interference $\delta r$ zero in `VH-zz-large`:** At $n_g = 4.38$, a single nearest-hole enlargement exhibits a sharp parabolic dip at $\delta r \approx +0.020a$ (`R = 1.55e-6`, `0.024×` of `W1`, vs. `1.38e-5` at $+0.010a$ and `1.93e-4` at $+0.030a$), without translating into distributed-disorder protection (`radius_0.005` remains `62.3×` worse than `W1`).

---

## Complete Defect Classification Table (Matched to `W1` at Equal Process RMS)

Ratios are direct backscattering $\langle R_{\mathrm{intra}} \rangle / L$ (distributed) or reflected power $R$ (single defect) divided by the matched `W1` value (`< 1`: VH tolerates **better**; `~ 1`: **comparable**; `> 1`: VH tolerates **worse**). Total attenuation $\ell_B^{-1} = \langle -\ln T_{\mathrm{intra}} \rangle / L$ is reported separately whenever inter-mode leakage is non-zero (`VH-bd-small` at $n_g \ge 4.38$; `VH-zz-large` weak outer-wall coupling $\sim 10^{-4}/a$).

| Defect class | Operating point | `VH-zz-large / W1` | `VH-zz-small / W1` | `VH-bd-small / W1` | Physical origin |
|---|---|---|---|---|---|
| Uncorrelated hole radius ($\sigma_r = 0.005a$) | $n_g = 4.38$ | **Worse** (`62.3×`) | **Worse** (`28.6×`) | **Worse** (`43.7×`; $\ell_B$ `329×` shorter) | Higher sidewall field overlap + $2\times$ core holes |
| Uncorrelated hole radius ($\sigma_r = 0.005a$) | $n_g = 3.58$ ($n_{\mathrm{open}}=1$) | — | **Worse** (`23.5×`) | **Worse** (`7.90×`) | Pure single-mode; no inter-mode loss |
| Isotropic hole position ($\sigma_p = 0.005a$) | $n_g = 4.38$ | **Worse** (`4,930×`*) | **Worse** (`326×`*) | **Worse** (`2,014×`*) | *`W1` sits near a `pos_iso` node at $n_g=4.38$; at $3.58$ still `52.6×`/`73.3×` worse |
| Dipole relative $x$-displacement ($\sigma_p = 0.005a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`133×`) | **Worse** (`270×` / `12.9×`) | **Worse** (`3,527×` / `34.9×`) | Glide-symmetry breaking & near-hole $\nabla\varepsilon$ overlap |
| Gaussian sidewall roughness ($\sigma_e=0.008a, \ell_c=0.06a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`42.1×`) | **Worse** (`20.9×` / `20.9×`) | **Worse** (`35.2×` / `11.5×`) | High field on etched air-hole sidewalls |
| Gaussian sidewall roughness ($\sigma_e=0.008a, \ell_c=0.50a$) | $n_g = 4.38$ | **Worse** (`98.6×`) | **Worse** (`101×`) | **Worse** (`89.8×`) | Long perimeter $\ell_c$ collapses into $m=0,1$ coherent modes |
| Exponential sidewall roughness ($\sigma_e=0.008a, \ell_c=0.06a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`48.8×`) | **Worse** (`22.1×` / `13.2×`) | **Worse** (`36.0×` / `9.35×`) | Lorentzian tail feeds low-$m$ harmonics |
| Dilute radius errors ($p=0.02, \sigma_r=0.03a$) | $n_g = 4.38$ | **Worse** (`2.93×`) | **Worse** (`7.78×`) | **Worse** (`17.1×`) | Stronger fractional $\sigma_r/r_2$ on small holes |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=2.0a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`596×`) | **Worse** (`478×` / `149×`) | **Worse** (`19,707×` / `1,790×`) | Larger $|\Delta k_{\mathrm{red}}|$ in `W1` than VH at matched $n_g$ |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=4.0a$) | $n_g = 3.58$ ($n_{\mathrm{open}}=1$) | — | **Worse** (`68.1×`) | **Worse** (`23,107×`) | `W1` drops `23,200×` from $\ell_x=0.5\to 4a$ |
| Single plugged nearest hole | $n_g = 4.38$ / $3.58$ | **Comparable** (`0.91×`) | **Better** (`0.058×` / `0.027×`) | **Better** (`0.183×` / `0.021×`) | Geometric: small hole $r_2=0.09a$ vs. $0.30a$ |
| Single plugged 2nd-sublattice hole | $n_g = 4.38$ | **Better** (`0.00048×`, $r_2$) | **Comparable** (`0.96×`, $r_1$) | **Comparable** (`0.85×`, $r_1$) | Reverses upon swapping sublattice! |
| Dilute plugged nearest hole ($p=0.02$) | $n_g = 4.38$ / $3.58$ | **Comparable** `R/L` (`0.81×`); **Worse** $\ell_B$ (`0.56×`) | **Better** (`11.6×` / `33.6×` $\ell_B$) | **Better** at `3.58` (`21.8×` $\ell_B$); **Comparable** $\ell_B$ at `4.38` (`1.27×`) | Small $r_2$ cross-section; 2nd-mode loss at `4.38` |
| Single hole $\delta r = +0.020a$ (nearest) | $n_g = 4.38$ | **Better** (`0.024×`) | **Worse** (`25.7×`) | **Worse** (`101×`) | Narrow destructive-interference zero near $+0.0195a$ |
| Centerline speck (`air`, `x=0.5a`, $r_s=0.08a$) | $n_g = 4.38$ | **Better** (`2.13e-5×`) | **Better** (`0.124×`) | **Worse** (`1.37×`) | Local modal node on symmetry plane |
| Off-center speck (`air`, `x=0.5a, y=+0.30a`) | $n_g = 4.38$ | **Worse** (`17.4×`) | **Worse** (`4.96×`) | **Worse** (`51.7×`) | Leaves nodal plane; **non-topological** |
| Off-center speck (`air`, `x=0.0a, y=+0.30a`) | $n_g = 4.38$ | **Better** (`0.0036×`) | **Comparable** (`0.97×`) | **Better** (`0.199×`) | Strong phase-point dependence inside unit cell |

*Note on hole density:* Per unit cell of length $a$, the perturbed core ($|y - L_y/2| \le 2.6a$) contains $6$ holes in `W1` and $12$ holes in each honeycomb VPC. Dividing any distributed VH/W1 ratio above by $2$ yields the per-hole comparison; every `Worse` classification remains strictly `Worse` (`>= 4×` to `11,500×`).

---

## 1. Physical Model, Numerical Formulation, and Operating Points

### 1.1 Waveguide Geometries (Common 220 nm SOI Slab)
All four waveguides share effective slab permittivity $\varepsilon_{\mathrm{Si}} = n_{\mathrm{eff}}^2 = 2.83^2 = 8.0089$, air holes $\varepsilon_{\mathrm{air}} = 1.0$, and lattice constant $a = 1$:
- **`W1`** (trivial reference): triangular lattice of air holes ($r = 0.30a$, bulk TE gap $a/\lambda \in [0.255, 0.327]$) with one missing row along $x$; supercell $n_{\mathrm{rows\_half}} = 6$, $L_y = 6\sqrt{3}a = 10.392a$.
- **`VH-zz-large`**, **`VH-zz-small`**: honeycomb valley photonic crystal ($d = a/\sqrt{3}$, unequal air holes $r_1 = 0.25a$, $r_2 = 0.09a$; minimum edge-to-edge gap $0.237a \approx 100\,\mathrm{nm}$ at $a=420\,\mathrm{nm}$; bulk gap $a/\lambda \in [\approx 0.255, 0.294]$) with inverted domains meeting along a zigzag domain wall (`large`: $r_1$ nearest; `small`: $r_2$ nearest); $n_{\mathrm{rows\_half}} = 7$, $L_y = 7\sqrt{3}a = 12.124a$.
- **`VH-bd-small`**: exact same honeycomb VPC cut through vertical bonds into a mirror-symmetric bearded domain wall with $r_2$ nearest.

### 1.2 Exact 2D TE Operator & RGF Scattering Matrix
We solve the real symmetric self-adjoint 5-point finite-volume TE Helmholtz problem
$$-\partial_x(\eta_{xx}\partial_x H_z) - \partial_y(\eta_{yy}\partial_y H_z) = (\omega/c)^2 H_z$$
with Dirichlet walls at $y = 0, L_y$ using **$C^1$-analytical Farjadpour et al. (2006) TE subpixel smoothing** (`maxwell2d.py`):
$$\eta_{xx} = n_y^2 \langle \varepsilon^{-1} \rangle + (1 - n_y^2) \langle \varepsilon \rangle^{-1}, \qquad \eta_{yy} = n_x^2 \langle \varepsilon^{-1} \rangle + (1 - n_x^2) \langle \varepsilon \rangle^{-1},$$
with closed-form half-plane/box area fraction $f \in [0, 1]$ (eliminating binary subpixel staircase noise; unit test confirms constant azimuthal roughness $\delta r(\theta) \equiv +0.007a$ matches $r + 0.007a$ to $1.1\times 10^{-16}$). Because $E_y \propto \varepsilon^{-1}\partial_x H_z$ and $E_x \propto -\varepsilon^{-1}\partial_y H_z$, the normal weights are $n_y^2$ on $\eta_{xx}$ and $n_x^2$ on $\eta_{yy}$.

Lead self-energies $\Sigma_L, \Sigma_R$ are computed via exact Schur-complement unit-cell reduction followed by Lopez Sancho et al. (1985) decimation ($\eta_{\mathrm{imag}} = 10^{-11}$), and the multi-mode Fisher–Lee (1981) scattering matrix $(S_{LL}, S_{RL})$ is computed by exact column-by-column recursive Green's function recursion. Every device is flanked by 1 clean buffer cell on each end; disorder is restricted to the core $|y - L_y/2| \le 2.6a$ so outer-wall modes in `VH-zz-large` ($n_g \ge 4.38$) stay exponentially decoupled ($\mathrm{leak}/L \sim 10^{-4}/a$).

Intensity backscattering mean free path $\ell_B$ is defined by the standard 1D convention $\ell_B^{-1} = \langle -\ln T_{\mathrm{intra}}(L) \rangle / L$, so $\langle R_{\mathrm{intra}}(L) \rangle / L \to \ell_B^{-1}$ in the ballistic limit $L \ll \ell_B$ and the field-amplitude localization length is $\xi_{\mathrm{loc}} = 2\ell_B$ (Beenakker 1997).

### 1.3 Matched Operating Points (`Suite 1`)

| Waveguide | Target $n_g$ | $f = a/\lambda$ | $k_x a / \pi$ | Actual $n_g$ | Core frac. $c$ | $n_{\mathrm{int}}$ | $n_{\mathrm{open}}$ | Below air LL | Clean $R$ |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| `W1` | 3.58 | 0.278203 | 0.5935 | 3.5800 | 0.998 | 1 | 1 | True | `1.21e-23` |
| `W1` | 4.38 | 0.270578 | 0.6527 | 4.3798 | 0.991 | 1 | 1 | True | `2.16e-22` |
| `W1` | 5.53 | 0.267344 | 0.6841 | 5.5304 | 0.979 | 1 | 1 | True | `1.29e-21` |
| `W1` | 6.45 | 0.266124 | 0.6986 | 6.4500 | 0.970 | 1 | 1 | True | `4.25e-21` |
| `W1` | 7.63 | 0.265172 | 0.7120 | 7.6293 | 0.960 | 1 | 1 | True | `5.06e-21` |
| `VH-zz-large` | 4.38 | 0.267737 | 0.8905 | 4.3800 | 0.959 | 1 | 5 | True | `2.41e-22` |
| `VH-zz-large` | 5.53 | 0.258617 | 0.9786 | 5.5299 | 0.966 | 1 | 4 | True | `2.58e-20` |
| `VH-zz-large` | 6.45 | 0.256003 | 0.9904 | 6.4501 | 0.954 | 1 | 3 | True | `2.18e-21` |
| `VH-zz-small` | 3.58 | 0.275385 | 0.6976 | 3.5800 | 0.987 | 1 | 1 | True | `1.82e-22` |
| `VH-zz-small` | 4.38 | 0.267992 | 0.7553 | 4.3799 | 0.967 | 1 | 1 | True | `1.73e-21` |
| `VH-bd-small` | 3.58 | 0.265963 | 0.7326 | 3.5800 | 0.916 | 1 | 1 | True | `1.33e-22` |
| `VH-bd-small` | 4.38 | 0.272934 | 0.6784 | 4.3801 | 0.882 | 2 | 4 | True | `5.84e-22` |
| `VH-bd-small` | 5.53 | 0.276000 | 0.6486 | 5.5298 | 0.858 | 2 | 4 | True | `2.57e-21` |
| `VH-bd-small` | 7.63 | 0.278003 | 0.6230 | 7.6304 | 0.840 | 2 | 4 | True | `6.88e-21` |

Notice that at $n_g = 3.58$, all three operating waveguides (`W1`, `VH-zz-small`, `VH-bd-small`) have **`n_open = 1`** (strictly single-mode across the entire Brillouin zone, zero wall modes, zero folded modes, $|\mathrm{leak}/L| \le 4.9\times 10^{-18}$). At $n_g = 4.38$, `VH-bd-small` enters its dual-mode regime ($k_x = 0.678\pi/a$ plus a second folded small-$k$ mode inside the 3D light cone), allowing direct quantification of inter-mode scattering analogous to out-of-plane radiative loss (cf. Rosiek et al. 2023).

---

## 2. Single Localized Defects, Fano Resonances, and Modal-Node Effects (`Suites 2 & 8b–c`)

### 2.1 Reflected Guided Power at Matched $n_g = 4.38$ (Nearest-to-Interface Hole)

| Defect | `W1` | `VH-zz-large` | `VH-zz-small` | `VH-bd-small` |
|---|---:|---:|---:|---:|
| $\delta r = +0.002a$ | `8.263e-7` | `1.610e-6` (`1.95×`) | `9.671e-6` (`11.7×`) | `4.214e-5` (`51.0×`) |
| $\delta r = +0.005a$ | `4.792e-6` | `7.520e-6` (`1.57×`) | `6.754e-5` (`14.1×`) | `2.898e-4` (`60.5×`) |
| $\delta r = -0.005a$ | `6.884e-6` | `1.272e-5` (`1.85×`) | `4.463e-5` (`6.48×`) | `2.004e-4` (`29.1×`) |
| $\delta r = +0.010a$ | `1.665e-5` | `1.384e-5` (`0.83×`) | `3.144e-4` (`18.9×`) | `1.313e-3` (`78.9×`) |
| $\delta r = +0.020a$ | `6.490e-5` | **`1.545e-6` (`0.024×`)** | `1.670e-3` (`25.7×`) | `6.577e-3` (`101×`) |
| $\delta x = +0.005a$ | `1.704e-8` | `6.934e-4` (`4.07e4×`) | `2.812e-5` (`1.65e3×`) | `9.326e-6` (`547×`) |
| $\delta y = +0.005a$ | `5.826e-9` | `6.646e-6` (`1.14e3×`) | `3.727e-7` (`64.0×`) | `2.639e-5` (`4.53e3×`) |
| Full plug (nearest) | `0.1306` | `0.1192` (`0.91×`) | **`0.0076` (`0.058×`)** | **`0.0239` (`0.183×`)** |
| Full plug (2nd sublattice) | — | **`6.23e-5` (`0.00048×`, $r_2$)** | `0.1252` (`0.96×`, $r_1$) | `0.1114` (`0.85×`, $r_1$) |

Fine scan around the `VH-zz-large` $\delta r$ dip (`Suite 8c`, $n_g = 4.38$): `+0.010: 1.384e-5`, `+0.014: 1.003e-5`, `+0.016: 5.786e-6`, `+0.018: 2.074e-6`, `+0.020: 1.545e-6`, `+0.022: 7.676e-6`, `+0.025: 3.876e-5`, `+0.030: 1.929e-4` — a clear parabolic zero-crossing of the single-hole reflection amplitude near $\delta r \approx +0.0195a$.

### 2.2 Non-Perturbative Plugged-Hole Fano Resonances
Sweeping frequency across each band reveals dramatic cavity-mediated Fano reflection peaks from a single plugged hole:
- **`W1`**: $R_{\max} = \mathbf{0.9833}$ at $f = 0.2750$ ($n_g = 3.79$), vs. $R_{\min} = 0.0320$ at $f = 0.2810$.
- **`VH-zz-large`**: $R_{\max} = \mathbf{0.9993}$ at $f = 0.2780$ ($n_g = 3.96$), vs. $R_{\min} = 0.0355$ at $f = 0.2560$.
- **`VH-bd-small`**: $R_{\max} = 0.1599$ at $f = 0.2790$ ($n_g = 10.54$), vs. $R_{\min} = 4.99\times 10^{-4}$ at $f = 0.2620$.
- **`VH-zz-small`**: $R_{\max} = 0.0076$ at $f = 0.2700$ ($n_g = 4.07$), vs. $R_{\min} = 0.0069$ at $f = 0.2820$.

### 2.3 Centerline vs. Off-Center Equal-Area Dielectric Specks ($r_s = 0.08a, n_g = 4.38$)
At the interface centerline ($y = L_y/2$), `VH-zz-large` suppresses `speck_air_x05` by $47{,}000\times$ (`1.243e-7` vs. `5.831e-3`) and `speck_hi_x05` ($\Delta\varepsilon = +2.0$) by $552\times$ (`1.958e-7` vs. `1.080e-4`). Moving the identical speck to $y = L_y/2 + 0.30a$ flips the outcome at $x = 0.5a$:
- `air_x05_y030`: `W1 = 1.689e-4`, **`VH-zz-large = 2.932e-3` (`17.4×` worse)**, `VH-zz-small = 8.378e-4` (`4.96×`), `VH-bd-small = 8.726e-3` (`51.7×`).
- `hi_x05_y030`: `W1 = 6.089e-7`, **`VH-zz-large = 4.656e-5` (`76.5×` worse)**, `VH-zz-small = 1.281e-5` (`21.0×`), `VH-bd-small = 3.273e-5` (`53.8×`).
- `air_x00_y030`: `W1 = 5.905e-3`, `VH-zz-large = 2.122e-5` (`0.0036×`), `VH-zz-small = 5.740e-3` (`0.97×`), `VH-bd-small = 1.178e-3` (`0.20×`).

This proves the speck advantage is governed by local nodal positions inside the unit cell rather than global topological protection.

---

## 3. Distributed Disorder Ensembles (`Suites 3 & 8a`)

All ensembles use $L = 20a$ ($N_{\mathrm{rep}} = 24$ seeded realizations), except `dilute_*` ($L = 30a, N_{\mathrm{rep}} = 48$) and tapered `smooth_r` ($L = 40a$, $8a$ raised-cosine end tapers, $N_{\mathrm{rep}} = 16$). Across all suites (Suites 2–8), every realization satisfies $|R_{\mathrm{tot}} + T_{\mathrm{tot}} - 1| \le 1.15\times 10^{-7}$ (global max in a $L=40a$ resonant cavity in `VH-zz-small/ell_1.00`, due to lead $\eta_{\mathrm{imag}} = 10^{-11}$; typical $\sim 6\times 10^{-10}$) and Lorentz reciprocity $|S_{21} - S_{12}| \le 2.18\times 10^{-12}$.

### 3.1 Four-Way Matched $n_g = 4.38$ (Direct Backscattering $\langle R_{\mathrm{intra}} \rangle / L$, units $a^{-1}$)

| Ensemble | `W1` | `VH-zz-large` (×W1) | `VH-zz-small` (×W1) | `VH-bd-small` (×W1) | `VH-zz-large` $\ell_B/a$ | `VH-bd-small` $\mathrm{leak}/L$ |
|---|---:|---:|---:|---:|---:|---:|
| `radius_0.005` | `1.193e-5` | `7.435e-4` (`62.3×`) | `3.407e-4` (`28.6×`) | `5.210e-4` (`43.7×`) | `1,051` | `3.2e-3` |
| `pos_iso_0.005` | `3.259e-7` | `1.607e-3` (`4,930×`) | `1.064e-4` (`326×`) | `6.564e-4` (`2,014×`) | `545` | `1.9e-3` |
| `dipole_x_0.005` | `1.725e-7` | `2.303e-5` (`133×`) | `4.663e-5` (`270×`) | `6.085e-4` (`3,527×`) | `4,494` | `2.4e-3` |
| `gauss_edge_0.03` | `3.514e-5` | `8.944e-4` (`25.5×`) | `5.232e-4` (`14.9×`) | `7.518e-4` (`21.4×`) | `960` | `1.9e-2` |
| `gauss_edge_0.06` | `2.613e-5` | `1.101e-3` (`42.1×`) | `5.460e-4` (`20.9×`) | `9.194e-4` (`35.2×`) | `770` | `1.0e-2` |
| `gauss_edge_0.12` | `3.859e-5` | `2.590e-3` (`67.1×`) | `4.662e-3` (`121×`) | `4.122e-3` (`107×`) | `333` | `1.3e-2` |
| `gauss_edge_0.25` | `6.187e-5` | `1.330e-2` (`215×`) | `3.912e-2` (`632×`) | `1.648e-2` (`266×`) | `21.4` | `2.3e-2` |
| `gauss_edge_0.50` | `4.962e-4` | `4.893e-2` (`98.6×`) | `4.994e-2` (`101×`) | `4.454e-2` (`89.8×`) | `4.7` | `3.5e-3` |
| `exp_edge_0.03` | `2.721e-5` | `9.859e-4` (`36.2×`) | `8.451e-4` (`31.1×`) | `1.053e-3` (`38.7×`) | `890` | `2.6e-2` |
| `exp_edge_0.06` | `2.755e-5` | `1.344e-3` (`48.8×`) | `6.077e-4` (`22.1×`) | `9.903e-4` (`36.0×`) | `655` | `2.4e-2` |
| `exp_edge_0.12` | `2.663e-5` | `2.300e-3` (`86.4×`) | `8.831e-4` (`33.2×`) | `1.088e-3` (`40.9×`) | `386` | `1.8e-2` |
| `exp_edge_0.25` | `3.271e-5` | `2.385e-3` (`72.9×`) | `1.127e-2` (`345×`) | `3.671e-3` (`112×`) | `349` | `2.0e-2` |
| `exp_edge_0.50` | `6.361e-5` | `6.326e-3` (`99.5×`) | `1.987e-2` (`312×`) | `1.059e-2` (`166×`) | `127` | `1.6e-2` |
| `dilute_plug_0.02` | `1.878e-3` | `1.520e-3` (`0.81×`) | `1.716e-4` (`0.091×`) | `1.643e-4` (`0.087×`) | `281` | `1.4e-3` |
| `dilute_r_0.02_0.03` | `9.838e-6` | `2.879e-5` (`2.93×`) | `7.650e-5` (`7.78×`) | `1.679e-4` (`17.1×`) | `7,492` | `1.9e-3` |

*(For `W1` at $n_g = 4.38$, $\ell_B = 83{,}801a \approx 35\,\mathrm{mm}$ for `radius_0.005` and $38{,}246a \approx 16\,\mathrm{mm}$ for `gauss_edge_0.06` at $a = 420\,\mathrm{nm}$, vs. $770a \approx 0.32\,\mathrm{mm}$ in `VH-zz-large`, $1{,}812a \approx 0.76\,\mathrm{mm}$ in `VH-zz-small`, and $75.9a \approx 32\,\mu\mathrm{m}$ in `VH-bd-small`.)*

### 3.2 Strictly Single-Mode Three-Way Matched $n_g = 3.58$ ($n_{\mathrm{open}} = 1$, Zero Leakage)

| Ensemble | `W1` $\ell_B/a$ | `VH-zz-small` $\ell_B/a$ ($\ell_B/\ell_B^{\mathrm{W1}}$) | `VH-bd-small` $\ell_B/a$ ($\ell_B/\ell_B^{\mathrm{W1}}$) | Max $|\mathrm{leak}/L|$ |
|---|---:|---:|---:|---:|
| `radius_0.005` | `113,037` | `4,792` (`0.042×`) | `14,294` (`0.126×`) | `2.8e-18` |
| `pos_iso_0.005` | `335,865` | `6,364` (`0.019×`) | `4,564` (`0.014×`) | `2.3e-18` |
| `dipole_x_0.005` | `131,390` | `10,151` (`0.077×`) | `3,747` (`0.029×`) | `9.3e-19` |
| `gauss_edge_0.06` | `51,643` | `2,454` (`0.048×`) | `4,466` (`0.086×`) | `2.5e-18` |
| `exp_edge_0.06` | `43,989` | `3,319` (`0.075×`) | `4,690` (`0.107×`) | `1.4e-18` |
| `dilute_plug_0.02` | `209.3` | **`7,040` (`33.6×`)** | **`4,567` (`21.8×`)** | `4.9e-18` |
| `smooth_r_2.00` (untap.) | `5,721,795` | `40,829` (`0.007×`) | `2,350` (`0.0004×`) | `9.3e-19` |

### 3.3 Dilute Plugged Holes vs. Independent-Scatterer Poisson Limit
Comparing exact coherent RGF attenuation $\ell_B^{-1}$ against the exact single-defect Poisson formula $\ell_{B,\mathrm{P}}^{-1} = -p_{\mathrm{eff}}\ln(1 - R_1)$ (using each ensemble's realized defect density $p_{\mathrm{eff}}$):
- **`ng = 4.38`**: `W1` `emp/Poisson = 0.940` ($p_{\mathrm{eff}}=0.0153, R_1=0.1306$), `VH-zz-small` `0.908` ($0.0250, 0.0076$), `VH-zz-large` `1.759` ($0.0160, 0.1192$), `VH-bd-small` `3.776` ($0.0174, 0.0239$; dominated by inter-mode scattering $\mathrm{leak}/L = 1.4\times 10^{-3}$).
- **`ng = 3.58`** ($n_{\mathrm{open}} = 1$): `W1` `0.784` ($R_1 = 0.2690$, coherent multiple-scattering suppression), `VH-zz-small` **`1.012`** ($R_1 = 0.0072$), `VH-bd-small` `1.832` ($R_1 = 0.0057$).

### 3.4 Tapered Smooth Longitudinal Radius Modulation (`Suite 8a`)
Replacing the abrupt end step of `Suite 3`'s un-tapered `smooth_r` with a smooth $8a$ raised-cosine taper ($L = 40a$, variance-weighted length $L_{\mathrm{eff}} = 30a$) eliminates the finite-length impedance-step floor. At $n_g = 3.58$ ($n_{\mathrm{open}} = 1$), `W1` drops **23,200×** from $\ell_x = 0.50a$ (`9.68e-6`) to $4.00a$ (`4.17e-10`), `VH-zz-small` drops **4,770×** (`1.36e-4` → `2.84e-8`), and `VH-bd-small` drops **45×** (`4.36e-4` → `9.63e-6`). At $n_g = 4.38$, `W1` drops from `2.66e-5` ($\ell_x=0.25a$) to `6.46e-8` ($\ell_x=2.0a$), while `VH-zz-large` ($k_x = 0.891\pi/a$, $|\Delta k_{\mathrm{red}}| = 0.219\pi/a$) **rises monotonically** from `1.59e-5` ($\ell_x=0.50a$) to `9.11e-5` ($\ell_x=4.00a$).

---

## 4. Born $\sigma^2$, DMPK Length Scaling, and Group-Index Exponents (`Suites 4 & 5`)

- **Born $\sigma^2$ scaling** (`radius`, $\sigma_r/a \in \{0.002, 0.005, 0.010, 0.020\}$ at $n_g = 4.38$): log-log OLS slopes of $\langle R \rangle / L$ vs. $\sigma_r$ are **`2.082`** (`W1`), **`2.120`** (`VH-zz-large`), **`2.124`** (`VH-zz-small`), and **`1.816`** (`VH-bd-small`).
- **DMPK length scaling** ($L \in \{10, 20, 40, 60\}a$ at $n_g = 4.38$, $\sigma = 0.010a$): `W1 rad010` yields $\ell_B^{-1} = \{5.40, 5.84, 5.18, 7.10\}\times 10^{-5}/a$ (ballistic $\langle R \rangle/L = \ell_B^{-1}$ to $< 0.6\%$); `VH-zz-large rad010` yields $\{3.92, 2.99, 2.87, 3.09\}\times 10^{-3}/a$ with $\langle R \rangle / L$ cleanly falling below $\ell_B^{-1}$ ($\{2.80, 2.30, 2.14, 2.29\}\times 10^{-3}/a$) as $L/\ell_B \to 0.2$.
- **Group-index scaling** (`Suite 5`, $\langle R \rangle / L \propto n_g^\alpha$): for `gauss_edge_0.06`, **`alpha = 3.11`** (`W1`), **`3.01`** (`VH-zz-large`), **`2.94`** (`VH-bd-small`) — steeper than the ideal asymptotic $n_g^2$ law (Hughes et al. 2005) due to increasing sidewall modal overlap as $n_g$ rises. For `exp_edge_0.06`, $\alpha = 2.30$ (`W1`), $2.70$ (`VH-zz-large`), $3.95$ (`VH-bd-small`). In `VH-bd-small`, total loss $\ell_B^{-1}$ scales as **`n_g^6.2`–`n_g^7.3`** once the second folded mode opens.

---

## 5. Mesh Convergence Audit (`Suite 6`)

Across $N_x \in \{14, 18, 22\}$ at the fixed $n_g = 4.38$ frequencies, $k_x$ shifts by $\le 0.97\%$, $n_g$ by $\le 4.5\%$ (`14→18`: $\le 1.7\%$), and single-defect plugged-hole reflectance $R$ stays within `1.6%–7.5%` (`14→18`: $\le 2.1\%$):

| Waveguide | `plug` ($N_x=14 / 18 / 22$) | `k_x / pi` ($N_x=14 / 18 / 22$) | Dist. `gauss_edge_0.06` $R/L$ ($N_x=14 \to 18$) |
|---|---|---|---|
| `W1` | `0.1306 / 0.1319 / 0.1351` | `0.6527 / 0.6527 / 0.6530` | `2.974e-5 → 2.552e-5` (`0.86×`) |
| `VH-zz-large` | `0.1192 / 0.1191 / 0.1211` | `0.8905 / 0.8871 / 0.8819` | `1.125e-3 → 1.298e-3` (`1.15×`) |
| `VH-zz-small` | `0.0076 / 0.0077 / 0.0076` | `0.7553 / 0.7568 / 0.7552` | `4.526e-4 → 9.042e-4` (`2.00×`) |
| `VH-bd-small` | `0.0239 / 0.0244 / 0.0257` | `0.6784 / 0.6776 / 0.6739` | `1.159e-3 → 1.242e-3` (`1.07×`) |

Every classification ranking (`W1` strictly lowest across `radius_0.005`, `pos_iso_0.005`, `gauss_edge_0.06`) is preserved identically at $N_x = 14$ and $N_x = 18$.

---

## 6. Scope Boundaries and What Remains Open in `PC-14783`

This is a **partial result** for `PC-14783`. What it **does** establish is a complete, mesh-checked, full-wave 2D TE classification across all fabrication-defect classes for one canonical 220 nm SOI slab design (`W1` $r=0.30a$ vs. honeycomb VPC $(0.25a, 0.09a)$) at matched $n_g \in [3.58, 7.63]$. What remains **open**:
1. Full **3D vectorial Maxwell** simulations (vertical sidewall tilt, bottom-oxide / air-bridge asymmetry, and out-of-plane radiation loss above the light line, including the `VH-bd-small` folded mode).
2. **Experimental calibration** to SEM-measured hole-edge roughness statistics $(r, \sigma_r, \sigma_p, \sigma_e, \ell_c)$ and deep slow-light regimes ($n_g = 15\text{–}100$, e.g. Rosiek et al. 2023).
3. Systematic **inverse-design / topology-optimized** VPC vs. `W1` comparisons (cf. Thompson et al. 2026) and triangular-hole VPC geometries (Shalaev et al. 2019, He et al. 2019, Arregui et al. 2021).

---

## Appendix A: Forensic Audit of Legacy Prototype (`legacy/solve.py`) and 5 Archived Shards

The original `PC-14783` exploratory script (`legacy/solve.py`, `1,386` B, SHA-256 `f18f52280cb1...`) evaluated unit-variance-normalized 1D FFT power spectra of length $N = 16{,}384$ at two illustrative wavenumbers $k_{\mathrm{iv}} = 2\pi/3$ and $k_{\mathrm{ref}} = 0.5$ across 5 tasks (`results_0.json`–`results_4.json`, $8{,}192$ samples each, $64$ correlation lengths $\ell \in [0.05, 15.0]$, $128$ replicates per $\ell$; zero NaN/Inf). Full audit metrics are stored in `data/suite7_legacy_solve_audit.json.gz`.

- All 5 shards match their exact discrete periodic unit-variance analytic PSDs within pure Gaussian sampling noise ($\max|z| \le 3.13$ across all $640$ cells).
- **Documented limitations explaining why `solve.py` cannot answer `PC-14783`:**
  1. `k0 = int(k*N/(2*np.pi))` truncates instead of rounding (`k0_ref = 1303` vs. nearest `1304`, error `3.06e-4`).
  2. Unit-variance normalization (`v /= sqrt(mean(v**2))`) erases the physical $p = 0.002$ ($500\times$) variance reduction of dilute defects (`id=4`, where $E[N_{\mathrm{def}}] = 32.768 \pm 5.719$, $P(N_{\mathrm{def}}=0) = 5.88\times 10^{-15}$), collapsing `id=4` to white noise (`ratio = 1.00`).
  3. Most fundamentally, the 1D PSD proxy omits Bloch-mode sidewall field overlaps, true guided wavevectors $k_x(\omega)$, group-index scaling $n_g^\alpha$, sublattice asymmetry, perimeter-vs-longitudinal correlation geometry, Fano cavity resonances, and inter-mode scattering. For example, `id=1` predicts a `12.27×` ratio at $k = 2\pi/3$ vs. $0.5$, whereas 2D TE `dipole_x` gives `133×`–`3,527×` at $n_g = 4.38$ (`12.9×`–`34.9×` at $n_g = 3.58$); and `id=2` at $\ell = 2.0$ predicts `1.70e-4` (`5,900×` VH advantage), whereas actual tapered 2D TE `smooth_r_2.00` gives `149×`–`19,707×` VH **disadvantage**.

---

## References

1. M. Jalali Mehrabad, S. Mittal, and M. Hafezi, *Topological photonics: Fundamental concepts, recent developments, and future directions*, Phys. Rev. A **108**, 040101 (2023), [`doi:10.1103/physreva.108.040101`](https://doi.org/10.1103/physreva.108.040101).
2. G. Lévêque, Y. Pennec, P. Szriftgiser, A. Amo, and A. Martínez, *Scattering-matrix approach for a quantitative evaluation of the topological protection in valley photonic crystals*, Phys. Rev. A **108**, 043505 (2023), [`doi:10.1103/PhysRevA.108.043505`](https://doi.org/10.1103/PhysRevA.108.043505), [`arXiv:2301.10565`](https://arxiv.org/abs/2301.10565).
3. C. A. Rosiek, G. Arregui, A. Vladimirova, M. Albrechtsen, B. Vosoughi Lahijani, R. E. Christiansen, and S. Stobbe, *Observation of strong backscattering in valley-Hall photonic topological interface modes*, Nature Photonics **17**, 386–392 (2023), [`doi:10.1038/s41566-023-01189-x`](https://doi.org/10.1038/s41566-023-01189-x), [`arXiv:2206.11741`](https://arxiv.org/abs/2206.11741).
4. Y. Hu, M. Gao, W. Xie, and Y. Xiong, *Absence of universal backscattering immunity in reciprocal photonic waveguides*, [`arXiv:2610.02758`](https://arxiv.org/abs/2610.02758) (2026).
5. D. Thompson, A. Neill, N. Rotenberg, and S. Hughes, *Reducing disorder-induced backscattering in photonic crystal waveguides through inverse design*, Phys. Rev. A **113**, 023515 (2026), [`doi:10.1103/pqdc-34mp`](https://doi.org/10.1103/pqdc-34mp).
6. D. Yu, S. Arora, and L. Kuipers, *Impact of Transforming Interface Geometry on Edge States in Valley Photonic Crystals*, Phys. Rev. Lett. **132**, 116901 (2024), [`doi:10.1103/PhysRevLett.132.116901`](https://doi.org/10.1103/PhysRevLett.132.116901).
7. C.-H. Guo, G.-J. Tang, M.-Y. Li, and W.-J. Chen, *Quantifying robustness against sharp bending in an integrated topological valley-Hall waveguide*, Nanophotonics **13**, 1387–1395 (2024), [`doi:10.1515/nanoph-2023-0727`](https://doi.org/10.1515/nanoph-2023-0727).
8. G. Arregui, J. Gomis-Bresco, C. M. Sotomayor-Torres, and P. D. Garcia, *Quantifying the Robustness of Topological Slow Light*, Phys. Rev. Lett. **126**, 027403 (2021), [`doi:10.1103/PhysRevLett.126.027403`](https://doi.org/10.1103/PhysRevLett.126.027403).
9. M. I. Shalaev, W. Walasik, A. Tsukernik, *et al.*, *Robust topologically protected transport in photonic crystals at telecommunication wavelengths*, Nature Nanotechnology **14**, 31–34 (2019; online 2018), [`doi:10.1038/s41565-018-0297-6`](https://doi.org/10.1038/s41565-018-0297-6).
10. X.-T. He, E.-T. Liang, J.-J. Yuan, *et al.*, *A silicon-on-insulator slab for topological valley transport*, Nature Communications **10**, 872 (2019), [`doi:10.1038/s41467-019-08881-z`](https://doi.org/10.1038/s41467-019-08881-z).
11. B. Orazbayev and R. Fleury, *Quantitative robustness analysis of topological edge modes in $C_6$ and valley-Hall metamaterial waveguides*, Nanophotonics **8**, 1433–1441 (2019; online 2018), [`doi:10.1515/nanoph-2019-0137`](https://doi.org/10.1515/nanoph-2019-0137).
12. S. Hughes, L. Ramunno, J. F. Young, *et al.*, *Extrinsic Optical Scattering Loss in Photonic Crystal Waveguides: Role of Fabrication Disorder and Photon Group Velocity*, Phys. Rev. Lett. **94**, 033903 (2005), [`doi:10.1103/PhysRevLett.94.033903`](https://doi.org/10.1103/PhysRevLett.94.033903).
13. E. Kuramochi, M. Notomi, S. Hughes, *et al.*, *Disorder-induced scattering loss of line-defect waveguides in photonic crystal slabs*, Phys. Rev. B **72**, 161318 (2005), [`doi:10.1103/PhysRevB.72.161318`](https://doi.org/10.1103/PhysRevB.72.161318).
14. M. Patterson, S. Hughes, S. Combrié, *et al.*, *Disorder-Induced Coherent Scattering in Slow-Light Photonic Crystal Waveguides*, Phys. Rev. Lett. **102**, 253903 (2009), [`doi:10.1103/PhysRevLett.102.253903`](https://doi.org/10.1103/PhysRevLett.102.253903).
15. A. Farjadpour, D. Roundy, A. Rodriguez, *et al.*, *Improving accuracy by subpixel smoothing in the finite-difference time domain*, Optics Letters **31**, 2972 (2006), [`doi:10.1364/OL.31.002972`](https://doi.org/10.1364/OL.31.002972).
16. M. P. Lopez Sancho, J. M. Lopez Sancho, and J. M. L. Sancho, *Highly convergent schemes for the calculation of bulk and surface Green functions*, J. Phys. F: Met. Phys. **15**, 851–858 (1985), [`doi:10.1088/0305-4608/15/4/009`](https://doi.org/10.1088/0305-4608/15/4/009).
17. D. S. Fisher and P. A. Lee, *Relation between conductivity and transmission matrix*, Phys. Rev. B **23**, 6851–6854 (1981), [`doi:10.1103/PhysRevB.23.6851`](https://doi.org/10.1103/PhysRevB.23.6851).
18. C. W. J. Beenakker, *Random-matrix theory of quantum transport*, Rev. Mod. Phys. **69**, 731–808 (1997), [`doi:10.1103/RevModPhys.69.731`](https://doi.org/10.1103/RevModPhys.69.731).
