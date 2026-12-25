# Full-Wave 2D TE Classification of Fabrication-Defect Backscattering in Valley-Hall vs. Trivial W1 Photonic-Crystal Waveguides (`PC-14783`)

## Summary of Main Finding

We present a reproducible, exact full-wave 2D transverse-electric (TE, $H_z$) finite-difference frequency-domain / recursive Green's function (RGF) scattering-matrix comparison of **three canonical valley-Hall (VH) photonic-crystal slab waveguides** against a **matched topologically trivial `W1` line-defect waveguide** fabricated in the **same 220 nm SOI effective-index slab** ($n_{\mathrm{eff}} = 2.83$, $\varepsilon_{\mathrm{Si}} = 8.0089$, air holes $\varepsilon_{\mathrm{air}} = 1.0$, common lattice constant $a$; at $a = 420\,\mathrm{nm}$, $a/\lambda \approx 0.271 \leftrightarrow \lambda \approx 1550\,\mathrm{nm}$ and $\sigma = 0.005a \approx 2.1\,\mathrm{nm}$). All four guides operate strictly **below the air light line** ($\omega a / (2\pi c) < k_x a / (2\pi)$) and are compared at **exact matched group index** ($n_g = 4.380$ four-way; strictly single-mode $n_{\mathrm{open}} = 1$ three-way at $n_g = 3.580$; and swept across $n_g \in [3.58, 7.63]$).

**Answer to `PC-14783` for this slab design (`W1` $r=0.30a$ vs. honeycomb VPC $(r_1, r_2) = (0.25a, 0.09a)$):**

1. **No uniform continuous distributed fabrication disorder tested gives weaker backscattering in any of the three valley-Hall interfaces than in `W1` at matched $n_g$ — and dilute radius errors are also worse — though short-range tapered longitudinal modulation favors `VH-zz-large` at $\ell_x = 0.25a$.**
   - Across equal-RMS hole-radius disorder (`radius_0.005`), isotropic hole-position disorder (`pos_iso_0.005`), dipole-correlated relative $x$-displacement (`dipole_x_0.005`), and corrected zero-mean Gaussian and exponential perimeter sidewall roughness ($\sigma_e = 0.008a$, $\ell_c/a \in [0.03, 0.50]$), all three valley-Hall guides backscatter **`7.90×` to `4,930×` more strongly** in $\langle R_{\mathrm{intra}} \rangle / L$ than `W1` (still **`3.95×` to `2,465×` worse** after dividing by the $2\times$ higher core hole count in honeycomb VPCs: $12$ vs. $6$ holes/cell). An independent stationary periodic roughness control retaining the $m=0$ angular mean (`Suite 9`, analytical ensemble RMS $= 0.008a$) likewise remains **`7.00×` to `128.7×` worse** than `W1` (`3.50×` to `64.4×` per core hole).
   - Dilute nearest-hole radius errors (`dilute_r_0.02_0.03`, $p = 0.02, \sigma_r = 0.03a$ at $n_g = 4.38$) are also worse in all three VH guides, spanning **`2.93×` (`VH-zz-large`), `7.78×` (`VH-zz-small`), and `17.1×` (`VH-bd-small`)**.
   - Under smoothly tapered longitudinal radius modulation (`Suite 8a`, $L = 40a$, $8a$ raised-cosine tapers), ratios span **`0.608×` to `23,107×`**: **`VH-zz-large` beats `W1` at $\ell_x = 0.25a$ (`0.608×`)**, is comparable at $\ell_x = 0.50a$ (`1.09×`), and is `2.71×` at $\ell_x = 1.00a$ before rising to `596×` ($\ell_x = 2.00a$) and `796×` ($\ell_x = 4.00a$); `VH-zz-small` and `VH-bd-small` remain `8.68×` to `23,107×` worse at all tested $\ell_x$.
2. **Valley-Hall waveguides outperform `W1` on several specific localized geometric/modal-overlap cases (not universal topological protection):**
   - **Plugged (missing) nearest-to-interface small hole** (`r_2 = 0.09a` vs. `W1` `r = 0.30a`, area ratio $11.1\times$): `VH-zz-small` reduces single-defect reflectance by **`17×`** at $n_g = 4.38$ (`0.0076` vs. `0.1306`) and **`37×`** at $n_g = 3.58$ (`0.0072` vs. `0.2690`), giving an **`11.6×`** ($n_g = 4.38$) to **`33.6×`** ($n_g = 3.58$) longer dilute-plug mean free path $\ell_B$ at $p = 0.02/\text{cell}$. Plugging the *second-sublattice large hole* (`r_1 = 0.25a`) removes the advantage at $n_g = 4.38$ (`0.96×` in `VH-zz-small`, `0.85×` in `VH-bd-small`), though at $n_g = 3.58$ both stay `< 1×` (`0.44×`, `0.23×`) because `W1` sits near its plug Fano peak (`R = 0.2690`).
   - **Centerline dielectric/air specks** ($r_s = 0.08a$ at $y = L_y/2$): `VH-zz-large` suppresses $R$ by **`552×`–`234,000×`** at $n_g = 4.38$ (`1.24e-7` vs. `5.83e-3` for `speck_air_x05`), but shifting the identical speck $0.30a$ ($126\,\mathrm{nm}$) off-center at $x = 0.5a$ **inverts** the ranking (`air_x05_y030`: **`17.4×` worse**; `hi_x05_y030`: **`76.5×` worse**), while $x = 0.0a, y = +0.30a$ stays `< 1×` (`0.0036×` air, `0.0071×` high-$\varepsilon$). This echoes the non-universality result of Hu et al. (`arXiv:2610.02758`).
   - **Additional single-defect regimes at $n_g = 3.58$ (`Suite 2`):** small $y$-shifts of the nearest hole reflect less in `VH-zz-small` (**`0.166×` to `0.638×`** for $\delta y \in [0.002a, 0.020a]$, flipping to `2.91×` at $0.050a$), and nearest-hole radius errors reflect less in `VH-bd-small` (**`0.387×` to `0.981×`** for $|\delta r| \le 0.020a$, and **`0.044×`** at $\delta r = +0.050a$, flipping to `1.49×` at $-0.050a$; `dy = 0.050a` is `0.754×`). At $n_g = 4.38$, `VH-zz-large` also dips below `W1` near its destructive-interference zero (`dr_+0.010`: `0.832×`; `dr_+0.020`: `0.0238×`).
3. **Non-perturbative & correlation-length findings (revised after fixing sidewall-roughness normalization):**
   - **Single-defect Fano resonances:** Plugging one nearest hole produces near-total reflection **$R = 0.9833$** in `W1` ($f = 0.2750, n_g = 3.79$) and **$R = 0.9993$** in `VH-zz-large` ($f = 0.2780, n_g = 3.96$), whereas `VH-zz-small` stays $\le 0.0076$ across $f \in [0.268, 0.282]$.
   - **Revised perimeter sidewall-roughness $\ell_c$ dependence (prior `14×–95×` claim withdrawn):** After fixing `build_core_disordered` to remove the angular mean prior to scaling by `np.std(dr_arr)`, the spurious `14×–95×` increase disappears completely. Over $\ell_c: 0.03a \to 0.50a$ at $n_g = 4.38$ (zero-mean per-hole roughness, which collapses to pure $m=1$ rigid shift at $\ell_c \gg r$), `gauss_edge` **decreases `8.6×` (`0.12×`) in `W1`**, decreases slightly in `VH-zz-small` (`0.78×`), and increases modestly in `VH-zz-large` (`4.68×`) and `VH-bd-small` (`3.61×`); `exp_edge` shifts by `0.68×` (`VH-zz-small`), `0.82×` (`W1`), `0.85×` (`VH-bd-small`), and `3.68×` (`VH-zz-large`). Under the stationary `m=0`-retained control (`Suite 9`, converging to $m=0$ radius fluctuation at $\ell_c \gg r$), `gauss_edge_stat` is flat in `W1` (`0.98×`) and increases `2.59×`–`5.96×` across the three VH guides (`exp_edge_stat`: `1.28×`–`2.07×`).
   - **Longitudinal correlation trend near the glide crossing:** Under smoothly tapered longitudinal radius modulation ($L = 40a$, $8a$ raised-cosine tapers), `W1` at $n_g = 3.58$ ($k_x = 0.594\pi/a$, $|\Delta k_{\mathrm{red}}| = 0.813\pi/a$) drops **`23,245×`** from $\ell_x = 0.50a$ to $4.00a$ (`9.68e-6` → `4.17e-10`), whereas `VH-zz-large` at $n_g = 4.38$ ($k_x = 0.891\pi/a$, $|\Delta k_{\mathrm{red}}| = 0.219\pi/a$) **increases `5.74×`** from $\ell_x = 0.50a$ to $4.00a$ (`1.59e-5` → `9.11e-5`; `5.63×` from $0.25a$ to $4.00a$) because the glide-folded zone-edge crossing places $\Delta k_{\mathrm{red}}$ inside the smooth-disorder passband.
   - **Destructive-interference $\delta r$ zero in `VH-zz-large`:** At $n_g = 4.38$, a single nearest-hole enlargement exhibits a sharp parabolic dip at $\delta r \approx +0.020a$ (`R = 1.55e-6`, `0.024×` of `W1`), without translating into distributed-disorder protection (`radius_0.005` remains `62.3×` worse than `W1`).

---

## Complete Defect Classification Table (Matched to `W1` at Equal Process RMS)

Ratios are direct backscattering $\langle R_{\mathrm{intra}} \rangle / L$ (distributed) or reflected power $R$ (single defect) divided by the matched `W1` value (`< 1`: VH tolerates **better**; `~ 1`: **comparable**; `> 1`: VH tolerates **worse**). Total attenuation $\ell_B^{-1} = \langle -\ln T_{\mathrm{intra}} \rangle / L$ is reported separately whenever inter-mode leakage is non-zero (`VH-bd-small` at $n_g \ge 4.38$; `VH-zz-large` weak outer-wall coupling $\sim 10^{-4}/a$).

| Defect class | Operating point | `VH-zz-large / W1` | `VH-zz-small / W1` | `VH-bd-small / W1` | Physical origin |
|---|---|---|---|---|---|
| Uncorrelated hole radius ($\sigma_r = 0.005a$) | $n_g = 4.38$ | **Worse** (`62.3×`) | **Worse** (`28.6×`) | **Worse** (`43.7×`; $\ell_B$ `329×` shorter) | Higher sidewall field overlap + $2\times$ core holes |
| Uncorrelated hole radius ($\sigma_r = 0.005a$) | $n_g = 3.58$ ($n_{\mathrm{open}}=1$) | — | **Worse** (`23.5×`) | **Worse** (`7.90×`) | Pure single-mode; no inter-mode loss |
| Isotropic hole position ($\sigma_p = 0.005a$) | $n_g = 4.38$ | **Worse** (`4,930×`*) | **Worse** (`326×`*) | **Worse** (`2,014×`*) | *`W1` sits near a `pos_iso` node at $n_g=4.38$; at $3.58$ still `52.6×`/`73.3×` worse |
| Dipole relative $x$-displacement ($\sigma_p = 0.005a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`133×`) | **Worse** (`270×` / `12.9×`) | **Worse** (`3,527×` / `34.9×`) | Glide-symmetry breaking & near-hole $\nabla\varepsilon$ overlap |
| Gaussian roughness, zero-mean ($\sigma_e=0.008a, \ell_c=0.06a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`28.3×`) | **Worse** (`9.04×` / `10.5×`) | **Worse** (`16.6×` / `12.0×`) | High field on etched air-hole sidewalls |
| Gaussian roughness, zero-mean ($\sigma_e=0.008a, \ell_c=0.50a$) | $n_g = 4.38$ | **Worse** (`953×`*) | **Worse** (`79.4×`) | **Worse** (`401×`*) | *Pure $m=1$ limit hits `W1` `pos_iso` node (`stat`: `62.4×`, `42.7×`, `43.7×`) |
| Exponential roughness, zero-mean ($\sigma_e=0.008a, \ell_c=0.06a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`51.7×`) | **Worse** (`15.8×` / `10.2×`) | **Worse** (`19.7×` / `8.82×`) | Lorentzian tail feeds low-$m$ harmonics |
| Exponential roughness, zero-mean ($\sigma_e=0.008a, \ell_c=0.50a$) | $n_g = 4.38$ | **Worse** (`142×`) | **Worse** (`19.4×`) | **Worse** (`30.1×`) | High $m=1$ weight (`stat`: `58.2×`, `24.1×`, `39.9×`) |
| Dilute radius errors ($p=0.02, \sigma_r=0.03a$) | $n_g = 4.38$ | **Worse** (`2.93×`) | **Worse** (`7.78×`) | **Worse** (`17.1×`) | Stronger fractional $\sigma_r/r_2$ on small holes |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=0.25a$) | $n_g = 4.38$ | **Better** (`0.608×`) | **Worse** (`8.68×`) | **Worse** (`158×`) | Short-range $\ell_x$ still couples strongly in `W1` |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=0.50a$) | $n_g = 4.38$ / $3.58$ | **Comparable** (`1.09×`) | **Worse** (`14.7×` / `14.0×`) | **Worse** (`219×` / `45.0×`) | Crossover near $\ell_x \approx 0.45a$ for `VH-zz-large` |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=1.00a$) | $n_g = 4.38$ | **Worse** (`2.71×`) | **Worse** (`187×`) | **Worse** (`366×`) | `W1` begins entering smooth-disorder stopband |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=2.0a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`596×`) | **Worse** (`478×` / `149×`) | **Worse** (`19,707×` / `1,790×`) | Larger $|\Delta k_{\mathrm{red}}|$ in `W1` than VH at matched $n_g$ |
| Tapered smooth longitudinal $\delta r$ ($\ell_x=4.0a$) | $n_g = 4.38$ / $3.58$ | **Worse** (`796×`) | **Worse** (`20.9×` / `68.1×`) | **Worse** (`8,445×` / `23,107×`) | `W1` drops `23,245×` at `3.58` ($\ell_x=0.5\to 4a$) |
| Single nearest-hole $\delta y \in [0.002a, 0.020a]$ | $n_g = 3.58$ ($n_{\mathrm{open}}=1$) | — | **Better** (`0.166×–0.638×`) | **Worse** (`1.73×–2.95×`) | Local overlap at $n_g=3.58$; flips to `2.91×` at `0.05a` |
| Single nearest-hole $|\delta r| \le 0.020a$ | $n_g = 3.58$ ($n_{\mathrm{open}}=1$) | — | **Worse** (`3.07×–30.1×`) | **Better** (`0.387×–0.981×`) | Single-hole regime (`+0.05a`: `0.044×`; `-0.05a`: `1.49×`) |
| Single plugged nearest hole | $n_g = 4.38$ / $3.58$ | **Comparable** (`0.91×`) | **Better** (`0.058×` / `0.027×`) | **Better** (`0.183×` / `0.021×`) | Geometric: small hole $r_2=0.09a$ vs. $0.30a$ |
| Single plugged 2nd-sublattice hole | $n_g = 4.38$ / $3.58$ | **Better** (`0.00048×`, $r_2$) | **Comparable** (`0.96×`) / `0.44×` | **Comparable** (`0.85×`) / `0.23×` | Reverses at `4.38`; `W1` near Fano peak at `3.58` |
| Dilute plugged nearest hole ($p=0.02$) | $n_g = 4.38$ / $3.58$ | **Comparable** `R/L` (`0.81×`); **Worse** $\ell_B$ (`0.56×`) | **Better** (`11.6×` / `33.6×` $\ell_B$) | **Better** at `3.58` (`21.8×` $\ell_B$); **Comparable** $\ell_B$ at `4.38` (`1.27×`) | Small $r_2$ cross-section; 2nd-mode loss at `4.38` |
| Single hole $\delta r = +0.020a$ (nearest) | $n_g = 4.38$ | **Better** (`0.024×`) | **Worse** (`25.7×`) | **Worse** (`101×`) | Narrow destructive-interference zero near $+0.0195a$ |
| Centerline speck (`air`, `x=0.5a`, $r_s=0.08a$) | $n_g = 4.38$ | **Better** (`2.13e-5×`) | **Better** (`0.124×`) | **Worse** (`1.37×`) | Local modal node on symmetry plane |
| Off-center speck (`air`, `x=0.5a, y=+0.30a`) | $n_g = 4.38$ | **Worse** (`17.4×`) | **Worse** (`4.96×`) | **Worse** (`51.7×`) | Leaves nodal plane; **non-topological** |
| Off-center speck (`hi`, `x=0.5a, y=+0.30a`) | $n_g = 4.38$ | **Worse** (`76.5×`) | **Worse** (`21.0×`) | **Worse** (`53.8×`) | Leaves nodal plane; **non-topological** |
| Off-center speck (`air`, `x=0.0a, y=+0.30a`) | $n_g = 4.38$ | **Better** (`0.0036×`) | **Comparable** (`0.97×`) | **Better** (`0.199×`) | Strong phase-point dependence inside unit cell |
| Off-center speck (`hi`, `x=0.0a, y=+0.30a`) | $n_g = 4.38$ | **Better** (`0.0071×`) | **Better** (`0.0010×`) | **Better** (`0.213×`) | Strong phase-point dependence inside unit cell |

*Note on hole density:* Per unit cell of length $a$, the perturbed core ($|y - L_y/2| \le 2.6a$) contains $6$ holes in `W1` and $12$ holes in each honeycomb VPC. Dividing any uniform distributed VH/W1 ratio above by $2$ yields the per-hole comparison; every uniform continuous `Worse` classification remains strictly `Worse` (`3.95×` to `2,465×` zero-mean; `3.50×` to `64.4×` stationary).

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

Lead self-energies $\Sigma_L, \Sigma_R$ are computed via exact Schur-complement unit-cell reduction followed by Lopez Sancho et al. (1985) decimation ($\eta_{\mathrm{imag}} = 10^{-11}$), and the multi-mode Fisher–Lee (1981) scattering matrix $(S_{LL}, S_{RL})$ is computed by exact column-by-column recursive Green's function recursion. Every device is flanked by 1 clean buffer cell on each end; disorder is restricted to the core $|y - L_y/2| \le 2.6a$ so outer-wall modes in `VH-zz-large` ($n_g \ge 4.38$) stay exponentially decoupled ($\mathrm{leak}/L \sim 10^{-4}/a$).

**Sidewall-roughness normalization (Revision 1 fix):** Each rough hole perimeter is sampled on $M = 64$ uniform angles with Gaussian ($e^{-\frac{1}{4}(\ell_c q)^2}$) or exponential ($[1 + (\ell_c q)^2]^{-1/2}$) Fourier filtering at arc-length wavenumber $q = m / r$. In the original submission, dividing by `np.std(dr_arr)` without removing the angular mean (`m = 0`) blew up the retained DC offset whenever $\ell_c \gtrsim r$ (for $r = 0.09a$, median RMS reached $0.037a$ at $\ell_c = 0.25a$ and $11.6a$ at $\ell_c = 0.50a$, collapsing all 24 `gauss_edge_0.50` realizations in each VH guide to a single saturated reflectance). `run_study.py` now enforces:
- **Primary convention (`gauss_edge`, `exp_edge`, Suites 3–6):** `filt[0] = 0.0`, `dr_arr -= np.mean(dr_arr)`, then `dr_arr *= sigma / np.std(dr_arr)`, guaranteeing `mean(dr) = 0` and exact `RMS(dr) = sigma` on every single hole (`Suite 9` audit: `max|mean| = 8.67e-19a`, `max|RMS - sigma| = 3.47e-18a`, `min r_loc = 0.0614a`). As $\ell_c \gg 2\pi r$, this pure zero-mean roughness converges to an $m=1$ rigid center shift of amplitude $\sqrt{2}\,\sigma$.
- **Stationary sensitivity control (`gauss_edge_stat`, `exp_edge_stat`, Suite 9):** retains $m = 0$ and scales the filter analytically (`filt *= sigma / sqrt(mean(filt**2))`) with **no** per-hole sample-`std` division, giving exact ensemble RMS $E[\delta r^2]^{1/2} = \sigma$ (empirical audit within $4.9\%$, `min r_loc = 0.0545a`). As $\ell_c \gg 2\pi r$, this converges to an $m=0$ radius fluctuation ($\sigma_r = \sigma$).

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

At $n_g = 3.58$, all three operating waveguides (`W1`, `VH-zz-small`, `VH-bd-small`) have **`n_open = 1`** (strictly single-mode, zero wall modes, zero folded modes; per-realization $|\mathrm{leak}/L| \le 2.22\times 10^{-17}$ across all `Suite 3` ensembles). At $n_g = 4.38$, `VH-bd-small` enters its dual-mode regime ($k_x = 0.678\pi/a$ plus a second folded small-$k$ mode inside the 3D light cone), allowing direct quantification of inter-mode scattering analogous to out-of-plane radiative loss (cf. Rosiek et al. 2023).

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

Fine scan around the `VH-zz-large` $\delta r$ dip (`Suite 8c`, $n_g = 4.38$): `+0.010: 1.384e-5`, `+0.014: 1.003e-5`, `+0.016: 5.786e-6`, `+0.018: 2.074e-6`, `+0.020: 1.545e-6`, `+0.022: 7.676e-6`, `+0.025: 3.876e-5`, `+0.030: 1.929e-4` — a clear parabolic zero-crossing near $\delta r \approx +0.0195a$.

### 2.2 Single-Defect Regimes Where VH Reflects Less Than `W1` at $n_g = 3.58$ ($n_{\mathrm{open}} = 1$)
Beyond plugged nearest holes (`VH-zz-small`: `0.0072` vs. `0.2690`, `0.0267×`; `VH-bd-small`: `0.0057`, `0.0213×`) and 2nd-sublattice plugs (`VH-zz-small`: `0.1186`, `0.441×`; `VH-bd-small`: `0.0626`, `0.233×`, boosted by `W1` sitting near its Fano peak), `Suite 2` at $n_g = 3.58$ also shows:
- **`VH-zz-small` nearest-hole $y$-shifts:** `dy_0.002` (`0.471×`), `dy_0.005` (`0.496×`), `dy_0.010` (`0.638×`), `dy_0.020` (`0.166×`); flips worse at `dy_0.050` (`2.91×`).
- **`VH-bd-small` nearest-hole radius errors:** `dr_-0.020` (`0.387×`), `dr_-0.010` (`0.544×`), `dr_-0.005` (`0.627×`), `dr_-0.002` (`0.704×`), `dr_+0.002` (`0.885×`), `dr_+0.005` (`0.939×`), `dr_+0.010` (`0.981×`), `dr_+0.020` (`0.681×`), and `dr_+0.050` (`0.044×`); flips worse at `dr_-0.050` (`1.49×`). Also `dy_0.050` is `0.754×` (while `dy_0.002..0.020` are `1.73×–2.95×` worse).
- All `dx` shifts at $n_g = 3.58$ remain strictly worse in both VH guides (`9.44×–26.9×` in `VH-zz-small`, `3.43×–9.40×` in `VH-bd-small`).

### 2.3 Non-Perturbative Plugged-Hole Fano Resonances
Sweeping frequency across each band reveals dramatic cavity-mediated Fano reflection peaks from a single plugged hole:
- **`W1`**: $R_{\max} = \mathbf{0.9833}$ at $f = 0.2750$ ($n_g = 3.79$), vs. $R_{\min} = 0.0320$ at $f = 0.2810$.
- **`VH-zz-large`**: $R_{\max} = \mathbf{0.9993}$ at $f = 0.2780$ ($n_g = 3.96$), vs. $R_{\min} = 0.0355$ at $f = 0.2560$.
- **`VH-bd-small`**: $R_{\max} = 0.1599$ at $f = 0.2790$ ($n_g = 10.54$), vs. $R_{\min} = 4.99\times 10^{-4}$ at $f = 0.2620$.
- **`VH-zz-small`**: $R_{\max} = 0.0076$ at $f = 0.2700$ ($n_g = 4.07$), vs. $R_{\min} = 0.0069$ at $f = 0.2820$.

### 2.4 Centerline vs. Off-Center Equal-Area Dielectric Specks ($r_s = 0.08a, n_g = 4.38$)
At the interface centerline ($y = L_y/2$), `VH-zz-large` suppresses `speck_air_x05` by $47{,}000\times$ (`1.243e-7` vs. `5.831e-3`) and `speck_hi_x05` ($\Delta\varepsilon = +2.0$) by $552\times$ (`1.958e-7` vs. `1.080e-4`). Moving the identical speck to $y = L_y/2 + 0.30a$ gives:
- `air_x05_y030`: `W1 = 1.689e-4`, **`VH-zz-large = 2.932e-3` (`17.4×` worse)**, `VH-zz-small = 8.378e-4` (`4.96×`), `VH-bd-small = 8.726e-3` (`51.7×`).
- `hi_x05_y030`: `W1 = 6.089e-7`, **`VH-zz-large = 4.656e-5` (`76.5×` worse)**, `VH-zz-small = 1.281e-5` (`21.0×`), `VH-bd-small = 3.273e-5` (`53.8×`).
- `air_x00_y030`: `W1 = 5.905e-3`, `VH-zz-large = 2.122e-5` (`0.0036×`), `VH-zz-small = 5.740e-3` (`0.97×`), `VH-bd-small = 1.178e-3` (`0.20×`).
- `hi_x00_y030`: `W1 = 1.119e-4`, `VH-zz-large = 7.913e-7` (`0.0071×`), `VH-zz-small = 1.171e-7` (`0.0010×`), `VH-bd-small = 2.384e-5` (`0.21×`).

Thus speck suppression depends on local nodal positions inside the unit cell rather than global topological protection.

---

## 3. Distributed Disorder Ensembles (`Suites 3, 8a & 9`)

All ensembles use $L = 20a$ ($N_{\mathrm{rep}} = 24$ seeded realizations), except `dilute_*` ($L = 30a, N_{\mathrm{rep}} = 48$) and tapered `smooth_r` ($L = 40a$, $8a$ raised-cosine end tapers, $N_{\mathrm{rep}} = 16$). Across all Suites 2–9, every realization satisfies $|R_{\mathrm{tot}} + T_{\mathrm{tot}} - 1| \le 1.15\times 10^{-7}$ (global max in `s8/tapered_smooth_438/VH-zz-small/ell_1.00`, due to lead $\eta_{\mathrm{imag}} = 10^{-11}$) and Lorentz reciprocity $|S_{21} - S_{12}| \le 2.34\times 10^{-12}$ (global max in `s5/VH-zz-large/5.53/gauss_edge_0.06`). All 24 realizations are strictly distinct in every fixed `gauss_edge` and `exp_edge` ensemble (`n_unique = 24/24`).

### 3.1 Four-Way Matched $n_g = 4.38$ (Direct Backscattering $\langle R_{\mathrm{intra}} \rangle / L$, units $a^{-1}$, Zero-Mean Roughness)

| Ensemble | `W1` | `VH-zz-large` (×W1) | `VH-zz-small` (×W1) | `VH-bd-small` (×W1) | `VH-zz-large` $\ell_B/a$ | `VH-bd-small` $\mathrm{leak}/L$ |
|---|---:|---:|---:|---:|---:|---:|
| `radius_0.005` | `1.193e-5` | `7.435e-4` (`62.3×`) | `3.407e-4` (`28.6×`) | `5.210e-4` (`43.7×`) | `1,051` | `3.2e-3` |
| `pos_iso_0.005` | `3.259e-7` | `1.607e-3` (`4,930×`) | `1.064e-4` (`326×`) | `6.564e-4` (`2,014×`) | `545` | `1.9e-3` |
| `dipole_x_0.005` | `1.725e-7` | `2.303e-5` (`133×`) | `4.663e-5` (`270×`) | `6.085e-4` (`3,527×`) | `4,494` | `2.4e-3` |
| `gauss_edge_0.03` | `3.201e-5` | `7.607e-4` (`23.8×`) | `3.823e-4` (`11.9×`) | `4.148e-4` (`13.0×`) | `1,135` | `1.82e-2` |
| `gauss_edge_0.06` | `2.976e-5` | `8.412e-4` (`28.3×`) | `2.690e-4` (`9.0×`) | `4.926e-4` (`16.6×`) | `996` | `9.28e-3` |
| `gauss_edge_0.12` | `3.544e-5` | `1.803e-3` (`50.9×`) | `3.160e-4` (`8.9×`) | `9.161e-4` (`25.8×`) | `484` | `5.91e-3` |
| `gauss_edge_0.25` | `1.969e-5` | `3.583e-3` (`182×`) | `3.394e-4` (`17.2×`) | `1.549e-3` (`78.7×`) | `243` | `6.13e-3` |
| `gauss_edge_0.50` | `3.741e-6` | `3.564e-3` (`953×`) | `2.972e-4` (`79.4×`) | `1.499e-3` (`401×`) | `245` | `5.81e-3` |
| `exp_edge_0.03` | `2.712e-5` | `8.561e-4` (`31.6×`) | `6.372e-4` (`23.5×`) | `7.881e-4` (`29.1×`) | `1,031` | `2.64e-2` |
| `exp_edge_0.06` | `2.435e-5` | `1.259e-3` (`51.7×`) | `3.843e-4` (`15.8×`) | `4.801e-4` (`19.7×`) | `704` | `2.39e-2` |
| `exp_edge_0.12` | `2.586e-5` | `1.806e-3` (`69.9×`) | `3.758e-4` (`14.5×`) | `3.829e-4` (`14.8×`) | `493` | `1.74e-2` |
| `exp_edge_0.25` | `1.803e-5` | `1.750e-3` (`97.1×`) | `4.570e-4` (`25.3×`) | `9.974e-4` (`55.3×`) | `507` | `1.57e-2` |
| `exp_edge_0.50` | `2.226e-5` | `3.153e-3` (`142×`) | `4.328e-4` (`19.4×`) | `6.694e-4` (`30.1×`) | `282` | `1.36e-2` |
| `dilute_plug_0.02` | `1.878e-3` | `1.520e-3` (`0.81×`) | `1.716e-4` (`0.091×`) | `1.643e-4` (`0.087×`) | `281` | `1.4e-3` |
| `dilute_r_0.02_0.03` | `9.838e-6` | `2.879e-5` (`2.93×`) | `7.650e-5` (`7.78×`) | `1.679e-4` (`17.1×`) | `7,492` | `1.9e-3` |

*(For `W1` at $n_g = 4.38$, $\ell_B = 83{,}801a \approx 35.2\,\mathrm{mm}$ for `radius_0.005` and $33{,}588a \approx 14.1\,\mathrm{mm}$ for `gauss_edge_0.06` at $a = 420\,\mathrm{nm}$, vs. $996a \approx 0.42\,\mathrm{mm}$ in `VH-zz-large`, $3{,}700a \approx 1.55\,\mathrm{mm}$ in `VH-zz-small`, and $91.0a \approx 38.2\,\mu\mathrm{m}$ in `VH-bd-small`. Over $\ell_c: 0.03a \to 0.50a$, `VH-zz-small` `gauss_edge` $\ell_B$ slightly increases from `2,599a` to `3,348a`, while `VH-bd-small` moves from `42.4a` to `123.7a`.)*

### 3.2 Stationary-Process (`m = 0` Retained) Roughness Control at $n_g = 4.38$ (`Suite 9`)

| Ensemble | `W1` | `VH-zz-large` (×W1) | `VH-zz-small` (×W1) | `VH-bd-small` (×W1) | `VH-zz-large` $\ell_B/a$ | `VH-zz-small` $\ell_B/a$ |
|---|---:|---:|---:|---:|---:|---:|
| `gauss_edge_stat_0.03` | `2.939e-5` | `6.673e-4` (`22.7×`) | `2.057e-4` (`7.0×`) | `4.854e-4` (`16.5×`) | `1,218` | `4,846` |
| `gauss_edge_stat_0.06` | `3.407e-5` | `1.864e-3` (`54.7×`) | `4.218e-4` (`12.4×`) | `8.355e-4` (`24.5×`) | `471` | `2,353` |
| `gauss_edge_stat_0.12` | `3.933e-5` | `2.253e-3` (`57.3×`) | `5.473e-4` (`13.9×`) | `1.098e-3` (`27.9×`) | `389` | `1,811` |
| `gauss_edge_stat_0.25` | `2.592e-5` | `3.337e-3` (`129×`) | `5.661e-4` (`21.8×`) | `1.902e-3` (`73.4×`) | `257` | `1,751` |
| `gauss_edge_stat_0.50` | `2.872e-5` | `1.793e-3` (`62.4×`) | `1.226e-3` (`42.7×`) | `1.256e-3` (`43.7×`) | `449` | `796` |
| `exp_edge_stat_0.03` | `3.009e-5` | `1.087e-3` (`36.1×`) | `5.565e-4` (`18.5×`) | `8.423e-4` (`28.0×`) | `816` | `1,777` |
| `exp_edge_stat_0.06` | `3.160e-5` | `9.851e-4` (`31.2×`) | `4.641e-4` (`14.7×`) | `7.068e-4` (`22.4×`) | `872` | `2,137` |
| `exp_edge_stat_0.12` | `3.150e-5` | `1.540e-3` (`48.9×`) | `4.814e-4` (`15.3×`) | `8.410e-4` (`26.7×`) | `549` | `2,060` |
| `exp_edge_stat_0.25` | `2.926e-5` | `2.697e-3` (`92.2×`) | `6.475e-4` (`22.1×`) | `1.235e-3` (`42.2×`) | `323` | `1,523` |
| `exp_edge_stat_0.50` | `3.865e-5` | `2.248e-3` (`58.2×`) | `9.304e-4` (`24.1×`) | `1.541e-3` (`39.9×`) | `376` | `1,050` |

Comparing Section 3.1 and Section 3.2 explains the $\ell_c = 0.50a$ limit cleanly: zero-mean roughness collapses into $m=1$ rigid shifts (hitting `W1`'s `pos_iso` node at $n_g = 4.38$, so `VH-zz-large / W1 = 953×`), whereas stationary $m=0$-retained roughness converges to $m=0$ radius shifts (keeping `W1` flat at `2.87e-5`, so `VH-zz-large / W1 = 62.4×`, while raising `VH-zz-small` `5.96×` from `0.03a` to `0.50a`). Under **both** conventions, every VH waveguide remains strictly worse than `W1` at every $\ell_c$. A clean-environment regression check in `Suite 9` confirms `s3/matched_438/W1/radius_0.005` reproduces with `max|dR| = 0.0`, `max|dT| = 0.0`.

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
- **`ng = 4.38`**: `W1` `emp/Poisson = 0.940` ($p_{\mathrm{eff}}=0.0153, R_1=0.1306$), `VH-zz-small` `0.908` ($0.0250, 0.0076$), `VH-zz-large` `1.759` ($0.0160, 0.1192$), `VH-bd-small` `3.776` ($0.0174, 0.0239$; dominated by inter-mode scattering $\mathrm{leak}/L = 1.4\times 10^{-3}$).
- **`ng = 3.58`** ($n_{\mathrm{open}} = 1$): `W1` `0.784` ($R_1 = 0.2690$, coherent multiple-scattering suppression), `VH-zz-small` **`1.012`** ($R_1 = 0.0072$), `VH-bd-small` `1.832` ($R_1 = 0.0057$).

### 3.5 Tapered Smooth Longitudinal Radius Modulation (`Suite 8a`)
Replacing the abrupt end step of `Suite 3`'s untapered `smooth_r` with a smooth $8a$ raised-cosine taper ($L = 40a$, variance-weighted length $L_{\mathrm{eff}} = 30a$) eliminates the finite-length impedance-step floor. At $n_g = 3.58$ ($n_{\mathrm{open}} = 1$), `W1` drops **`23,245×`** from $\ell_x = 0.50a$ (`9.68e-6`) to $4.00a$ (`4.17e-10`), `VH-zz-small` drops `4,777×` (`1.36e-4` → `2.84e-8`), and `VH-bd-small` drops `45×` (`4.36e-4` → `9.63e-6`). At $n_g = 4.38$, `W1` drops from `2.662e-5` ($\ell_x=0.25a$) to `6.460e-8` ($\ell_x=2.0a$, `1.144e-7` at $4.0a$), while **`VH-zz-large`** ($k_x = 0.891\pi/a$, $|\Delta k_{\mathrm{red}}| = 0.219\pi/a$) **starts below `W1` at $\ell_x = 0.25a$ (`1.618e-5`, `0.608×`), is comparable at $0.50a$ (`1.588e-5`, `1.09×`), reaches `2.71×` at $1.00a$ (`2.182e-5`), and rises monotonically to `3.847e-5` ($2.0a$, `596×`) and `9.112e-5` ($4.0a$, `796×`; `5.74×` from `0.50a` to `4.00a`, `5.63×` from `0.25a` to `4.00a`).**

*(Normalization disclosure for `run_smooth_tapered.py`: normalizing the flat $24a$ interior by `np.std(interior)` without subtracting the interior mean leaves mild finite-sample mean variance at long $\ell_x$: for `W1` $n_g = 4.38$, measured interior RMS spans `[0.00500a, 0.00560a]` at $\ell_x = 0.25a$, median `0.00517a` at $1.00a$, and median `0.00560a` (`[0.00500a, 0.01346a]`) at $4.00a$.)*

---

## 4. Born $\sigma^2$, DMPK Length Scaling, and Group-Index Exponents (`Suites 4 & 5`)

- **Born $\sigma^2$ scaling** (`radius`, $\sigma_r/a \in \{0.002, 0.005, 0.010, 0.020\}$ at $n_g = 4.38$): log-log OLS slopes of $\langle R \rangle / L$ vs. $\sigma_r$ are **`2.082`** (`W1`), **`2.120`** (`VH-zz-large`), **`2.124`** (`VH-zz-small`), and **`1.816`** (`VH-bd-small`).
- **DMPK length scaling** ($L \in \{10, 20, 40, 60\}a$ at $n_g = 4.38$, $\sigma = 0.010a$): `W1 rad010` yields $\ell_B^{-1} = \{5.40, 5.84, 5.18, 7.10\}\times 10^{-5}/a$ (ballistic $\langle R \rangle/L = \ell_B^{-1}$ to $< 0.6\%$); `VH-zz-large rad010` yields $\{3.92, 2.99, 2.87, 3.09\}\times 10^{-3}/a$ with $\langle R \rangle / L$ falling below $\ell_B^{-1}$ ($\{2.80, 2.30, 2.14, 2.29\}\times 10^{-3}/a$). For the fixed `ged010` (`gauss_edge`, $\sigma = 0.010a, \ell_c = 0.06a$): `W1` yields $\ell_B^{-1} = \{5.52, 6.28, 5.57, 4.63\}\times 10^{-5}/a$ (ballistic $\langle R \rangle / L$ within $0.2\%$); `VH-zz-large` yields $\ell_B^{-1} = \{2.87, 1.47, 2.16, 2.09\}\times 10^{-3}/a$ with $\langle R \rangle / L = \{2.19, 1.28, 1.84, 1.73\}\times 10^{-3}/a$.
- **Group-index scaling** (`Suite 5`, $\langle R \rangle / L \propto n_g^\alpha$, updated after roughness fix):
  - Zero-mean `gauss_edge_0.06`: **`alpha = 3.104`** (`W1`), **`3.501`** (`VH-zz-large`), **`2.232`** (`VH-bd-small`).
  - Zero-mean `exp_edge_0.06`: **`alpha = 2.440`** (`W1`), **`2.622`** (`VH-zz-large`), **`3.488`** (`VH-bd-small`).
  - Stationary `m=0`-retained control (`Suite 9`): `gauss_edge_stat_0.06` gives **`2.653`** (`W1`), **`1.725`** (`VH-zz-large`), **`3.066`** (`VH-bd-small`); `exp_edge_stat_0.06` gives **`3.165`**, **`3.089`**, **`3.257`**.
  - Total loss $\ell_B^{-1}$ in `VH-bd-small` across all four $n_g$ points (`3.58` single-mode → `7.63` dual-mode) scales as **`n_g^6.07`–`n_g^7.26`**, driven by the second folded mode turning on between $n_g = 3.58$ and $4.38$ (restricted to $n_g \ge 4.38$, the exponents are `1.51`–`3.26`).

---

## 5. Mesh Convergence Audit (`Suite 6`)

Across $N_x \in \{14, 18, 22\}$ at the fixed $n_g = 4.38$ frequencies, $k_x$ shifts by $\le 0.97\%$, $n_g$ by $\le 4.5\%$ (`14→18`: $\le 1.7\%$), and single-defect plugged-hole reflectance $R$ stays within `1.6%–7.5%` (`14→18`: $\le 2.1\%$):

| Waveguide | `plug` ($N_x=14 / 18 / 22$) | `k_x / pi` ($N_x=14 / 18 / 22$) | Dist. `gauss_edge_0.06` $R/L$ ($N_x=14 \to 18$) |
|---|---|---|---|
| `W1` | `0.1306 / 0.1319 / 0.1351` | `0.6527 / 0.6527 / 0.6530` | `2.738e-5 → 2.349e-5` (`0.86×`) |
| `VH-zz-large` | `0.1192 / 0.1191 / 0.1211` | `0.8905 / 0.8871 / 0.8819` | `9.172e-4 → 1.078e-3` (`1.18×`) |
| `VH-zz-small` | `0.0076 / 0.0077 / 0.0076` | `0.7553 / 0.7568 / 0.7552` | `2.577e-4 → 2.800e-4` (`1.09×`) |
| `VH-bd-small` | `0.0239 / 0.0244 / 0.0257` | `0.6784 / 0.6776 / 0.6739` | `7.013e-4 → 3.633e-4` (`0.52×`) |

Fixing the sidewall-roughness normalization eliminated the previous `2.00×` discrepancy in `VH-zz-small` (now **`1.09×`**). Every classification ranking (`W1` strictly lowest across `radius_0.005`, `pos_iso_0.005`, `gauss_edge_0.06`) is preserved at both $N_x = 14$ and $N_x = 18$ (minimum VH/W1 ratio `9.42×` at $N_x = 14$ and `11.92×` at $N_x = 18$).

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
