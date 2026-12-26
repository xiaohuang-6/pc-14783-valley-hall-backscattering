"""
Exact 2D TE (Hz) photonic-crystal slab finite-difference frequency-domain (FDFD)
and Recursive Green's Function (RGF) scattering-matrix engine.

Discretization:
  - Self-adjoint 5-point staggered finite-volume operator:
      -d_x(eta_xx d_x H_z) - d_y(eta_yy d_y H_z) = (omega/c)^2 H_z
  - C1-analytical Farjadpour et al. (2006) subpixel smoothing for TE (H_z):
      E_y = (1 / i w eps) d_x H_z  =>  eta_xx = n_y^2 <1/eps> + (1 - n_y^2) / <eps>
      E_x = -(1 / i w eps) d_y H_z =>  eta_yy = n_x^2 <1/eps> + (1 - n_x^2) / <eps>
    with exact closed-form half-plane/box area fraction f in [0, 1].
  - Strictly real symmetric positive-definite operator => exact Lorentz reciprocity
    (S_21 = S_12) and exact flux conservation (|R| + |T| = 1) up to tiny lead eta_imag.
  - Exact Schur-complement unit-cell reduction + Lopez-Sancho decimation for leads
    + exact column-by-column RGF Fisher-Lee S-matrix.
"""
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
import scipy.sparse.linalg as spla

EPS_SI = 2.83 ** 2  # 8.0089 (220 nm SOI TE fundamental slab mode, n_eff = 2.83)
EPS_AIR = 1.0
SQRT3 = np.sqrt(3.0)


def make_w1_holes(n_rows_half=6, r=0.30):
    """Topologically trivial W1 waveguide in triangular air-hole lattice (period a=1)."""
    dy_row = SQRT3 / 2.0
    Ly = 2 * n_rows_half * dy_row
    yc = Ly / 2.0
    holes = []
    for m in range(-(n_rows_half - 1), n_rows_half):
        if m == 0:
            continue
        y = yc + m * dy_row
        x = 0.0 if (m % 2 == 0) else 0.5
        holes.append((x, y, r))
    return Ly, holes


def make_vpc_zigzag(n_rows_half=7, r1=0.25, r2=0.09, iface="large"):
    """
    Honeycomb valley-Hall photonic-crystal zigzag domain wall (period a=1).
    iface='large' places r1 adjacent to the interface; 'small' places r2 adjacent.
    """
    dy_row = SQRT3 / 2.0
    d = 1.0 / SQRT3
    Ly = 2 * n_rows_half * dy_row
    yc = Ly / 2.0
    r_near, r_far = (r2, r1) if iface == "small" else (r1, r2)
    holes = []
    for k in range(0, n_rows_half - 1):
        xk = 0.0 if (k % 2 == 0) else 0.5
        y1 = yc + SQRT3 / 12.0 + k * dy_row
        y2 = y1 + d
        if y2 < Ly - 0.35:
            holes.append((xk, y1, r_near))
            holes.append((xk, y2, r_far))
        xkm = (xk + 0.5) % 1.0
        ym1 = yc - SQRT3 / 12.0 - k * dy_row
        ym2 = ym1 - d
        if ym2 > 0.35:
            holes.append((xkm, ym1, r_near))
            holes.append((xkm, ym2, r_far))
    return Ly, holes


def make_vpc_bearded(n_rows_half=7, r1=0.25, r2=0.09, iface="small"):
    """
    Honeycomb valley-Hall photonic-crystal bearded domain wall (period a=1).
    Mirror-symmetric across y = Ly/2, cutting through vertical honeycomb bonds.
    """
    dy_row = SQRT3 / 2.0
    d = 1.0 / SQRT3
    Ly = 2 * n_rows_half * dy_row
    yc = Ly / 2.0
    r_near, r_far = (r2, r1) if iface == "small" else (r1, r2)
    holes = []
    for k in range(0, n_rows_half - 1):
        xk = 0.0 if (k % 2 == 0) else 0.5
        xkn = 0.5 if (k % 2 == 0) else 0.0
        y1 = yc + d / 2.0 + k * dy_row
        y2 = y1 + SQRT3 / 6.0
        if y2 < Ly - 0.35:
            holes.append((xk, y1, r_near))
            holes.append((xkn, y2, r_far))
        ym1 = yc - d / 2.0 - k * dy_row
        ym2 = ym1 - SQRT3 / 6.0
        if ym2 > 0.35:
            holes.append((xk, ym1, r_near))
            holes.append((xkn, ym2, r_far))
    return Ly, holes


def halfplane_box_fraction(d, abs_nx, abs_ny, dx, dy):
    """Exact C1-smooth area fraction of {nx*x + ny*y <= d} inside [-dx/2,dx/2]x[-dy/2,dy/2]."""
    a = abs_nx * dx
    b = abs_ny * dy
    p = np.minimum(a, b)
    q = np.maximum(a, b)
    s = d + 0.5 * (a + b)
    f = np.zeros_like(d, dtype=np.float64)
    full = s >= (p + q)
    f[full] = 1.0
    mid = (s > 0.0) & (~full)
    if not np.any(mid):
        return f
    sm, pm, qm = s[mid], p[mid], q[mid]
    fm = np.empty_like(sm)
    c0 = pm < 1e-14
    fm[c0] = np.clip(sm[c0] / np.maximum(qm[c0], 1e-30), 0.0, 1.0)
    g = ~c0
    if np.any(g):
        sg, pg, qg = sm[g], pm[g], qm[g]
        fg = np.empty_like(sg)
        m1 = sg < pg
        m2 = (~m1) & (sg <= qg)
        m3 = sg > qg
        if np.any(m1):
            fg[m1] = (sg[m1] * sg[m1]) / (2.0 * pg[m1] * qg[m1])
        if np.any(m2):
            fg[m2] = (sg[m2] - 0.5 * pg[m2]) / qg[m2]
        if np.any(m3):
            t = pg[m3] + qg[m3] - sg[m3]
            fg[m3] = 1.0 - (t * t) / (2.0 * pg[m3] * qg[m3])
        fm[g] = fg
    f[mid] = fm
    return f


def build_eta_edges_te(Nx, Ny, Lx, Ly, holes, eps_si=EPS_SI, eps_air=EPS_AIR,
                       hole_roughness=None, hole_eps=None, wrap_x=True):
    """
    Build exact TE Farjadpour-smoothed diagonal inverse-permittivity edge arrays
    eta_xx (Nx, Ny) and eta_yy (Nx, Ny+1) with Dirichlet walls at y=0, Ly.
    holes: list of (cx, cy, r)
    hole_roughness: optional list of None or 1D periodic dr(theta) array (M uniform angles).
    hole_eps: optional list of float (default eps_air) for dielectric specks.
    """
    dx = Lx / Nx
    dy = Ly / (Ny + 1)
    xx = (np.arange(Nx)[:, None] + 0.5) * dx
    xy = (np.arange(Ny)[None, :] + 1.0) * dy
    yx = np.arange(Nx)[:, None] * dx
    yy = (np.arange(Ny + 1)[None, :] + 0.5) * dy
    pad = 0.75 * np.hypot(dx, dy)

    def eval_eta(X, Y, ny_len, is_x):
        # Track background-weighted eps and 1/eps to support arbitrary hole_eps specks
        eps_avg = np.full((Nx, ny_len), eps_si, dtype=np.float64)
        eta_avg = np.full((Nx, ny_len), 1.0 / eps_si, dtype=np.float64)
        nx2 = np.zeros((Nx, ny_len), dtype=np.float64)
        ny2 = np.zeros((Nx, ny_len), dtype=np.float64)
        min_ad = np.full((Nx, ny_len), 1e9)
        f_tot = np.zeros((Nx, ny_len), dtype=np.float64)
        for h_idx, (cx, cy, r) in enumerate(holes):
            if r <= 0.0:
                continue
            eh = eps_air if hole_eps is None else hole_eps[h_idx]
            dr_arr = None if hole_roughness is None else hole_roughness[h_idx]
            extra = 0.0 if dr_arr is None else float(np.max(np.abs(dr_arr)))
            rmax = r + extra + pad
            vx = X[:, 0] - cx
            if wrap_x:
                vx = vx - Lx * np.round(vx / Lx)
            ix_cand = np.where(np.abs(vx) < rmax)[0]
            if ix_cand.size == 0:
                continue
            vy = Y[0, :] - cy
            iy_cand = np.where(np.abs(vy) < rmax)[0]
            if iy_cand.size == 0:
                continue
            mx = vx[ix_cand, None]
            my = vy[None, iy_cand]
            md = np.hypot(mx, my)
            rmask = md < rmax
            if not np.any(rmask):
                continue
            ri, rj = np.where(rmask)
            gx, gy = ix_cand[ri], iy_cand[rj]
            pmx, pmy, pmd = mx[ri, 0], my[0, rj], md[ri, rj]
            invd = np.where(pmd > 1e-12, 1.0 / np.maximum(pmd, 1e-12), 0.0)
            urx, ury = pmx * invd, pmy * invd
            if dr_arr is None:
                d = r - pmd
                nx_loc, ny_loc = urx, ury
            else:
                M = len(dr_arr)
                dtheta = 2.0 * np.pi / M
                ang = np.arctan2(pmy, pmx) % (2.0 * np.pi)
                pos = ang / dtheta
                k0 = np.floor(pos).astype(np.int64) % M
                kp = (k0 + 1) % M
                frac = pos - np.floor(pos)
                dr_val = (1.0 - frac) * dr_arr[k0] + frac * dr_arr[kp]
                r_loc = np.maximum(1e-4, r + dr_val)
                dr_dth = (dr_arr[kp] - dr_arr[k0]) / dtheta
                slope = np.clip(dr_dth / r_loc, -2.0, 2.0)
                nx_raw = urx + slope * ury
                ny_raw = ury - slope * urx
                nrm = np.hypot(nx_raw, ny_raw)
                inv_nrm = np.where(nrm > 1e-12, 1.0 / np.maximum(nrm, 1e-12), 1.0)
                nx_loc = nx_raw * inv_nrm
                ny_loc = ny_raw * inv_nrm
                d = (r_loc - pmd) * inv_nrm
            f_loc = halfplane_box_fraction(d, np.abs(nx_loc), np.abs(ny_loc), dx, dy)
            # Clamp remaining free area so overlapping features never exceed fill 1
            f_add = np.minimum(f_loc, np.maximum(0.0, 1.0 - f_tot[gx, gy]))
            f_tot[gx, gy] += f_add
            eps_avg[gx, gy] += f_add * (eh - eps_si)
            eta_avg[gx, gy] += f_add * (1.0 / eh - 1.0 / eps_si)
            ad = np.abs(d)
            upd = (f_loc > 1e-12) & (ad < min_ad[gx, gy])
            if np.any(upd):
                ux, uy = gx[upd], gy[upd]
                min_ad[ux, uy] = ad[upd]
                nx2[ux, uy] = nx_loc[upd] ** 2
                ny2[ux, uy] = ny_loc[upd] ** 2
        # TE (H_z): eta_xx multiplies d_x H_z ~ D_y (normal when n_y = +-1);
        #           eta_yy multiplies d_y H_z ~ -D_x (normal when n_x = +-1).
        n2 = ny2 if is_x else nx2
        return n2 * eta_avg + (1.0 - n2) / eps_avg

    return eval_eta(xx, xy, Ny, True), eval_eta(yx, yy, Ny + 1, False), dx, dy


def unit_cell_blocks(eta_xx, eta_yy, dx, dy):
    Nx, Ny = eta_xx.shape
    idx2 = 1.0 / (dx * dx)
    idy2 = 1.0 / (dy * dy)
    T = np.roll(eta_xx, 1, axis=0) * idx2
    D_diag = (eta_xx + np.roll(eta_xx, 1, axis=0)) * idx2 + (eta_yy[:, 1:] + eta_yy[:, :-1]) * idy2
    D_off = -eta_yy[:, 1:-1] * idy2
    return D_diag, D_off, T


def schur_cell_with_self(D_diag, D_off, T, E):
    Nx, Ny = D_diag.shape
    Nint = (Nx - 1) * Ny
    j = np.arange(Ny)
    j2 = np.arange(Ny - 1)
    rows, cols, vals = [], [], []
    for i in range(1, Nx):
        base = (i - 1) * Ny
        rows.append(base + j); cols.append(base + j); vals.append((E - D_diag[i]).astype(np.complex128))
        off = -D_off[i].astype(np.complex128)
        rows.append(base + j2); cols.append(base + j2 + 1); vals.append(off)
        rows.append(base + j2 + 1); cols.append(base + j2); vals.append(off)
        if i < Nx - 1:
            tn = T[i + 1].astype(np.complex128)
            rows.append(base + j); cols.append(base + Ny + j); vals.append(tn)
            rows.append(base + Ny + j); cols.append(base + j); vals.append(tn)
    A_int = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(Nint, Nint))
    lu = spla.splu(A_int)
    rhs_L = np.zeros((Nint, Ny), dtype=np.complex128); rhs_L[j, j] = T[1]
    rhs_R = np.zeros((Nint, Ny), dtype=np.complex128); rhs_R[(Nx - 2) * Ny + j, j] = T[0]
    X_L = lu.solve(rhs_L)
    X_R = lu.solve(rhs_R)
    Sig_int_R = T[1][:, None] * X_L[:Ny, :]
    Sig_int_L = T[0][:, None] * X_R[(Nx - 2) * Ny:, :]
    D0 = np.diag((E - D_diag[0]).astype(np.complex128))
    D0[j2, j2 + 1] = -D_off[0]
    D0[j2 + 1, j2] = -D_off[0]
    E0 = D0 - Sig_int_R - Sig_int_L
    V_R = -(T[1][:, None] * X_R[:Ny, :])
    V_L = -(T[0][:, None] * X_L[(Nx - 2) * Ny:, :])
    return E0, V_R, V_L, Sig_int_L, Sig_int_R


def sancho_rubio(E0, V_R, V_L, max_iter=60, tol=1e-13):
    eps_s = E0.copy()
    eps_b = E0.copy()
    eps_l = E0.copy()
    alpha = V_R.copy()
    beta = V_L.copy()
    for _ in range(max_iter):
        g = la.inv(eps_b)
        ab = alpha @ g @ beta
        ba = beta @ g @ alpha
        eps_s = eps_s - ab
        eps_l = eps_l - ba
        eps_b = eps_b - ab - ba
        alpha = -(alpha @ g @ alpha)
        beta = -(beta @ g @ beta)
        if max(la.norm(alpha), la.norm(beta)) < tol:
            break
    return la.inv(eps_s), la.inv(eps_l)


def lead_self_energies(D_diag, D_off, T, freq, eta_imag=1e-11):
    E = (2.0 * np.pi * freq) ** 2 + 1j * eta_imag
    E0, V_R, V_L, Sig_int_L, Sig_int_R = schur_cell_with_self(D_diag, D_off, T, E)
    g_R, g_L = sancho_rubio(E0, V_R, V_L)
    Sigma_L = Sig_int_L + V_L @ g_L @ V_R
    Sigma_R = Sig_int_R + V_R @ g_R @ V_L
    Gamma_L = -2.0 * Sigma_L.imag; Gamma_L = 0.5 * (Gamma_L + Gamma_L.T)
    Gamma_R = -2.0 * Sigma_R.imag; Gamma_R = 0.5 * (Gamma_R + Gamma_R.T)
    wL, vL = la.eigh(Gamma_L)
    wR, vR = la.eigh(Gamma_R)
    open_L = np.where(wL > 1e-6)[0]
    open_R = np.where(wR > 1e-6)[0]
    return E, Sigma_L, Sigma_R, (wL[open_L], vL[:, open_L]), (wR[open_R], vR[:, open_R])


def select_center_mode(mL, mR, Ny, Ly, dy, c_thresh=0.72):
    y_coords = (np.arange(Ny) + 1.0) * dy
    cmask = np.abs(y_coords - Ly / 2.0) < 1.5
    def pick(m):
        w, v = m
        scores = [(np.abs(v[:, i]) ** 2)[cmask].sum() for i in range(len(w))]
        cands = [i for i in range(len(w)) if scores[i] > c_thresh]
        if not cands:
            raise ValueError(f"No center-localized mode found; scores={scores}, w={w}")
        best = max(cands, key=lambda i: w[i])
        return best, float(scores[best]), float(w[best])
    iL, cL, wL = pick(mL)
    iR, cR, wR = pick(mR)
    return iL, iR, cL, wL


def bloch_k_and_ng(D_diag, D_off, T, freq, Ly, dy, df=1e-4, c_thresh=0.72):
    """Exact unit-cell Bloch k_x (in units of pi/a) and group index n_g = |dk/df|."""
    Ny = D_diag.shape[1]
    y_coords = (np.arange(Ny) + 1.0) * dy
    cmask = np.abs(y_coords - Ly / 2.0) < 1.5
    def find_k(f):
        E = (2.0 * np.pi * f) ** 2
        E0, V_R, V_L, _, _ = schur_cell_with_self(D_diag, D_off, T, E)
        M1 = np.zeros((2 * Ny, 2 * Ny), dtype=np.complex128)
        M2 = np.zeros((2 * Ny, 2 * Ny), dtype=np.complex128)
        M1[:Ny, Ny:] = np.eye(Ny); M1[Ny:, :Ny] = -V_L; M1[Ny:, Ny:] = -E0
        M2[:Ny, :Ny] = np.eye(Ny); M2[Ny:, Ny:] = V_R
        w, v = la.eig(M1, M2)
        cands = []
        for idx in np.where((np.abs(np.abs(w) - 1.0) < 1e-2) & (np.angle(w) > 0))[0]:
            phi = v[:Ny, idx]
            phi = phi / la.norm(phi)
            c = float((np.abs(phi) ** 2)[cmask].sum())
            if c > c_thresh:
                cands.append((float(np.angle(w[idx]) / np.pi), c))
        if not cands:
            return None, 0.0, 0
        cands.sort(reverse=True)
        return cands[0][0], cands[0][1], len(cands)
    k0, c0, n_int = find_k(freq)
    kp, _, _ = find_k(freq + df)
    km, _, _ = find_k(freq - df)
    if k0 is None or kp is None or km is None:
        return None, None, 0.0, 0
    # Handle crossing at k = pi smoothly
    dk = kp - km
    if abs(dk) > 0.2:
        # Fold near pi using forward or backward diff
        if abs(kp - k0) < abs(km - k0):
            ng = abs((kp - k0) * 0.5 / df)
        else:
            ng = abs((k0 - km) * 0.5 / df)
    else:
        ng = abs(dk * 0.5 / (2.0 * df))
    return k0, ng, c0, n_int


def bloch_modes_basis(D_diag, D_off, T, freq, Ly, dy, Sigma_L, Sigma_R, mL, mR,
                      c_thresh=0.72, y_center=None):
    """
    Construct the flux-normalized Bloch-mode transformation matrices U_Lp, U_Lm,
    U_Rp, U_Rm mapping the physical right-moving (+) and left-moving (-) Bloch
    eigenmodes onto the Gamma_L / Gamma_R eigenvector subspaces:
        S_LL^Bloch = U_Lm^H S_LL^(Gamma) U_Lp
        S_RL^Bloch = U_Rp^H S_RL^(Gamma) U_Lp
    Uses exact group-velocity flux sign (2 Im[phi^H V_R lam phi]) so forward
    and backward-wave (negative phase velocity, positive group velocity) modes
    are classified correctly.
    """
    Ny = D_diag.shape[1]
    E_real = (2.0 * np.pi * freq) ** 2
    E0, V_R, V_L, _, _ = schur_cell_with_self(D_diag, D_off, T, E_real)
    M1 = np.zeros((2 * Ny, 2 * Ny), dtype=np.complex128)
    M2 = np.zeros((2 * Ny, 2 * Ny), dtype=np.complex128)
    M1[:Ny, Ny:] = np.eye(Ny)
    M1[Ny:, :Ny] = -V_L
    M1[Ny:, Ny:] = -E0
    M2[:Ny, :Ny] = np.eye(Ny)
    M2[Ny:, Ny:] = V_R
    w, v = la.eig(M1, M2)

    wL, chiL = mL
    wR, chiR = mR
    PL = np.sqrt(wL)[:, None] * chiL.conj().T
    PR = np.sqrt(wR)[:, None] * chiR.conj().T

    yc = Ly / 2.0 if y_center is None else y_center
    y_coords = (np.arange(Ny) + 1.0) * dy
    cmask = np.abs(y_coords - yc) < 1.5
    e0_norm = max(1.0, float(la.norm(E0)))

    plus_modes, minus_modes = [], []
    for idx in range(len(w)):
        lam = w[idx]
        if not np.isfinite(lam) or abs(abs(lam) - 1.0) > 1e-3:
            continue
        phi = v[:Ny, idx]
        nrm = la.norm(phi)
        if nrm == 0.0:
            continue
        phi = phi / nrm
        res = float(la.norm((E0 + lam * V_R + (1.0 / lam) * V_L) @ phi))
        if res > 1e-5 * e0_norm:
            continue
        v_flux = 2.0 * float(np.imag(np.vdot(phi, (V_R @ phi) * lam)))
        if abs(v_flux) < 1e-8:
            continue
        phi_n = phi / np.sqrt(abs(v_flux))
        # Deterministic gauge: largest-magnitude entry is real positive
        imax = int(np.argmax(np.abs(phi_n)))
        if abs(phi_n[imax]) > 0.0:
            phi_n = phi_n * np.exp(-1j * np.angle(phi_n[imax]))
        c_core = float((np.abs(phi) ** 2)[cmask].sum())
        k_pi = float(np.angle(lam) / np.pi)
        rec = (k_pi, v_flux, lam, phi_n, c_core, res)
        (plus_modes if v_flux > 0.0 else minus_modes).append(rec)

    n_open = len(wL)
    if len(plus_modes) != n_open or len(minus_modes) != n_open or len(wR) != n_open:
        raise RuntimeError(
            f"Bloch mode count mismatch at f={freq}: n_open=({n_open},{len(wR)}), "
            f"n_plus={len(plus_modes)}, n_minus={len(minus_modes)}"
        )

    # Sort right-moving modes deterministically by |k_x| descending
    plus_modes.sort(key=lambda r: (abs(r[0]), r[0], r[4]), reverse=True)
    # Pair each right-moving mode with its time-reversed partner lam_m = conj(lam_p)
    paired_minus = []
    used = set()
    for rp in plus_modes:
        lam_t = np.conj(rp[2])
        best_j = min((j for j in range(n_open) if j not in used),
                     key=lambda j: abs(minus_modes[j][2] - lam_t))
        used.add(best_j)
        paired_minus.append(minus_modes[best_j])
    minus_modes = paired_minus

    Phi_p = np.column_stack([r[3] for r in plus_modes])
    Phi_m = np.column_stack([r[3] for r in minus_modes])
    U_Lp = PL @ Phi_p
    U_Lm = PL @ Phi_m
    U_Rp = PR @ Phi_p
    U_Rm = PR @ Phi_m

    eye_n = np.eye(n_open, dtype=np.complex128)
    u_err = max(
        float(la.norm(U_Lp.conj().T @ U_Lp - eye_n)),
        float(la.norm(U_Lm.conj().T @ U_Lm - eye_n)),
        float(la.norm(U_Rp.conj().T @ U_Rp - eye_n)),
        float(la.norm(U_Rm.conj().T @ U_Rm - eye_n)),
    )
    if u_err > 1e-4:
        raise RuntimeError(f"Bloch basis non-unitary at f={freq}: max||U^H U - I||={u_err:.3e}")

    cands_p = [i for i, r in enumerate(plus_modes) if r[4] > c_thresh]
    if not cands_p:
        raise ValueError(
            f"No center-localized Bloch mode found at f={freq}; "
            f"c_core={[round(r[4], 4) for r in plus_modes]}"
        )
    # Primary sub-light-line interface mode has the largest |k_x| among core-localized modes
    i_guid = max(cands_p, key=lambda i: abs(plus_modes[i][0]))
    info = dict(
        n_open=n_open,
        i_guid=i_guid,
        k_signed_pi=float(plus_modes[i_guid][0]),
        k_abs_pi=float(abs(plus_modes[i_guid][0])),
        c_bloch_guid=float(plus_modes[i_guid][4]),
        modes_k_signed_pi=[float(r[0]) for r in plus_modes],
        modes_c_core=[float(r[4]) for r in plus_modes],
        modes_v_flux=[float(r[1]) for r in plus_modes],
        u_unitarity_err=u_err,
        max_bloch_res=max(r[5] for r in plus_modes + minus_modes),
    )
    return U_Lp, U_Lm, U_Rp, U_Rm, plus_modes, minus_modes, i_guid, info


def rgf_smatrix(D_diag_list, D_off_list, T_list, E, Sigma_L, Sigma_R, mode_L, mode_R):
    M1, Ny = D_diag_list.shape
    wL, chiL = mode_L
    wR, chiR = mode_R
    idx_j = np.arange(Ny - 1)
    idx_d = np.arange(Ny)
    A = np.zeros((Ny, Ny), dtype=np.complex128)
    A[idx_d, idx_d] = E - D_diag_list[0]
    A[idx_j, idx_j + 1] = -D_off_list[0]
    A[idx_j + 1, idx_j] = -D_off_list[0]
    A -= Sigma_L
    g = la.inv(A, overwrite_a=True)
    W = g @ chiL
    S00 = chiL.T @ W
    for k in range(1, M1):
        tk = T_list[k]
        A = -(tk[:, None] * g * tk[None, :])
        A[idx_d, idx_d] += E - D_diag_list[k]
        off = -D_off_list[k]
        A[idx_j, idx_j + 1] += off
        A[idx_j + 1, idx_j] += off
        if k == M1 - 1:
            A -= Sigma_R
        TW = tk[:, None] * W
        g = la.inv(A, overwrite_a=True)
        gTW = g @ TW
        S00 = S00 + TW.T @ gTW
        W = -gTW
    sqL = np.sqrt(wL)
    sqR = np.sqrt(wR)
    S_LL = -np.eye(len(wL), dtype=np.complex128) + 1j * (sqL[:, None] * S00 * sqL[None, :])
    S_RL = 1j * (sqR[:, None] * (chiR.T @ W) * sqL[None, :])
    return S_LL, S_RL


def rgf_smatrix_bloch(D_diag_list, D_off_list, T_list, E, Sigma_L, Sigma_R,
                      mode_L, mode_R, U_Lp, U_Lm, U_Rp, U_Rm, reverse=False):
    """
    Compute the scattering matrix resolved directly in the flux-normalized Bloch-mode basis.
    For reverse=False (left->right): returns (S_LL^B, S_RL^B).
    For reverse=True  (right->left, passing reversed slices and swapped leads):
        returns (S_RR^B, S_LR^B), satisfying S_LR^B = (S_RL^B)^T by reciprocity.
    """
    if not reverse:
        S_LL, S_RL = rgf_smatrix(D_diag_list, D_off_list, T_list, E, Sigma_L, Sigma_R, mode_L, mode_R)
        return U_Lm.conj().T @ S_LL @ U_Lp, U_Rp.conj().T @ S_RL @ U_Lp
    S_RR, S_LR = rgf_smatrix(
        D_diag_list[::-1], D_off_list[::-1],
        np.vstack([T_list[:1], T_list[1:][::-1]]),
        E, Sigma_R, Sigma_L, mode_R, mode_L,
    )
    return U_Rp.conj().T @ S_RR @ U_Rm, U_Lm.conj().T @ S_LR @ U_Rm
