# Full-Wave 2D TE Classification of Fabrication-Defect Backscattering in Valley-Hall vs. Trivial W1 Photonic-Crystal Waveguides (`PC-14783`)

## Summary of Main Finding

We present a reproducible, exact full-wave 2D transverse-electric (TE, $H_z$) finite-difference frequency-domain / recursive Green's function (RGF) scattering-matrix comparison of **three canonical valley-Hall (VH) photonic-crystal slab waveguides** against a **matched topologically trivial `W1` line-defect waveguide** fabricated in the **same 220 nm SOI effective-index slab** ($n_{\mathrm{eff}} = 2.83$, $\varepsilon_{\mathrm{Si}} = 8.0089$, air holes $\varepsilon_{\mathrm{air}} = 1.0$, common lattice constant $a$; at $a = 420\,\mathrm{nm}$, $a/\lambda \approx 0.271 \leftrightarrow \lambda \approx 1550\,\mathrm{nm}$ and $\sigma = 0.005a \approx 2.1\,\mathrm{nm}$). All four guides operate strictly **below the air light line** ($\omega a / (2\pi c) < k_x a / (2\pi)$) and are compared at **exact matched group index** ($n_g = 4.380$ four-way; strictly single-mode $n_{\mathrm{open}} = 1$ three-way at $n_g = 3.580$; and swept across $n_g \in [3.58, 7.63]$).

**Answer to `PC-14783` for this slab design (`W1` $r=0.30a$ vs. honeycomb VPC $(r_1, r_2) = (0.25a, 0.09a)$):**

1. **No uniform continuous distributed fabrication disorder tested gives weaker backscattering in any of the three valley-Hall interfaces than in `W1` at matched $n_g$ — and dilute radius errors are also worse — while short-range tapered longitudinal modulation at $\ell_x = 0.25a$ lowers direct $\langle R_{\mathrm{intra}} \rangle / L$ in `VH-zz-large` (at $8.0\times$ higher finite-supercell total loss $\ell_B^{-1}$).**
   - Across equal-RMS hole-radius disorder (`radius_0.005`), isotropic hole-position disorder (`pos_iso_0.005`), dipole-correlated relative $x$-displacement (`dipole_x_0.005`), and corrected zero-mean Gaussian and exponential perimeter sidewall roughness ($\sigma_e = 0.008a$, $\ell_c/a \in [0.03, 0.50]$), all three valley-Hall guides backscatter **`4.48×` to `4,936×` more strongly** in Bloch-resolved $\langle R_{\mathrm{intra}} \rangle / L$ than `W1` (still **`2.24×` to `2,468×` worse** after dividing by the $2\times$ higher core hole count in honeycomb VPCs: $12$ vs. $6$ holes/cell). An independent stationary periodic roughness control retaining the $m=0$ angular mean (`Suite 9`, analytical ensemble RMS $= 0.008a$) likewise remains **`6.55×` to `128.9×` worse** than `W1` (`3.28×` to `64.5×` per core hole).
   - Dilute nearest-hole radius errors (`dilute_r_0.02_0.03`, $p = 0.02, \sigma_r = 0.03a$ at $n_g = 4.38$) are also worse in all three VH guides in $\langle R_{\mathrm{intra}} \rangle / L$, spanning **`1.09×` (`VH-bd-small`; `29.6×` worse total $\ell_B^{-1}$ due to inter-mode leakage `2.72e-4/a`), `3.09×` (`VH-zz-large`), and `7.78×` (`VH-zz-small`)**.
   - Under smoothly tapered longitudinal radius modulation (`Suite 8a`, $L = 40a$, $8a$ raised-cosine tapers; $n = 256$ realizations each for `W1` and `VH-zz-large` at $\ell_x = 0.25a, 0.50a$), $\langle R_{\mathrm{intra}} \rangle / L$ ratios span **`0.666×` to `23,107×`**: at $\ell_x = 0.25a$, `VH-zz-large` (`1.569 ± 0.096)e-5` beats `W1` (`2.356 ± 0.146)e-5` (**`0.666×`**, Welch $t = -4.50$, $\mathrm{df} = 439.7$, two-sided $p = 8.76\times 10^{-6}$; Mann–Whitney $p = 2.01\times 10^{-4}$), though its finite-supercell total $\ell_B^{-1}$ is `8.0×` higher (`1.884e-4` vs. `2.358e-5`) due to outer-wall coupling (`leak/L = 1.72e-4/a`). At $\ell_x = 0.50a$, the two guides are statistically indistinguishable (**`0.946×`**, Welch $t = -0.63$, $\mathrm{df} = 501.4$, $p = 0.53$), before `VH-zz-large` rises to `2.72×` ($\ell_x = 1.00a$), `593×` ($2.00a$), and `799×` ($4.00a$); `VH-zz-small` and `VH-bd-small` remain `8.58×` to `23,107×` worse at all tested $\ell_x$.
2. **Valley-Hall waveguides outperform `W1` on localized geometric/modal-overlap cases that survive mesh and grid-offset checks, not universal topological protection (small single-hole claims 2(c)–2(d) withdrawn):**
   - **Plugged (missing) nearest-to-interface small hole** (`r_2 = 0.09a` vs. `W1` `r = 0.30a`, area ratio $11.1\times$): at $n_g = 4.38$, `VH-zz-small` reduces single-defect reflectance by **`17×`** (`0.0076` vs. `0.1306`; `0.053×–0.073×` across $N_x = 14\text{–}32$ and grid offsets; dilute $p=0.02$ $\ell_B$ `11.6×` longer) and `VH-bd-small` reduces Bloch-resolved direct reflectance by **`181×`** (`7.21e-4`, `0.00552×`; `0.0050×–0.0075×` across all grids/offsets, with `2.78%` inter-mode loss; dilute $\ell_B$ `4.46×` longer). At $n_g = 3.58$ ($n_{\mathrm{open}}=1$), `VH-zz-small` gives `0.0072` vs. `W1` `0.2690` (`0.027×`; dilute $\ell_B$ `33.6×` longer) and `VH-bd-small` gives `0.0057` (`0.021×`; dilute $\ell_B$ `21.8×` longer). Plugging the *second-sublattice large hole* (`r_1 = 0.25a`) removes the `VH-zz-small` advantage at $n_g = 4.38$ (`0.1252`, `0.958×`; `0.285×` in `VH-bd-small`), and while `VH-zz-small` stays `0.441×` at $N_x=14, n_g=3.58$ (`0.233×` in `VH-bd-small`), `Suite 10` shows `VH-zz-small` `plug_2nd` climbs to `1.14×` at $N_x = 32$.
   - **Centerline dielectric/air specks** ($r_s = 0.08a$ at $y = L_y/2$): `VH-zz-large` suppresses $R$ at $n_g = 4.38$ (`1.18e-7` vs. `5.83e-3` for `speck_air_x05`, `49,500×` lower at $N_x = 14$ and `>1.1×10^4×` lower across all $N_x = 14\text{–}32$ and grid offsets; `558×` lower for `speck_hi_x05`), but shifting the identical speck $0.30a$ ($126\,\mathrm{nm}$) off-center at $x = 0.5a$ **inverts** the ranking across every tested grid and offset (`air_x05_y030`: **`17.1×`–`148.3×` worse**; `hi_x05_y030`: **`36.0×`–`119.5×` worse**), while $x = 0.0a, y = +0.30a$ stays `< 1×` (`0.0035×` air, `0.0068×` high-$\varepsilon$). This echoes the non-universality result of Hu et al. (`arXiv:2610.02758`).
   - **Withdrawn in Revision 2 (previous items 2(c) and 2(d)):** Small single-hole perturbations — specifically the `VH-zz-large` $\delta r = +0.010a\text{–}+0.020a$ dip at $n_g = 4.38$ and the $n_g = 3.58$ `VH-zz-small` $\delta y$ / `VH-bd-small` $\delta r$ ratios — are **withdrawn** as physical claims because `Suite 10` shows they fail mesh-refinement ($N_x = 14 \to 32$) and quarter-cell grid-offset convergence, swinging across `1.0×` (Section 5).
3. **Non-perturbative & correlation-length findings (Revisions 1–2):**
   - **Single-defect Fano resonances (Bloch-resolved):** Plugging one nearest hole produces near-total reflection **$R = 0.9833$** in `W1` ($f = 0.2750, n_g = 3.79$) and **$R = 0.9993$** in `VH-zz-large` ($f = 0.2780, n_g = 3.96$), whereas `VH-zz-small` stays $\le 0.0076$ across $f \in [0.268, 0.282]$ and Bloch-resolved `VH-bd-small` stays $\le 0.0144$ across $f \in [0.262, 0.279]$ (down from `0.1599` before Bloch projection).
   - **Revised perimeter sidewall-roughness $\ell_c$ dependence (prior `14×–95×` claim withdrawn in Revision 1):** Over $\ell_c: 0.03a \to 0.50a$ at $n_g = 4.38$ (zero-mean per-hole roughness, converging to pure $m=1$ rigid shift at $\ell_c \gg r$), `gauss_edge` **decreases `8.6×` (`0.12×`) in `W1`**, shifts `0.78×` in `VH-zz-small`, and increases modestly in `VH-zz-large` (`4.68×`) and `VH-bd-small` (`4.76×`); `exp_edge` shifts by `0.68×` (`VH-zz-small`), `0.82×` (`W1`), `1.26×` (`VH-bd-small`), and `3.69×` (`VH-zz-large`). Under the stationary `m=0`-retained control (`Suite 9`), `gauss_edge_stat` is flat in `W1` (`0.98×`) and shifts `1.15×` (`VH-bd-small`), `2.65×` (`VH-zz-large`), and `5.96×` (`VH-zz-small`).
   - **Longitudinal correlation trend near the glide crossing:** Under smoothly tapered longitudinal radius modulation ($L = 40a$, $8a$ raised-cosine tapers), `W1` at $n_g = 3.58$ ($k_x = 0.594\pi/a$, $|\Delta k_{\mathrm{red}}| = 0.813\pi/a$) drops **`23,245×`** from $\ell_x = 0.50a$ to $4.00a$ (`9.68e-6` → `4.17e-10`), whereas `VH-zz-large` at $n_g = 4.38$ ($k_x = 0.891\pi/a$, $|\Delta k_{\mathrm{red}}| = 0.219\pi/a$) **increases `4.89×`** from $\ell_x = 0.50a$ to $4.00a$ (`1.87e-5` → `9.14e-5`; `5.83×` from $0.25a$ to $4.00a$) because the glide-folded zone-edge crossing places $\Delta k_{\mathrm{red}}$ inside the smooth-disorder passband.

---

## Complete Defect Classification Table (Matched to `W1` at Equal Process RMS)

Ratios are direct backscattering $\langle R_{\mathrm{intra}} \rangle / L$ (distributed) or reflected power $R$ (single defect) divided by the matched `W1` value (`< 1`: VH tolerates **better**; `~ 1`: **comparable**; `> 1`: VH tolerates **worse**). Total attenuation $\ell_B^{-1} = \langle -\ln T_{\mathrm{intra}} \rangle / L$ is reported separately whenever inter-mode leakage is non-zero (`VH-bd-small` at $n_g \ge 4.38$; `VH-zz-large` weak outer-wall coupling $\sim 10^{-4}/a$).

| Defect class | Operating point | `VH-zz-large / W1` | `VH-zz-small / W1` | `VH-bd-small / W1` | Physical origin |
|---|---|---|---|---|---|
| Uncorrelated hole radius ($\sigma_r = 0.005a$) | $n_g = 4.38$ | **Worse** (`62.8×`) | **Worse** (`28.6×`) | **Worse** (`4.48×`; $\ell_B$ `110×` shorter) | Higher sidewall overlap + $2\times$ core holes; inter-mode loss in `VH-bd-small` |
| Uncorrelated hole radius ($\sigma_r = 0.005a$) | $n_g = 3.58$ ($n_{\mathrm{open}}=1$) | — | **Worse** (`23.5×`) | **Worse** (`7.90×`) | Pure single-mode; no inter-mode loss |
| Isotropic hole position ($\sigma_p = 0.005a$) | $n_g = 4.38$ | **Worse** (`4,936×`*) | **Worse** (`326×`*) | **Worse** (`886×`*) | *`W1` sits near a `pos_iso` node at $n_g=4.38$; at $3.58$ still `52.6×`/`73.3×` worse |
| Dipole relative $x$-displacement ($\sigma_p = 0.005a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`133×`) | **Worse** (`270×` / `12.9×`) | **Worse** (`3,683×` / `34.9×`) | Glide-symmetry breaking & near-hole $\nabla\varepsilon$ overlap |
| Gaussian roughness, zero-mean ($\sigma_e=0.008a, \ell_c=0.06a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`28.3×`) | **Worse** (`9.04×` / `10.5×`) | **Worse** (`10.6×` / `12.0×`) | High field on etched air-hole sidewalls |
| Gaussian roughness, zero-mean ($\sigma_e=0.008a, \ell_c=0.50a$) | $n_g = 4.38$ | **Worse** (`960×`*) | **Worse** (`79.4×`) | **Worse** (`197×`*) | *Pure $m=1$ limit hits `W1` `pos_iso` node (`stat`: `62.1×`, `42.7×`, `7.69×`) |
| Exponential roughness, zero-mean ($\sigma_e=0.008a, \ell_c=0.06a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`51.8×`) | **Worse** (`15.8×` / `10.2×`) | **Worse** (`10.9×` / `8.82×`) | Lorentzian tail feeds low-$m$ harmonics |
| Exponential roughness, zero-mean ($\sigma_e=0.008a, \ell_c=0.50a$) | $n_g = 4.38$ | **Worse** (`142×`) | **Worse** (`19.4×`) | **Worse** (`11.6×`) | High $m=1$ weight (`stat`: `58.4×`, `24.1×`, `10.0×`) |
| Dilute radius errors ($p=0.02, \sigma_r=0.03a$) | $n_g = 4.38$ | **Worse** (`3.09×`) | **Worse** (`7.78×`) | **Worse** (`1.09×`; $\ell_B$ `29.6×` shorter) | Fractional $\sigma_r/r_2$ + inter-mode leak in `VH-bd-small` |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=0.25a, n=256$) | $n_g = 4.38$ | **Better** `R/L` (`0.666×`*) | **Worse** (`9.81×`) | **Worse** (`32.8×`) | *Welch $t=-4.50, p=8.8\times 10^{-6}$; total $\ell_B^{-1}$ `8.0×` worse |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=0.50a, n=256$) | $n_g = 4.38$ / $3.58$ | **Comparable** (`0.946×`*) | **Worse** (`10.8×` / `14.0×`) | **Worse** (`30.6×` / `45.0×`) | *Welch $t=-0.63, p=0.53$ (indistinguishable) |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=1.00a$) | $n_g = 4.38$ | **Worse** (`2.72×`) | **Worse** (`187×`) | **Worse** (`33.1×`) | `W1` begins entering smooth-disorder stopband |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=2.0a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`593×`) | **Worse** (`478×` / `149×`) | **Worse** (`529×` / `1,790×`) | Larger $|\Delta k_{\mathrm{red}}|$ in `W1` than VH at matched $n_g$ |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=4.0a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`799×`) | **Worse** (`20.9×` / `68.1×`) | **Worse** (`8.58×` / `23,107×`) | `W1` drops `23,245×` at `3.58` ($\ell_x=0.5\to 4a$) |
| Small single-hole $\delta y, \delta r$ (prev. 2(c), 2(d)) | $n_g = 3.58, 4.38$ | **Withdrawn** | **Withdrawn** | **Withdrawn** | Unconverged across $N_x=14\text{–}32$ & $\Delta x/4$ offset (`Suite 10`) |
| Single plugged nearest hole | $n_g = 4.38$ / $3.58$ | **Comparable** (`0.848×`) | **Better** (`0.058×` / `0.027×`) | **Better** (`0.0055×` / `0.021×`) | Geometric: small hole $r_2=0.09a$ vs. $0.30a$ (`2.8%` leak at `4.38`) |
| Single plugged 2nd-sublattice hole | $n_g = 4.38$ / $3.58$ | **Better** (`0.00047×`, $r_2$) | **Comparable** (`0.958×`) / `0.441×`* | **Better** (`0.285×`) / `0.233×` | *`VH-zz-small` `3.58` `plug_2nd` rises to `1.14×` at $N_x=32$ |
| Dilute plugged nearest hole ($p=0.02$) | $n_g = 4.38$ / $3.58$ | **Comparable** `R/L` (`0.804×`); **Worse** $\ell_B$ (`0.58×`) | **Better** (`11.6×` / `33.6×` $\ell_B$) | **Better** (`4.46×` / `21.8×` $\ell_B$) | Small $r_2$ cross-section; inter-mode loss at `4.38` |
| Centerline speck (`air`, `x=0.5a`, $r_s=0.08a$) | $n_g = 4.38$ | **Better** (`2.02e-5×`) | **Better** (`0.124×`) | **Worse** (`1.63×`) | Local modal node on symmetry plane |
| Off-center speck (`air`, `x=0.5a, y=+0.30a`) | $n_g = 4.38$ | **Worse** (`17.1×`) | **Worse** (`4.96×`) | **Worse** (`2.24×`) | Leaves nodal plane; **non-topological** |
| Off-center speck (`hi`, `x=0.5a, y=+0.30a`) | $n_g = 4.38$ | **Worse** (`75.1×`) | **Worse** (`21.0×`) | **Worse** (`5.98×`) | Leaves nodal plane; **non-topological** |
| Off-center speck (`air`, `x=0.0a, y=+0.30a`) | $n_g = 4.38$ | **Better** (`0.0035×`) | **Comparable** (`0.972×`) | **Better** (`0.010×`) | Strong phase-point dependence inside unit cell |
| Off-center speck (`hi`, `x=0.0a, y=+0.30a`) | $n_g = 4.38$ | **Better** (`0.0068×`) | **Better** (`0.0010×`) | **Better** (`0.0095×`) | Strong phase-point dependence inside unit cell |

*Note on hole density:* Per unit cell of length $a$, the perturbed core ($|y - L_y/2| \le 2.6a$) contains $6$ holes in `W1` and $12$ holes in each honeycomb VPC. Dividing any uniform distributed VH/W1 ratio above by $2$ yields the per-hole comparison; every uniform continuous `Worse` classification remains strictly `Worse` (`2.24×` to `2,468×` zero-mean; `3.28×` to `64.5×` stationary).

---

## 1. Physical Model, Numerical Formulation, and Operating Points

### 1.1 Waveguide Geometries (Common 220 nm SOI Slab)
All four waveguides share effective slab permittivity $\varepsilon_{\mathrm{Si}} = n_{\mathrm{eff}}^2 = 2.83^2 = 8.0089$, air holes $\varepsilon_{\mathrm{air}} = 1.0$, and lattice constant $a = 1$:
- **`W1`** (trivial reference): triangular lattice of air holes ($r = 0.30a$, bulk TE gap $a/\lambda \in [0.255, 0.327]$; minimum edge-to-edge gap **$0.400a \approx 168.0\,\mathrm{nm}$** at $a = 420\,\mathrm{nm}$) with one missing row along $x$; supercell $n_{\mathrm{rows\_half}} = 6$, $L_y = 6\sqrt{3}a = 10.392a$.
- **`VH-zz-large`**: honeycomb valley photonic crystal ($d = a/\sqrt{3} = 0.57735a$, unequal air holes $r_1 = 0.25a$, $r_2 = 0.09a$; bulk gap $a/\lambda \in [\approx 0.255, 0.294]$) with inverted domains meeting along a zigzag domain wall with $r_1$ nearest ($y = L_y/2 \pm \sqrt{3}a/12$). Its **minimum edge-to-edge hole gap is $d - 2r_1 = 0.07735a \approx 32.5\,\mathrm{nm}$** at $a = 420\,\mathrm{nm}$ between the two $r_1 = 0.25a$ holes facing each other across the interface (tight for 193 nm DUV lithography and resolved by $\approx 1.08$ grid cells at $N_x = 14$ and $\approx 1.70$ at $N_x = 22$); $n_{\mathrm{rows\_half}} = 7$, $L_y = 7\sqrt{3}a = 12.124a$.
- **`VH-zz-small`**: identical honeycomb VPC zigzag domain wall with $r_2 = 0.09a$ nearest; minimum edge-to-edge hole gap **$d - r_1 - r_2 = 0.23735a \approx 99.7\,\mathrm{nm}$** at $a = 420\,\mathrm{nm}$ (between adjacent $r_1$ and $r_2$ holes; facing $r_2$ holes across the interface are $0.397a$ apart).
- **`VH-bd-small`**: exact same honeycomb VPC cut through vertical bonds into a mirror-symmetric bearded domain wall with $r_2 = 0.09a$ nearest; minimum edge-to-edge hole gap **$d - r_1 - r_2 = 0.23735a \approx 99.7\,\mathrm{nm}$** at $a = 420\,\mathrm{nm}$ (facing $r_2$ holes across the interface are $0.397a$ apart).

### 1.2 Exact 2D TE Operator & RGF Scattering Matrix
We solve the real symmetric self-adjoint 5-point finite-volume TE Helmholtz problem
$$-\partial_x(\eta_{xx}\partial_x H_z) - \partial_y(\eta_{yy}\partial_y H_z) = (\omega/c)^2 H_z$$
with Dirichlet walls at $y = 0, L_y$ using **$C^1$-analytical Farjadpour et al. (2006) TE subpixel smoothing** (`maxwell2d.py`):
$$\eta_{xx} = n_y^2 \langle \varepsilon^{-1} \rangle + (1 - n_y^2) \langle \varepsilon \rangle^{-1}, \qquad \eta_{yy} = n_x^2 \langle \varepsilon^{-1} \rangle + (1 - n_x^2) \langle \varepsilon \rangle^{-1},$$
with closed-form half-plane/box area fraction $f \in [0, 1]$ (unit test confirms constant azimuthal roughness $\delta r(\theta) \equiv +0.007a$ matches $r + 0.007a$ to $1.1\times 10^{-16}$). Because $E_y \propto \varepsilon^{-1}\partial_x H_z$ and $E_x \propto -\varepsilon^{-1}\partial_y H_z$, the normal weights are $n_y^2$ on $\eta_{xx}$ and $n_x^2$ on $\eta_{yy}$.

Lead self-energies $\Sigma_L, \Sigma_R$ are computed via exact Schur-complement unit-cell reduction followed by Lopez Sancho et al. (1985) decimation ($\eta_{\mathrm{imag}} = 10^{-11}$), and the multi-mode Fisher–Lee (1981) scattering matrix $(S_{LL}, S_{RL})$ is computed by exact column-by-column recursive Green's function recursion. **Bloch-mode projection (Revision 2 fix):** Because eigenvectors of the broadening matrix $\Gamma = -2\,\mathrm{Im}\,\Sigma$ mix distinct open guided modes whenever $n_{\mathrm{open}} > 1$ (causing defect-free `clean_T` to drop to `0.4505, 0.254, 0.205` in `VH-bd-small` and `0.952–0.998` in `VH-zz-large` prior to Revision 2), `bloch_modes_basis` constructs the flux-normalized Bloch eigenmodes $\Phi_\pm$ of the real unit-cell transfer problem $(E_0 + \lambda V_R + \lambda^{-1} V_L)\phi = 0$, separates right- vs. left-moving branches by the exact energy-flux sign $v_{\mathrm{flux}} = 2\,\mathrm{Im}(\phi^\dagger V_R \lambda \phi) \gtrless 0$ (which automatically handles backward-wave guided modes with $v_g > 0, k_x < 0$), pairs time-reversed partners $\lambda_- = \lambda_+^*$, forms $U_{L,\pm} = \mathrm{diag}(\sqrt{w_L})\chi_L^\dagger \Phi_\pm$ and $U_{R,\pm} = \mathrm{diag}(\sqrt{w_R})\chi_R^\dagger \Phi_\pm$ ($\max\|U^\dagger U - I\| \le 9.4\times 10^{-9}$ across all 14 operating points), and projects $S_{LL}^B = U_{L,-}^\dagger S_{LL}^{(\Gamma)} U_{L,+}$ and $S_{RL}^B = U_{R,+}^\dagger S_{RL}^{(\Gamma)} U_{L,+}$. For $n_{\mathrm{open}} = 1$, this agrees with the prior formulation to `max|dR| = 4.56e-11`, `max|dT| = 8.33e-11` (`Suite 3`). Every device is flanked by 1 clean buffer cell on each end; disorder is restricted to the core $|y - L_y/2| \le 2.6a$ so outer-wall modes in `VH-zz-large` ($n_g \ge 4.38$) stay exponentially decoupled ($\mathrm{leak}/L \sim 10^{-4}/a$).

**Sidewall-roughness normalization (Revision 1 fix):** Each rough hole perimeter is sampled on $M = 64$ uniform angles with Gaussian ($e^{-\frac{1}{4}(\ell_c q)^2}$) or exponential ($[1 + (\ell_c q)^2]^{-1/2}$) Fourier filtering at arc-length wavenumber $q = m / r$. In the original submission, dividing by `np.std(dr_arr)` without removing the angular mean (`m = 0`) blew up the retained DC offset whenever $\ell_c \gtrsim r$ (for $r = 0.09a$, median RMS reached $0.037a$ at $\ell_c = 0.25a$ and $11.6a$ at $\ell_c = 0.50a$, collapsing all 24 `gauss_edge_0.50` realizations in each VH guide to a single saturated reflectance). `run_study.py` now enforces:
- **Primary convention (`gauss_edge`, `exp_edge`, Suites 3–6):** `filt[0] = 0.0`, `dr_arr -= np.mean(dr_arr)`, then `dr_arr *= sigma / np.std(dr_arr)`, guaranteeing `mean(dr) = 0` and exact `RMS(dr) = sigma` on every single hole (`Suite 9` audit: `max|mean| = 8.67e-19a`, `max|RMS - sigma| = 3.47e-18a`, `min r_loc = 0.0614a`). As $\ell_c \gg 2\pi r$, this pure zero-mean roughness converges to an $m=1$ rigid center shift of amplitude $\sqrt{2}\,\sigma$.
- **Stationary sensitivity control (`gauss_edge_stat`, `exp_edge_stat`, Suite 9):** retains $m = 0$ and scales the filter analytically (`filt *= sigma / sqrt(mean(filt**2))`) with **no** per-hole sample-`std` division, giving exact ensemble RMS $E[\delta r^2]^{1/2} = \sigma$ (empirical audit within $4.9\%$, `min r_loc = 0.0545a`). As $\ell_c \gg 2\pi r$, this converges to an $m=0$ radius fluctuation ($\sigma_r = \sigma$).

Intensity backscattering mean free path $\ell_B$ is defined by the standard 1D convention $\ell_B^{-1} = \langle -\ln T_{\mathrm{intra}}(L) \rangle / L$, so $\langle R_{\mathrm{intra}}(L) \rangle / L \to \ell_B^{-1}$ in the ballistic limit $L \ll \ell_B$ and the field-amplitude localization length is $\xi_{\mathrm{loc}} = 2\ell_B$ (Beenakker 1997).

### 1.3 Matched Operating Points (`Suite 1`)

| Waveguide | Target $n_g$ | $f = a/\lambda$ | $k_x^+ a / \pi$ | Actual $n_g$ | Core frac. $c$ | $n_{\mathrm{int}}$ | $n_{\mathrm{open}}$ | Below air LL | Clean $T_{ii}$ (min) | Max off-diag $T_{mn}$ | Clean $R$ |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|---:|---:|
| `W1` | 3.58 | 0.278203 | `-0.5935` | 3.5800 | 0.992 | 1 | 1 | True | `0.9999999999` | `0.00e+00` | `1.21e-23` |
| `W1` | 4.38 | 0.270578 | `-0.6527` | 4.3798 | 0.966 | 1 | 1 | True | `0.9999999999` | `0.00e+00` | `2.16e-22` |
| `W1` | 5.53 | 0.267344 | `-0.6841` | 5.5304 | 0.927 | 1 | 1 | True | `0.9999999998` | `0.00e+00` | `1.29e-21` |
| `W1` | 6.45 | 0.266124 | `-0.6986` | 6.4500 | 0.899 | 1 | 1 | True | `0.9999999997` | `0.00e+00` | `4.25e-21` |
| `W1` | 7.63 | 0.265172 | `-0.7120` | 7.6293 | 0.867 | 1 | 1 | True | `0.9999999996` | `0.00e+00` | `5.06e-21` |
| `VH-zz-large` | 4.38 | 0.267737 | `-0.8905` | 4.3800 | 0.951 | 1 | 5 | True | `0.9999999998` | `1.06e-17` | `2.41e-22` |
| `VH-zz-large` | 5.53 | 0.258617 | `-0.9786` | 5.5299 | 0.953 | 1 | 4 | True | `0.9999999985` | `6.82e-17` | `5.57e-20` |
| `VH-zz-large` | 6.45 | 0.256003 | `+0.9904` | 6.4501 | 0.946 | 1 | 3 | True | `0.9999999998` | `3.16e-22` | `1.99e-21` |
| `VH-zz-small` | 3.58 | 0.275385 | `-0.6976` | 3.5800 | 0.986 | 1 | 1 | True | `0.9999999999` | `0.00e+00` | `1.82e-22` |
| `VH-zz-small` | 4.38 | 0.267992 | `-0.7553` | 4.3799 | 0.964 | 1 | 1 | True | `0.9999999998` | `0.00e+00` | `1.73e-21` |
| `VH-bd-small` | 3.58 | 0.265963 | `-0.7326` | 3.5800 | 0.930 | 1 | 1 | True | `0.9999999999` | `0.00e+00` | `1.33e-22` |
| `VH-bd-small` | 4.38 | 0.272934 | `-0.6784` | 4.3801 | 0.890 | 2 | 4 | True | `0.9999999989` | `6.31e-23` | `1.41e-22` |
| `VH-bd-small` | 5.53 | 0.276000 | `-0.6486` | 5.5298 | 0.866 | 2 | 4 | True | `0.9999999996` | `8.71e-20` | `2.35e-22` |
| `VH-bd-small` | 7.63 | 0.278003 | `-0.6230` | 7.6304 | 0.845 | 2 | 4 | True | `0.9999999996` | `1.91e-20` | `1.11e-21` |

Note that 13 of 14 primary right-moving ($v_g > 0$) guided modes lie on backward-wave branches ($k_x^+ < 0$), while `VH-zz-large` at $n_g = 6.45$ has $k_x^+ = +0.9904\pi/a$; full mode-resolved clean matrices satisfy $R_{mn} \le 5.50\times 10^{-17}$ and full-matrix reciprocity $\|S_{RL}^T - S_{LR}\|_{\max} \le 9.40\times 10^{-9}$ (`Suite 1`). At $n_g = 3.58$, all three operating waveguides (`W1`, `VH-zz-small`, `VH-bd-small`) have **`n_open = 1`** (strictly single-mode, zero wall modes, zero folded modes; per-realization $|\mathrm{leak}/L| \le 2.22\times 10^{-17}$ across all `Suite 3` ensembles). At $n_g = 4.38$, `VH-bd-small` enters its dual-mode regime ($|k_x| = 0.678\pi/a$ plus a folded mode at $k_x^+ = +0.316\pi/a$ inside the 3D light cone), allowing direct quantification of inter-mode scattering analogous to out-of-plane radiative loss (cf. Rosiek et al. 2023).

---

## 2. Single Localized Defects, Fano Resonances, and Modal-Node Effects (`Suites 2 & 8b–c`)

### 2.1 Reflected Guided Power at Matched $n_g = 4.38$ (Nearest-to-Interface Hole, Bloch-Resolved)

| Defect | `W1` | `VH-zz-large` | `VH-zz-small` | `VH-bd-small` |
|---|---:|---:|---:|---:|
| $\delta r = +0.002a$* | `8.263e-7` | `1.320e-6` (`1.60×`) | `9.671e-6` (`11.7×`) | `1.943e-6` (`2.35×`) |
| $\delta r = +0.005a$* | `4.792e-6` | `5.895e-6` (`1.23×`) | `6.754e-5` (`14.1×`) | `1.339e-5` (`2.79×`) |
| $\delta r = -0.005a$* | `6.884e-6` | `1.087e-5` (`1.58×`) | `4.463e-5` (`6.48×`) | `9.230e-6` (`1.34×`) |
| $\delta r = +0.010a$* | `1.665e-5` | `9.410e-6` (`0.565×`) | `3.144e-4` (`18.9×`) | `6.061e-5` (`3.64×`) |
| $\delta r = +0.020a$* | `6.490e-5` | `3.091e-6` (`0.048×`) | `1.670e-3` (`25.7×`) | `2.931e-4` (`4.52×`) |
| $\delta x = +0.005a$* | `1.704e-8` | `6.945e-4` (`4.08e4×`) | `2.812e-5` (`1.65e3×`) | `1.122e-5` (`659×`) |
| $\delta y = +0.005a$* | `5.826e-9` | `6.983e-6` (`1.20e3×`) | `3.727e-7` (`64.0×`) | `1.993e-6` (`342×`) |
| Full plug (nearest) | `0.1306` | `0.1107` (`0.848×`) | **`0.0076` (`0.058×`)** | **`7.211e-4` (`0.00552×`)** |
| Full plug (2nd sublattice) | — | **`6.12e-5` (`0.000468×`, $r_2$)** | `0.1252` (`0.958×`, $r_1$) | `0.0372` (`0.285×`, $r_1$) |

*\*Caution: single-hole sub-pixel perturbations $|\delta r|, \delta x, \delta y \le 0.020a$ are shown strictly for completeness at $N_x = 14$ and are **not** mesh/grid-offset converged (`Suite 10`, Section 5); no physical advantage is claimed from them.* The single-grid (`N_x = 14`) `Suite 8c` Bloch-resolved fine scan around `VH-zz-large`'s $\delta r$ dip (`+0.010: 9.410e-6`, `+0.014: 4.975e-6`, `+0.016: 1.681e-6`, `+0.018: 9.006e-8`, `+0.020: 3.091e-6`, `+0.022: 1.436e-5`, `+0.025: 5.656e-5`, `+0.030: 2.404e-4`) is retained solely as a diagnostic record: under a quarter-cell $\Delta x/4$ grid offset, `VH-zz-large / W1` at $\delta r = +0.020a$ jumps from `0.048×` to `2.00×` (Section 5), so the previous Section 2(c) claim is **withdrawn**.

### 2.2 Withdrawn Small Single-Hole Claims at $n_g = 3.58$ ($n_{\mathrm{open}} = 1$)
The plugged-hole comparisons at $n_g = 3.58$ remain: nearest-hole plug `VH-zz-small = 0.0072` (`0.0267×` of `W1` `0.2690`), `VH-bd-small = 0.0057` (`0.0213×`); second-sublattice plug `VH-zz-small = 0.1186` (`0.441×` at $N_x=14$, though rising to `1.14×` at $N_x = 32$ in `Suite 10`) and `VH-bd-small = 0.0626` (`0.233×`, `0.464×` at $N_x = 32$). All small single-hole claims from Revision 1 Section 2(d) (`VH-zz-small` `dy_0.002..0.020`, `VH-bd-small` `dr_-0.020..+0.020`, `dr_+0.050`, and `dy_0.050`) are **withdrawn** because `Suite 10` demonstrates severe mesh and grid-offset non-convergence (Section 5).

### 2.3 Non-Perturbative Plugged-Hole Fano Resonances (Bloch-Resolved)
Sweeping frequency across each band (verifying defect-free Bloch `clean_T = 1.00000000` at every frequency in `Suite 2`) reveals strong cavity-mediated Fano reflection peaks in `W1` and `VH-zz-large`, whereas both small-hole interfaces stay low once mode mixing is removed:
- **`W1`** (`n_open = 1`): $R_{\max} = \mathbf{0.9833}$ at $f = 0.2750$ ($n_g = 3.79$), vs. $R_{\min} = 0.0320$ at $f = 0.2810$.
- **`VH-zz-large`** (`n_open in {1, 3, 5}`): $R_{\max} = \mathbf{0.9993}$ at $f = 0.2780$ ($n_g = 3.96$), vs. $R_{\min} = 0.0366$ at $f = 0.2600$.
- **`VH-bd-small`** (`n_open in {1, 2, 4}`): $R_{\max} = \mathbf{0.0144}$ at $f = 0.2790$ ($n_g = 10.54$, down from `0.1599` prior to Bloch projection), vs. $R_{\min} = 3.41\times 10^{-4}$ at $f = 0.2696$.
- **`VH-zz-small`** (`n_open = 1`): $R_{\max} = 0.0076$ at $f = 0.2700$ ($n_g = 4.07$), vs. $R_{\min} = 0.0069$ at $f = 0.2820$.

### 2.4 Centerline vs. Off-Center Equal-Area Dielectric Specks ($r_s = 0.08a, n_g = 4.38$, Bloch-Resolved)
At the interface centerline ($y = L_y/2$), `VH-zz-large` suppresses `speck_air_x05` by $49{,}500\times$ at $N_x = 14$ (`1.179e-7` vs. `5.831e-3`; `1.1×10^4×–3.8×10^6×` across all `Suite 10` grids/offsets) and `speck_hi_x05` ($\Delta\varepsilon = +2.0$) by $558\times$ (`1.937e-7` vs. `1.080e-4`), while `VH-bd-small` gives `9.480e-3` (`1.63×`) for `air_x05` and `1.859e-4` (`1.72×`) for `hi_x05`. Moving the identical speck to $y = L_y/2 + 0.30a$ gives:
- `air_x05_y030`: `W1 = 1.689e-4`, **`VH-zz-large = 2.881e-3` (`17.1×` worse)**, `VH-zz-small = 8.378e-4` (`4.96×`), `VH-bd-small = 3.787e-4` (`2.24×`).
- `hi_x05_y030`: `W1 = 6.089e-7`, **`VH-zz-large = 4.575e-5` (`75.1×` worse)**, `VH-zz-small = 1.281e-5` (`21.0×`), `VH-bd-small = 3.640e-6` (`5.98×`).
- `air_x00_y030`: `W1 = 5.905e-3`, `VH-zz-large = 2.049e-5` (`0.0035×`), `VH-zz-small = 5.740e-3` (`0.972×`), `VH-bd-small = 5.929e-5` (`0.010×`).
- `hi_x00_y030`: `W1 = 1.119e-4`, `VH-zz-large = 7.621e-7` (`0.0068×`), `VH-zz-small = 1.171e-7` (`0.0010×`), `VH-bd-small = 1.066e-6` (`0.0095×`).

Thus speck suppression depends on local nodal positions inside the unit cell rather than global topological protection; both the centerline suppression and the off-center inversion persist across all 8 mesh/grid-offset configurations in `Suite 10`.

---

## 3. Distributed Disorder Ensembles (`Suites 3, 8a & 9`)

All ensembles use $L = 20a$ ($N_{\mathrm{rep}} = 24$ seeded realizations), except `dilute_*` ($L = 30a, N_{\mathrm{rep}} = 48$) and tapered `smooth_r` ($L = 40a$, $8a$ raised-cosine end tapers, $N_{\mathrm{rep}} = 16$, expanded to $N_{\mathrm{rep}} = 256$ for `W1` and `VH-zz-large` at $n_g = 4.38, \ell_x \in \{0.25a, 0.50a\}$). Across all Suites 2–10, every realization satisfies $|R_{\mathrm{tot}} + T_{\mathrm{tot}} - 1| \le 1.15\times 10^{-7}$ (global max in `s8/tapered_smooth_438/VH-zz-small/ell_1.00`, due to lead $\eta_{\mathrm{imag}} = 10^{-11}$) and Lorentz reciprocity $|S_{21} - S_{12}| \le 1.31\times 10^{-12}$ (global max in `s5/VH-zz-large/5.53/smooth_r_2.00`). All 24 realizations are strictly distinct in every fixed `gauss_edge` and `exp_edge` ensemble (`n_unique = 24/24`).

### 3.1 Four-Way Matched $n_g = 4.38$ (Direct Backscattering $\langle R_{\mathrm{intra}} \rangle / L$, units $a^{-1}$, Zero-Mean Roughness, Bloch-Resolved)

| Ensemble | `W1` | `VH-zz-large` (×W1) | `VH-zz-small` (×W1) | `VH-bd-small` (×W1) | `VH-zz-large` $\ell_B/a$ | `VH-bd-small` $\ell_B/a$ | `VH-bd-small` $\mathrm{leak}/L$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `radius_0.005` | `1.193e-5` | `7.493e-4` (`62.8×`) | `3.407e-4` (`28.6×`) | `5.339e-5` (`4.48×`) | `1,187` | `762` | `1.23e-3` |
| `pos_iso_0.005` | `3.259e-7` | `1.609e-3` (`4,936×`) | `1.064e-4` (`326×`) | `2.888e-4` (`886×`) | `581` | `981` | `7.19e-4` |
| `dipole_x_0.005` | `1.725e-7` | `2.292e-5` (`133×`) | `4.663e-5` (`270×`) | `6.354e-4` (`3,683×`) | `10,648` | `426` | `1.64e-3` |
| `gauss_edge_0.03` | `3.201e-5` | `7.673e-4` (`24.0×`) | `3.823e-4` (`11.9×`) | `1.551e-4` (`4.85×`) | `1,215` | `991` | `8.40e-4` |
| `gauss_edge_0.06` | `2.976e-5` | `8.416e-4` (`28.3×`) | `2.690e-4` (`9.04×`) | `3.156e-4` (`10.6×`) | `1,081` | `762` | `9.73e-4` |
| `gauss_edge_0.12` | `3.544e-5` | `1.806e-3` (`51.0×`) | `3.160e-4` (`8.92×`) | `3.552e-4` (`10.0×`) | `505` | `542` | `1.45e-3` |
| `gauss_edge_0.25` | `1.969e-5` | `3.594e-3` (`183×`) | `3.394e-4` (`17.2×`) | `8.665e-4` (`44.0×`) | `249` | `345` | `1.94e-3` |
| `gauss_edge_0.50` | `3.741e-6` | `3.591e-3` (`960×`) | `2.972e-4` (`79.4×`) | `7.377e-4` (`197×`) | `250` | `429` | `1.52e-3` |
| `exp_edge_0.03` | `2.712e-5` | `8.567e-4` (`31.6×`) | `6.372e-4` (`23.5×`) | `2.035e-4` (`7.50×`) | `1,091` | `479` | `1.83e-3` |
| `exp_edge_0.06` | `2.435e-5` | `1.262e-3` (`51.8×`) | `3.843e-4` (`15.8×`) | `2.651e-4` (`10.9×`) | `736` | `690` | `1.16e-3` |
| `exp_edge_0.12` | `2.586e-5` | `1.823e-3` (`70.5×`) | `3.758e-4` (`14.5×`) | `2.677e-4` (`10.4×`) | `509` | `821` | `9.30e-4` |
| `exp_edge_0.25` | `1.803e-5` | `1.754e-3` (`97.3×`) | `4.570e-4` (`25.3×`) | `5.726e-4` (`31.8×`) | `524` | `519` | `1.30e-3` |
| `exp_edge_0.50` | `2.226e-5` | `3.159e-3` (`142×`) | `4.328e-4` (`19.4×`) | `2.572e-4` (`11.6×`) | `288` | `495` | `1.71e-3` |
| `dilute_plug_0.02` | `1.878e-3` | `1.511e-3` (`0.804×`) | `1.716e-4` (`0.091×`) | `1.599e-5` (`0.0085×`) | `286` | `2,216` | `4.25e-4` |
| `dilute_r_0.02_0.03` | `9.838e-6` | `3.044e-5` (`3.09×`) | `7.650e-5` (`7.78×`) | `1.068e-5` (`1.09×`) | `16,208` | `3,431` | `2.72e-4` |

*(For `W1` at $n_g = 4.38$, $\ell_B = 83{,}801a \approx 35.2\,\mathrm{mm}$ for `radius_0.005` and $33{,}588a \approx 14.1\,\mathrm{mm}$ for `gauss_edge_0.06` at $a = 420\,\mathrm{nm}$, vs. $1{,}187a / 1{,}081a$ in `VH-zz-large`, $2{,}916a / 3{,}700a$ in `VH-zz-small`, and $762a / 762a$ in `VH-bd-small` — i.e., `110×` shorter $\ell_B$ for `VH-bd-small` `radius_0.005` despite `4.48×` direct $R_{\mathrm{intra}}/L$, because inter-mode scattering dominates.)*

### 3.2 Stationary-Process (`m = 0` Retained) Roughness Control at $n_g = 4.38$ (`Suite 9`, Bloch-Resolved)

| Ensemble | `W1` | `VH-zz-large` (×W1) | `VH-zz-small` (×W1) | `VH-bd-small` (×W1) | `VH-zz-large` $\ell_B/a$ | `VH-zz-small` $\ell_B/a$ |
|---|---:|---:|---:|---:|---:|---:|
| `gauss_edge_stat_0.03` | `2.939e-5` | `6.729e-4` (`22.9×`) | `2.057e-4` (`7.00×`) | `1.926e-4` (`6.55×`) | `1,218` | `4,846` |
| `gauss_edge_stat_0.06` | `3.407e-5` | `1.866e-3` (`54.8×`) | `4.218e-4` (`12.4×`) | `3.714e-4` (`10.9×`) | `471` | `2,353` |
| `gauss_edge_stat_0.12` | `3.933e-5` | `2.257e-3` (`57.4×`) | `5.473e-4` (`13.9×`) | `3.720e-4` (`9.46×`) | `389` | `1,811` |
| `gauss_edge_stat_0.25` | `2.592e-5` | `3.342e-3` (`129×`) | `5.661e-4` (`21.8×`) | `5.029e-4` (`19.4×`) | `257` | `1,751` |
| `gauss_edge_stat_0.50` | `2.872e-5` | `1.784e-3` (`62.1×`) | `1.226e-3` (`42.7×`) | `2.209e-4` (`7.69×`) | `449` | `796` |
| `exp_edge_stat_0.03` | `3.009e-5` | `1.093e-3` (`36.3×`) | `5.565e-4` (`18.5×`) | `2.091e-4` (`6.95×`) | `816` | `1,777` |
| `exp_edge_stat_0.06` | `3.160e-5` | `9.917e-4` (`31.4×`) | `4.641e-4` (`14.7×`) | `2.906e-4` (`9.20×`) | `872` | `2,137` |
| `exp_edge_stat_0.12` | `3.150e-5` | `1.549e-3` (`49.2×`) | `4.814e-4` (`15.3×`) | `3.584e-4` (`11.4×`) | `549` | `2,060` |
| `exp_edge_stat_0.25` | `2.926e-5` | `2.707e-3` (`92.5×`) | `6.475e-4` (`22.1×`) | `3.933e-4` (`13.4×`) | `323` | `1,523` |
| `exp_edge_stat_0.50` | `3.865e-5` | `2.257e-3` (`58.4×`) | `9.304e-4` (`24.1×`) | `3.878e-4` (`10.0×`) | `376` | `1,050` |

Comparing Section 3.1 and Section 3.2 explains the $\ell_c = 0.50a$ limit cleanly: zero-mean roughness collapses into $m=1$ rigid shifts (hitting `W1`'s `pos_iso` node at $n_g = 4.38$, so `VH-zz-large / W1 = 960×`), whereas stationary $m=0$-retained roughness converges to $m=0$ radius shifts (keeping `W1` flat at `2.87e-5`, so `VH-zz-large / W1 = 62.1×`, while raising `VH-zz-small` `5.96×` from `0.03a` to `0.50a`). Under **both** conventions, every VH waveguide remains strictly worse than `W1` at every $\ell_c$ (`6.55×–128.9×` stationary). A clean-environment regression check in `Suite 9` confirms `s3/matched_438/W1/radius_0.005` reproduces with `max|dR| = 0.0`, `max|dT| = 0.0`.

### 3.3 Strictly Single-Mode Three-Way Matched $n_g = 3.58$ ($n_{\mathrm{open}} = 1$, Zero Leakage)

| Ensemble | `W1` $\ell_B/a$ | `VH-zz-small` $\ell_B/a$ ($\ell_B/\ell_B^{\mathrm{W1}}$) | `VH-bd-small` $\ell_B/a$ ($\ell_B/\ell_B^{\mathrm{W1}}$) | Max $|\mathrm{leak}/L|$ (per sample) |
|---|---:|---:|---:|---:|
| `radius_0.005` | `113,037` | `4,792` (`0.042×`) | `14,294` (`0.126×`) | `2.2e-17` |
| `pos_iso_0.005` | `335,865` | `6,364` (`0.019×`) | `4,564` (`0.014×`) | `2.2e-17` |
| `dipole_x_0.005` | `131,390` | `10,151` (`0.077×`) | `3,747` (`0.029×`) | `2.2e-17` |
| `gauss_edge_0.06` | `60,145` | `5,707` (`0.095×`) | `4,976` (`0.083×`) | `1.1e-17` |
| `exp_edge_0.06` | `48,922` | `4,800` (`0.098×`) | `5,531` (`0.113×`) | `2.2e-17` |
| `dilute_plug_0.02` | `209.3` | **`7,040` (`33.6×`)** | **`4,567` (`21.8×`)** | `1.5e-17` |
| `smooth_r_2.00` (untap.) | `5,721,795` | `40,829` (`0.007×`) | `2,350` (`0.0004×`) | `2.2e-17` |

*(Stationary `m=0`-retained controls at $n_g = 3.58$, `Suite 9`: `gauss_edge_stat_0.06` gives `W1 = 51,684a`, `VH-zz-small = 4,808a` (`0.093×`), `VH-bd-small = 5,191a` (`0.100×`); `exp_edge_stat_0.06` gives `W1 = 69,607a`, `VH-zz-small = 3,658a` (`0.053×`), `VH-bd-small = 5,195a` (`0.075×`).)*

### 3.4 Dilute Plugged Holes vs. Independent-Scatterer Poisson Limit
Comparing exact coherent RGF attenuation $\ell_B^{-1}$ against the exact single-defect Poisson formula $\ell_{B,\mathrm{P}}^{-1} = -p_{\mathrm{eff}}\ln(1 - R_1)$ (using each ensemble's realized defect density $p_{\mathrm{eff}}$):
- **`ng = 4.38`**: `W1` `emp/Poisson = 0.940` ($p_{\mathrm{eff}}=0.0153, R_1=0.1306$), `VH-zz-small` `0.908` ($0.0250, 0.0076$), `VH-zz-large` `1.864` ($0.0160, 0.1107$), `VH-bd-small` `36.03` ($0.0174, 0.00072$; dominated by inter-mode scattering $\mathrm{leak}/L = 4.25\times 10^{-4}$).
- **`ng = 3.58`** ($n_{\mathrm{open}} = 1$): `W1` `0.784` ($R_1 = 0.2690$, coherent multiple-scattering suppression), `VH-zz-small` **`1.012`** ($R_1 = 0.0072$), `VH-bd-small` `1.832` ($R_1 = 0.0057$).

### 3.5 Tapered Smooth Longitudinal Radius Modulation (`Suite 8a`, $n = 256$ at $\ell_x = 0.25a, 0.50a$)
Replacing the abrupt end step of `Suite 3`'s untapered `smooth_r` with a smooth $8a$ raised-cosine taper ($L = 40a$, variance-weighted length $L_{\mathrm{eff}} = 30a$) eliminates the finite-length impedance-step floor. At $n_g = 3.58$ ($n_{\mathrm{open}} = 1$), `W1` drops **`23,245×`** from $\ell_x = 0.50a$ (`9.68e-6`) to $4.00a$ (`4.17e-10`), `VH-zz-small` drops `4,777×` (`1.36e-4` → `2.84e-8`), and `VH-bd-small` drops `45×` (`4.36e-4` → `9.63e-6`). At $n_g = 4.38$, expanding `W1` and `VH-zz-large` from $n = 16$ to **$n = 256$** realizations each (preserving the first 16 seeds) resolves the short-range comparison cleanly:
- **$\ell_x = 0.25a$ ($n = 256$ each):** `VH-zz-large` gives $\langle R_{\mathrm{intra}} \rangle / L = (1.569 \pm 0.096)\times 10^{-5}$ (median `1.052e-5`) vs. `W1` $(2.356 \pm 0.146)\times 10^{-5}$ (median `1.644e-5`), ratio **`0.666×`**, difference `-7.871e-6 ± 1.750e-6`, **Welch $t = -4.499$, $\mathrm{df} = 439.7$, two-sided $p = 8.76\times 10^{-6}$** (Mann–Whitney $U = 26{,}545$, $p = 2.01\times 10^{-4}$). **Important caveat:** in the finite supercell, `VH-zz-large` outer-wall leakage (`1.72e-4/a`) makes its total attenuation $\ell_B^{-1} = 1.884\times 10^{-4}$ **`8.0×` worse** than `W1` (`2.358e-5`).
- **$\ell_x = 0.50a$ ($n = 256$ each):** `VH-zz-large` gives $(1.869 \pm 0.112)\times 10^{-5}$ (median `1.366e-5`) vs. `W1` $(1.975 \pm 0.127)\times 10^{-5}$ (median `1.429e-5`), ratio **`0.946×`**, **Welch $t = -0.626$, $\mathrm{df} = 501.4$, $p = 0.531$** (Mann–Whitney $p = 0.919$) — statistically indistinguishable.
- **$\ell_x = 1.00a\text{–}4.00a$ ($n = 16$):** `W1` drops to `8.047e-6` ($1.00a$), `6.460e-8` ($2.00a$), and `1.144e-7` ($4.00a$), while `VH-zz-large` ($k_x = 0.891\pi/a$, $|\Delta k_{\mathrm{red}}| = 0.219\pi/a$) rises monotonically to `2.187e-5` (`2.72×`), `3.831e-5` (`593×`), and `9.142e-5` (`799×`; `4.89×` from `0.50a` to `4.00a`, `5.83×` from `0.25a` to `4.00a`).

*(Normalization disclosure for `run_smooth_tapered.py`: normalizing the flat $24a$ interior by `np.std(interior)` without subtracting the interior mean leaves mild finite-sample mean variance at long $\ell_x$: for `W1` $n_g = 4.38$, measured interior RMS spans `[0.00500a, 0.00560a]` at $\ell_x = 0.25a$, median `0.00517a` at $1.00a$, and median `0.00560a` (`[0.00500a, 0.01346a]`) at $4.00a$.)*

---

## 4. Born $\sigma^2$, DMPK Length Scaling, and Group-Index Exponents (`Suites 4 & 5`)

- **Born $\sigma^2$ scaling** (`radius`, $\sigma_r/a \in \{0.002, 0.005, 0.010, 0.020\}$ at $n_g = 4.38$): log-log OLS slopes of $\langle R_{\mathrm{intra}} \rangle / L$ vs. $\sigma_r$ are **`2.082`** (`W1`), **`2.118`** (`VH-zz-large`), **`2.124`** (`VH-zz-small`), and **`2.611`** (`VH-bd-small`, steepened at large $\sigma_r = 0.020a$ on $r_2 = 0.09a$ holes); the corresponding total-attenuation $\ell_B^{-1}$ slopes are `2.083`, `2.229`, `2.261`, and **`1.875`**.
- **DMPK length scaling** ($L \in \{10, 20, 40, 60\}a$ at $n_g = 4.38$, $\sigma = 0.010a$): `W1 rad010` yields $\ell_B^{-1} = \{5.40, 5.84, 5.18, 7.10\}\times 10^{-5}/a$ (ballistic $\langle R \rangle/L = \ell_B^{-1}$ to $< 0.6\%$); `VH-zz-large rad010` yields $\{3.33, 2.89, 2.77, 3.03\}\times 10^{-3}/a$ with $\langle R_{\mathrm{intra}} \rangle / L = \{2.83, 2.31, 2.16, 2.29\}\times 10^{-3}/a$. For `ged010` (`gauss_edge`, $\sigma = 0.010a, \ell_c = 0.06a$): `W1` yields $\ell_B^{-1} = \{5.52, 6.28, 5.57, 4.63\}\times 10^{-5}/a$ (ballistic $\langle R \rangle / L$ within $0.2\%$); `VH-zz-large` yields $\ell_B^{-1} = \{2.32, 1.41, 2.07, 1.97\}\times 10^{-3}/a$ with $\langle R_{\mathrm{intra}} \rangle / L = \{2.19, 1.28, 1.83, 1.73\}\times 10^{-3}/a$.
- **Group-index scaling** (`Suite 5`, Bloch-resolved, $\langle R_{\mathrm{intra}} \rangle / L \propto n_g^\alpha$ and $\ell_B^{-1} \propto n_g^{\alpha_B}$):
  - Zero-mean `gauss_edge_0.06`: $\alpha =$ **`3.104`** (`W1`; $\alpha_B = 3.107$), **`3.550`** (`VH-zz-large`; `3.612`), **`1.330`** (`VH-bd-small`; `2.914`).
  - Zero-mean `exp_edge_0.06`: $\alpha =$ **`2.440`** (`W1`; `2.442`), **`2.669`** (`VH-zz-large`; `2.736`), **`1.467`** (`VH-bd-small`; `3.586`).
  - Stationary `m=0`-retained control (`Suite 9`): `gauss_edge_stat_0.06` gives **`2.653`** (`W1`), **`1.791`** (`VH-zz-large`), **`1.438`** (`VH-bd-small`); `exp_edge_stat_0.06` gives **`3.165`**, **`3.130`**, **`2.258`**.
  - Total loss $\ell_B^{-1}$ in `VH-bd-small` across all four $n_g$ points (`3.58` single-mode → `7.63` dual-mode) scales as `n_g^2.69`–`n_g^6.15` (`radius_0.005`: `4.49`, `gauss_edge_0.06`: `2.91`, `exp_edge_0.06`: `3.59`, `smooth_r_2.00`: `6.15`), driven by the second folded mode turning on between $n_g = 3.58$ and $4.38$; restricted to $n_g \ge 4.38$, `gauss_edge_0.06` gives `α = 1.339` (`α_B = 1.338`) and `exp_edge_0.06` gives `α = 1.186` (`α_B = 1.688`).

---

## 5. Mesh Convergence, Grid-Offset Audit, and Resolution Limits (`Suites 6 & 10`)

### 5.1 Fixed-$n_g = 4.38$ Mesh Convergence (`Suite 6`, Bloch-Resolved)
Across $N_x \in \{14, 18, 22\}$ at the fixed $n_g = 4.38$ frequencies, defect-free Bloch `clean_T = 1.00000000` holds at every mesh, $k_x$ shifts by $\le 0.97\%$, $n_g$ by $\le 4.5\%$ (`14→18`: $\le 1.7\%$), and single-defect plugged-hole reflectance $R$ stays within `0.14%–3.41%` for `W1`, `VH-zz-large`, and `VH-zz-small`, and `6.9%–11.8%` for `VH-bd-small` (tiny absolute drift `7.21e-4 → 8.06e-4`):

| Waveguide | `plug` ($N_x=14 / 18 / 22$) | `k_x / pi` ($N_x=14 / 18 / 22$) | Dist. `gauss_edge_0.06` $R/L$ ($N_x=14 \to 18$) |
|---|---|---|---|
| `W1` | `0.1306 / 0.1319 / 0.1351` | `0.6527 / 0.6527 / 0.6530` | `2.738e-5 → 2.349e-5` (`0.86×`) |
| `VH-zz-large` | `0.1107 / 0.1099 / 0.1109` | `0.8905 / 0.8871 / 0.8819` | `9.185e-4 → 1.083e-3` (`1.18×`) |
| `VH-zz-small` | `0.0076 / 0.0077 / 0.0076` | `0.7553 / 0.7568 / 0.7552` | `2.577e-4 → 2.800e-4` (`1.09×`) |
| `VH-bd-small` | `0.00072 / 0.00077 / 0.00081` | `0.6784 / 0.6776 / 0.6739` | `2.258e-4 → 2.680e-4` (`1.19×`) |

Every distributed classification ranking (`W1` strictly lowest across `radius_0.005`, `pos_iso_0.005`, `gauss_edge_0.06`) is preserved at both $N_x = 14$ and $N_x = 18$ (minimum VH/W1 ratio `2.69×` at $N_x = 14$ and `6.70×` at $N_x = 18$, both in `VH-bd-small` `radius_0.005`).

### 5.2 Mesh-Refinement & Grid-Offset Limit for Small Single-Hole Perturbations (`Suite 10`)
**Resolution limit:** Although Farjadpour subpixel smoothing is $C^1$-smooth on a *fixed* grid (yielding clean $R \propto d^2$ Born scaling on that grid), shifting or resizing a single isolated hole by $\le 0.020a\text{–}0.050a$ ($\le 0.28\text{–}0.70$ grid cells at $N_x = 14$) produces $O(\Delta x^2)$ boundary-discretization shifts in the reflection amplitude that dominate whenever $|r|$ is small or near an accidental destructive-interference zero. Consequently, **the small single-hole ratios previously reported in Sections 2(c) and 2(d) are not converged on tractable grids ($N_x \le 32$) and are withdrawn.**

| Grid / offset | `zzs/W1` `dy=0.020a` (`3.58`) | `bds/W1` `dr=-0.020a` (`3.58`) | `bds/W1` `dr=+0.050a` (`3.58`) | `zzl/W1` `dr=+0.020a` (`4.38`) | `W1` `dy=0.005a` (`4.38`) | `plug` `zzl,zzs,bds / W1` (`4.38`) | `air_x05_y030` `zzl/W1` (`4.38`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `N14, s=0` | `0.17` | `0.39` | `0.044` | `0.048` | `5.83e-9` | `0.848, 0.058, 0.0055` | `17.1×` |
| `N14, dx/4` | `2.50` | `0.55` | `0.395` | `2.00` | `7.87e-8` | `0.893, 0.066, 0.0050` | `29.7×` |
| `N14, (dx/4,dy/4)` | `1.08` | `0.73` | `0.506` | `1.82` | `4.20e-8` | `0.938, 0.070, 0.0052` | `62.0×` |
| `N14, (dx/2,dy/2)` | `8.62` | `0.52` | `0.654` | `1.28` | `3.06e-10` | `0.923, 0.073, 0.0059` | `42.9×` |
| `N18, s=0` | `1.49` | `1.14` | `0.001` | `0.006` | `5.37e-7` | `0.833, 0.059, 0.0059` | `85.2×` |
| `N22, s=0` | `0.85` | `5.25` | `0.424` | `0.022` | `4.46e-8` | `0.821, 0.057, 0.0060` | `78.0×` |
| `N28, s=0` | `1.14` | `0.37` | `6.85` | `0.057` | `2.97e-8` | `0.867, 0.053, 0.0071` | `117.8×` |
| `N32, s=0` | `1.61` | `0.29` | `7.50` | `0.106` | `1.13e-7` | `0.845, 0.053, 0.0075` | `148.3×` |

By contrast, **macroscopic defects (`plug` at $n_g = 4.38$, `air_x05`/`hi_x05` centerline suppression and off-center inversion) and distributed multi-hole ensembles remain robust** across grids and offsets (`Suite 10c`, same 12 realizations at $N_x = 14$ across `s=0`, `dx/4`, and `(dx/4, dy/4)`: minimum `VH/W1` stays `5.74×–6.46×` for `radius_0.005`, `70.3×–225×` for `pos_iso_0.005`, and `6.54×–12.7×` for `gauss_edge_0.06`). Note that `W1`'s tiny `pos_iso_0.005` value at $n_g = 4.38$ moves from `5.23e-7` to `1.48e-6` under `dx/4`, so exact large ratios like `4,936×` reflect proximity to a `W1` node while the `W1 < VH` ordering holds by `>= 70×`. Also note that at $n_g = 3.58$, `VH-bd-small` `plug/W1` varies across `0.0029–0.163` (`N14–N32`) and `VH-zz-small` `plug_2nd/W1` drifts from `0.441` (`N14`) to `1.137` (`N32`), so our quantitative single-hole plug claims emphasize the converged $n_g = 4.38$ benchmarks.

---

## 6. Scope Boundaries and What Remains Open in `PC-14783`

This is a **partial result** for `PC-14783`. What it **does** establish is a complete, mesh-checked, full-wave 2D TE classification across all fabrication-defect classes for one canonical 220 nm SOI slab design (`W1` $r=0.30a$ vs. honeycomb VPC $(0.25a, 0.09a)$) at matched $n_g \in [3.58, 7.63]$. What remains **open**:
1. Full **3D vectorial Maxwell** simulations (vertical sidewall tilt, bottom-oxide / air-bridge asymmetry, and out-of-plane radiation loss above the light line, including the `VH-bd-small` folded mode).
2. **Experimental calibration** to SEM-measured hole-edge roughness statistics $(r, \sigma_r, \sigma_p, \sigma_e, \ell_c)$ and deep slow-light regimes ($n_g = 15\text{–}100$, e.g. Rosiek et al. 2023). Note that `VH-zz-large`'s $0.07735a$ ($\approx 32.5\,\mathrm{nm}$ at $a=420\,\mathrm{nm}$) inter-hole gap is near practical foundry limits.
3. Systematic **inverse-design / topology-optimized** VPC vs. `W1` comparisons (cf. Thompson et al. 2026) and triangular-hole VPC geometries (Shalaev et al. 2019, He et al. 2019, Arregui et al. 2021).

---

## Appendix A: Forensic Audit of Legacy Prototype (`legacy/solve.py`) and 5 Archived Shards

The original `PC-14783` exploratory script (`legacy/solve.py`, `1,386` B, SHA-256 `f18f52280cb1...`) evaluated unit-variance-normalized 1D FFT power spectra of length $N = 16{,}384$ at two illustrative wavenumbers $k_{\mathrm{iv}} = 2\pi/3$ and $k_{\mathrm{ref}} = 0.5$ across 5 tasks (`results_0.json`–`results_4.json`, $8{,}192$ samples each, $64$ correlation lengths $\ell \in [0.05, 15.0]$, $128$ replicates per $\ell$; zero NaN/Inf). Full audit metrics are stored in `data/suite7_legacy_solve_audit.json.gz`.

- All 5 shards match their exact discrete periodic unit-variance analytic PSDs within pure Gaussian sampling noise ($\max|z| \le 3.13$ across all $640$ cells).
- **Documented limitations explaining why `solve.py` cannot answer `PC-14783`:**
  1. `k0 = int(k*N/(2*np.pi))` truncates instead of rounding (`k0_ref = 1303` vs. nearest `1304`, error `3.06e-4`).
  2. Unit-variance normalization (`v /= sqrt(mean(v**2))`) erases the physical $p = 0.002$ ($500\times$) variance reduction of dilute defects (`id=4`, where $E[N_{\mathrm{def}}] = 32.768 \pm 5.719$, $P(N_{\mathrm{def}}=0) = 5.88\times 10^{-15}$), collapsing `id=4` to white noise (`ratio = 1.00`).
  3. Most fundamentally, the 1D PSD proxy omits Bloch-mode sidewall field overlaps, true guided wavevectors $k_x(\omega)$, group-index scaling $n_g^\alpha$, sublattice asymmetry, perimeter-vs-longitudinal correlation geometry, Fano cavity resonances, and inter-mode scattering. For example, `id=1` predicts a `12.27×` ratio at $k = 2\pi/3$ vs. $0.5$, whereas 2D TE `dipole_x` gives `133×`–`3,683×` at $n_g = 4.38$ (`12.9×`–`34.9×` at $n_g = 3.58$); and `id=2` at $\ell = 2.0$ predicts `1.70e-4` (`5,900×` VH advantage), whereas actual tapered 2D TE `smooth_r_2.00` gives `149×`–`1,790×` VH **disadvantage**.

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
