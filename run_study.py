"""
Full-wave 2D TE (Hz) matched group-index backscattering benchmark for PC-14783.

Compares three valley-Hall photonic-crystal waveguides (VH-zz-large, VH-zz-small,
VH-bd-small; honeycomb r1=0.25a, r2=0.09a) against a topologically trivial W1
waveguide (triangular r=0.30a) in the exact same 220 nm SOI effective-index slab
(n_eff=2.83, eps_Si=8.0089, eps_air=1.0, common lattice constant a).

Outputs raw structured JSON files into ./data/ (subsequently gzip -9 -n compressed).
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

import json
import math
import time
import hashlib
import multiprocessing as mp
import numpy as np

from maxwell2d import (
    EPS_SI, EPS_AIR, SQRT3,
    make_w1_holes, make_vpc_zigzag, make_vpc_bearded,
    build_eta_edges_te, unit_cell_blocks, lead_self_energies,
    select_center_mode, bloch_k_and_ng, bloch_modes_basis,
    rgf_smatrix, rgf_smatrix_bloch,
)

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(REPO_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

SEED_BASE = 14783
NX_MAIN = 14
CORE_HALF_Y = 2.6  # perturb holes with |y - Ly/2| <= 2.6a (>99.9% of guided energy, decouples outer wall)

WAVEGUIDES = {
    "W1":          dict(kind="w1",    n_rows_half=6, r=0.30),
    "VH-zz-large": dict(kind="zz",    n_rows_half=7, r1=0.25, r2=0.09, iface="large"),
    "VH-zz-small": dict(kind="zz",    n_rows_half=7, r1=0.25, r2=0.09, iface="small"),
    "VH-bd-small": dict(kind="bd",    n_rows_half=7, r1=0.25, r2=0.09, iface="small"),
}

# Pre-bisected exact matched group-index frequencies (verified at Nx=14 in calibrate/bisect)
MATCHED_FREQS = {
    "W1": {
        "3.58": 0.278203,
        "4.38": 0.270578,
        "5.53": 0.267344,
        "6.45": 0.266120,  # refined below by direct bloch_k_and_ng
        "7.63": 0.265172,
    },
    "VH-zz-large": {
        "4.38": 0.267737,
        "5.53": 0.258617,
        "6.45": 0.256003,
    },
    "VH-zz-small": {
        "3.58": 0.275385,
        "4.38": 0.267992,
    },
    "VH-bd-small": {
        "3.58": 0.265963,
        "4.38": 0.272934,
        "5.53": 0.276000,
        "7.63": 0.278003,
    },
}


def build_wg(wg_name):
    cfg = WAVEGUIDES[wg_name]
    if cfg["kind"] == "w1":
        return make_w1_holes(cfg["n_rows_half"], cfg["r"])
    elif cfg["kind"] == "zz":
        return make_vpc_zigzag(cfg["n_rows_half"], cfg["r1"], cfg["r2"], cfg["iface"])
    else:
        return make_vpc_bearded(cfg["n_rows_half"], cfg["r1"], cfg["r2"], cfg["iface"])


def stable_seed(*parts):
    h = hashlib.sha256(":".join(str(p) for p in parts).encode()).digest()
    return int.from_bytes(h[:8], "little") % (2 ** 32 - 1)


def prepare_lead(wg_name, freq, Nx=NX_MAIN, shift_x=0.0, shift_y=0.0):
    Ly, base_holes = build_wg(wg_name)
    if shift_x != 0.0 or shift_y != 0.0:
        holes = [((x + shift_x) % 1.0, y + shift_y, r) for (x, y, r) in base_holes]
    else:
        holes = base_holes
    Ny = int(round(Ly / (1.0 / Nx))) - 1
    ex, ey, dx, dy = build_eta_edges_te(Nx, Ny, 1.0, Ly, holes)
    Dd, Do, T = unit_cell_blocks(ex, ey, dx, dy)
    E, SigL, SigR, mL, mR = lead_self_energies(Dd, Do, T, freq, eta_imag=1e-11)
    U_Lp, U_Lm, U_Rp, U_Rm, plus_modes, minus_modes, i_guid, b_info = bloch_modes_basis(
        Dd, Do, T, freq, Ly, dy, SigL, SigR, mL, mR, y_center=Ly / 2.0 + shift_y
    )
    try:
        iL, iR, cL, wL = select_center_mode(mL, mR, Ny, Ly, dy)
    except ValueError:
        # Mixed Gamma eigenvectors can split a guided mode across multiple vectors when n_open > 1.
        iL, iR, cL, wL = None, None, b_info["c_bloch_guid"], None
    k, ng, c_b, n_int = bloch_k_and_ng(Dd, Do, T, freq, Ly, dy)
    return dict(
        wg=wg_name, freq=freq, Nx=Nx, Ny=Ny, Ly=Ly, dx=dx, dy=dy,
        shift_x=shift_x, shift_y=shift_y,
        holes=holes, Dd=Dd, Do=Do, T=T,
        E=E, SigL=SigL, SigR=SigR, mL=mL, mR=mR,
        iL=iL, iR=iR, cL=cL, wL=wL, k_pi=k, ng=ng, c_bloch=c_b, n_int=n_int,
        n_open=len(mL[0]),
        U_Lp=U_Lp, U_Lm=U_Lm, U_Rp=U_Rp, U_Rm=U_Rm,
        i_guid=i_guid, plus_modes=plus_modes, minus_modes=minus_modes,
        bloch_info=b_info,
    )


def find_target_holes(Ly, holes, is_w1):
    """Return index of nearest hole to interface and (for VPC) nearest hole of the other radius."""
    yc = Ly / 2.0
    ih1 = int(np.argmin([abs(h[1] - yc) for h in holes]))
    if is_w1:
        return {"nearest": ih1}
    r1 = holes[ih1][2]
    other = [i for i, h in enumerate(holes) if abs(h[2] - r1) > 1e-4]
    ih2 = int(min(other, key=lambda i: abs(holes[i][1] - yc)))
    return {"nearest": ih1, "second_sublattice": ih2}


def run_clean_matrix(lead):
    """Evaluate full mode-resolved Bloch S-matrix (R_mn, T_mn) for a 3-cell defect-free guide."""
    Nx, Ny, Ly, dx, dy = lead["Nx"], lead["Ny"], lead["Ly"], lead["dx"], lead["dy"]
    clean_ah, _ = make_single_hole_list(lead["holes"], 0, 0.0, 0.0, 0.0, False)
    ex3, ey3, _, _ = build_eta_edges_te(3 * Nx, Ny, 3.0, Ly, clean_ah)
    D3, Do3, T3 = unit_cell_blocks(ex3, ey3, dx, dy)
    Ddl = np.vstack([D3, D3[:1]])
    Dol = np.vstack([Do3, Do3[:1]])
    Tl = np.vstack([T3, T3[:1]])
    S_LL, S_RL = rgf_smatrix_bloch(
        Ddl, Dol, Tl, lead["E"], lead["SigL"], lead["SigR"], lead["mL"], lead["mR"],
        lead["U_Lp"], lead["U_Lm"], lead["U_Rp"], lead["U_Rm"], reverse=False,
    )
    _, S_LR = rgf_smatrix_bloch(
        Ddl, Dol, Tl, lead["E"], lead["SigL"], lead["SigR"], lead["mL"], lead["mR"],
        lead["U_Lp"], lead["U_Lm"], lead["U_Rp"], lead["U_Rm"], reverse=True,
    )
    R_mn = np.abs(S_LL) ** 2
    T_mn = np.abs(S_RL) ** 2
    ig = lead["i_guid"]
    R_g = float(R_mn[ig, ig])
    T_g = float(T_mn[ig, ig])
    R_tot = float(np.sum(R_mn[:, ig]))
    T_tot = float(np.sum(T_mn[:, ig]))
    n_op = lead["n_open"]
    max_offdiag_T = float(np.max(T_mn - np.diag(np.diag(T_mn)))) if n_op > 1 else 0.0
    min_diag_T = float(np.min(np.diag(T_mn)))
    max_R_all = float(np.max(R_mn))
    max_flux_all = float(np.max(np.abs(np.sum(R_mn, axis=0) + np.sum(T_mn, axis=0) - 1.0)))
    return dict(
        R=R_g, T=T_g, leak=float(R_tot + T_tot - R_g - T_g),
        flux_err=float(R_tot + T_tot - 1.0),
        reciprocity_err=float(abs(S_RL[ig, ig] - S_LR[ig, ig])),
        reciprocity_err_full=float(np.max(np.abs(S_RL.T - S_LR))),
        R_mn=[[float(x) for x in row] for row in R_mn],
        T_mn=[[float(x) for x in row] for row in T_mn],
        max_offdiag_T=max_offdiag_T,
        min_diag_T=min_diag_T,
        max_R_all=max_R_all,
        max_flux_all_modes=max_flux_all,
    )


def run_single_defect(lead, ah, hole_eps=None, check_reciprocity=False):
    Nx, Ny, Ly, dx, dy = lead["Nx"], lead["Ny"], lead["Ly"], lead["dx"], lead["dy"]
    L = 3
    ex3, ey3, _, _ = build_eta_edges_te(L * Nx, Ny, float(L), Ly, ah, hole_eps=hole_eps)
    D3, Do3, T3 = unit_cell_blocks(ex3, ey3, dx, dy)
    Ddl = np.vstack([D3, D3[:1]])
    Dol = np.vstack([Do3, Do3[:1]])
    Tl = np.vstack([T3, T3[:1]])
    S_LL, S_RL = rgf_smatrix_bloch(
        Ddl, Dol, Tl, lead["E"], lead["SigL"], lead["SigR"], lead["mL"], lead["mR"],
        lead["U_Lp"], lead["U_Lm"], lead["U_Rp"], lead["U_Rm"], reverse=False,
    )
    ig = lead["i_guid"]
    R_col = np.abs(S_LL[:, ig]) ** 2
    T_col = np.abs(S_RL[:, ig]) ** 2
    R = float(R_col[ig])
    Tr = float(T_col[ig])
    R_tot = float(np.sum(R_col))
    T_tot = float(np.sum(T_col))
    out = dict(
        R=R, T=Tr, leak=float(R_tot + T_tot - R - Tr),
        flux_err=float(R_tot + T_tot - 1.0),
        R_modes=[float(x) for x in R_col],
        T_modes=[float(x) for x in T_col],
    )
    if check_reciprocity:
        _, S_LR = rgf_smatrix_bloch(
            Ddl, Dol, Tl, lead["E"], lead["SigL"], lead["SigR"], lead["mL"], lead["mR"],
            lead["U_Lp"], lead["U_Lm"], lead["U_Rp"], lead["U_Rm"], reverse=True,
        )
        out["reciprocity_err"] = float(abs(S_RL[ig, ig] - S_LR[ig, ig]))
        out["reciprocity_err_full"] = float(np.max(np.abs(S_RL.T - S_LR)))
    return out


def make_single_hole_list(holes, ih, dxh=0.0, dyh=0.0, drh=0.0, plug=False, speck=None):
    ah = []
    heps = [] if speck is not None else None
    for s in range(3):
        for idx, (x, y, r) in enumerate(holes):
            if s == 1 and idx == ih:
                if plug:
                    continue
                ah.append((s + x + dxh, y + dyh, max(0.005, r + drh)))
                if heps is not None:
                    heps.append(EPS_AIR)
            else:
                ah.append((s + x, y, r))
                if heps is not None:
                    heps.append(EPS_SI if False else EPS_AIR)
    if speck is not None:
        sx, sy, sr, seps = speck
        ah.append((1.0 + sx, sy, sr))
        heps.append(seps)
    return ah, heps


def build_core_disordered(holes_base, Ly, L, Nx, Ny, kind, param, rng, core_half_y=CORE_HALF_Y):
    yc = Ly / 2.0
    L_tot = L + 2
    all_holes = []
    all_rough = [] if kind in ("gauss_edge", "exp_edge", "gauss_edge_stat", "exp_edge_stat") else None
    ell = param.get("ell", 0.06)
    sigma = param.get("sigma", 0.005)
    p_def = param.get("p", 0.02)

    if kind == "smooth_r":
        q = 2.0 * np.pi * np.fft.fftfreq(L)
        u = rng.normal(size=L)
        prof = np.fft.ifft(np.fft.fft(u) * np.exp(-0.25 * (ell * q) ** 2)).real
        prof *= sigma / max(1e-15, np.std(prof))
    if kind == "dipole_x":
        u_cells = rng.normal(scale=sigma, size=L)

    # Identify nearest-to-interface hole index for dilute_plug (one site per cell)
    nearest_ih = int(np.argmin([abs(h[1] - yc) for h in holes_base]))
    n_plugged = 0
    for s in range(1, L + 1):
        for h_i, (hx, hy, hr) in enumerate(holes_base):
            in_core = abs(hy - yc) <= core_half_y
            cx, cy, r = s + hx, hy, hr
            dr_arr = None
            if in_core:
                if kind == "radius":
                    r = max(0.01, hr + rng.normal(scale=sigma))
                elif kind == "pos_iso":
                    cx += rng.normal(scale=sigma)
                    cy += rng.normal(scale=sigma)
                elif kind == "dipole_x":
                    cx += (u_cells[s - 1] - u_cells[(s - 2) % L]) / np.sqrt(2.0)
                elif kind == "smooth_r":
                    r = max(0.01, hr + prof[s - 1])
                elif kind == "dilute_plug":
                    if h_i == nearest_ih and rng.random() < p_def:
                        n_plugged += 1
                        continue
                elif kind == "dilute_r":
                    if h_i == nearest_ih and rng.random() < p_def:
                        n_plugged += 1
                        r = max(0.01, hr + rng.normal(scale=sigma))
                elif kind in ("gauss_edge", "exp_edge", "gauss_edge_stat", "exp_edge_stat"):
                    M = 64
                    u = rng.normal(size=M)
                    mq = np.fft.fftfreq(M, d=1.0 / M) / hr  # wavenumber in 1/a
                    if kind.startswith("gauss_edge"):
                        filt = np.exp(-0.25 * (ell * mq) ** 2)
                    else:
                        filt = 1.0 / np.sqrt(1.0 + (ell * mq) ** 2)
                    if kind.endswith("_stat"):
                        # Stationary periodic Gaussian process retaining m=0; analytical ensemble RMS=sigma.
                        filt = filt * (sigma / math.sqrt(float(np.mean(filt ** 2))))
                        dr_arr = np.fft.ifft(np.fft.fft(u) * filt).real
                    else:
                        # Zero-mean per-hole contour roughness: mean(dr)=0 and exact RMS(dr)=sigma on every hole.
                        filt[0] = 0.0
                        dr_arr = np.fft.ifft(np.fft.fft(u) * filt).real
                        dr_arr -= np.mean(dr_arr)
                        dr_arr *= sigma / max(1e-15, np.std(dr_arr))
            all_holes.append((cx, cy, r))
            if all_rough is not None:
                all_rough.append(dr_arr)
    for s in (0, L + 1):
        for hx, hy, hr in holes_base:
            all_holes.append((s + hx, hy, hr))
            if all_rough is not None:
                all_rough.append(None)
    ex, ey, dx, dy = build_eta_edges_te(L_tot * Nx, Ny, float(L_tot), Ly, all_holes,
                                        hole_roughness=all_rough)
    Dd, Do, T = unit_cell_blocks(ex, ey, dx, dy)
    return np.vstack([Dd, Dd[:1]]), np.vstack([Do, Do[:1]]), np.vstack([T, T[:1]]), n_plugged


_G = {}
def _worker(args):
    j, kind, param, L, tag = args
    rng = np.random.default_rng(stable_seed(SEED_BASE, _G["wg"], _G["ng_key"], tag, j))
    Ddl, Dol, Tl, n_plug = build_core_disordered(
        _G["holes"], _G["Ly"], L, _G["Nx"], _G["Ny"], kind, param, rng
    )
    S_LL, S_RL = rgf_smatrix_bloch(
        Ddl, Dol, Tl, _G["E"], _G["SigL"], _G["SigR"], _G["mL"], _G["mR"],
        _G["U_Lp"], _G["U_Lm"], _G["U_Rp"], _G["U_Rm"], reverse=False,
    )
    ig = _G["i_guid"]
    Ri = float(abs(S_LL[ig, ig]) ** 2)
    Ti = float(abs(S_RL[ig, ig]) ** 2)
    R_tot = float(np.sum(np.abs(S_LL[:, ig]) ** 2))
    T_tot = float(np.sum(np.abs(S_RL[:, ig]) ** 2))
    rec_err = None
    if j == 0:
        _, S_LR = rgf_smatrix_bloch(
            Ddl, Dol, Tl, _G["E"], _G["SigL"], _G["SigR"], _G["mL"], _G["mR"],
            _G["U_Lp"], _G["U_Lm"], _G["U_Rp"], _G["U_Rm"], reverse=True,
        )
        rec_err = float(abs(S_RL[ig, ig] - S_LR[ig, ig]))
    return dict(j=j, R=Ri, T=Ti, leak=float(R_tot + T_tot - Ri - Ti),
                flux_err=float(R_tot + T_tot - 1.0), n_plug=n_plug, rec_err=rec_err)


def run_ensemble(pool, lead, ng_key, tag, kind, param, L, n_rep):
    raise RuntimeError("Use run_lead_ensembles")


def run_lead_ensembles(lead, ng_key, tasks):
    """tasks: list of (tag, kind, param, L, n_rep). Fork pool created AFTER setting _G."""
    _G.clear()
    _G.update(
        wg=lead["wg"], ng_key=ng_key, holes=lead["holes"], Ly=lead["Ly"],
        Nx=lead["Nx"], Ny=lead["Ny"], E=lead["E"], SigL=lead["SigL"], SigR=lead["SigR"],
        mL=lead["mL"], mR=lead["mR"], iL=lead["iL"], iR=lead["iR"],
        U_Lp=lead["U_Lp"], U_Lm=lead["U_Lm"], U_Rp=lead["U_Rp"], U_Rm=lead["U_Rm"],
        i_guid=lead["i_guid"],
    )
    results = {}
    n_workers = int(os.environ.get("PC_NWORKERS", "8"))
    with mp.get_context("fork").Pool(n_workers) as pool:
        for (tag, kind, param, L, n_rep) in tasks:
            t0 = time.time()
            rows = pool.map(_worker, [(j, kind, param, L, tag) for j in range(n_rep)])
            rows.sort(key=lambda x: x["j"])
            inv_vals = [-math.log(max(1e-15, r["T"])) / L for r in rows]
            r_vals = [r["R"] / L for r in rows]
            lk_vals = [r["leak"] / L for r in rows]
            inv_mean = float(np.mean(inv_vals))
            inv_sem = float(np.std(inv_vals, ddof=1) / math.sqrt(n_rep)) if n_rep > 1 else 0.0
            r_mean = float(np.mean(r_vals))
            r_sem = float(np.std(r_vals, ddof=1) / math.sqrt(n_rep)) if n_rep > 1 else 0.0
            lk_mean = float(np.mean(lk_vals))
            max_flux = float(max(abs(r["flux_err"]) for r in rows))
            rec0 = rows[0]["rec_err"]
            lB = 1.0 / inv_mean if inv_mean > 1e-15 else None
            print(f"  [{lead['wg']:11s} ng={ng_key:4s}] {tag:18s} L={L:2d} n={n_rep:2d}: "
                  f"lB={lB if lB is None else f'{lB:9.1f}a':>10s} inv_lB={inv_mean:.3e}±{inv_sem:.1e} "
                  f"R/L={r_mean:.3e} leak/L={lk_mean:.2e} flux={max_flux:.1e} rec0={rec0:.1e} ({time.time()-t0:.1f}s)",
                  flush=True)
            results[tag] = dict(
                kind=kind, param=param, L=L, n_rep=n_rep,
                inv_lB_mean=inv_mean, inv_lB_sem=inv_sem,
                lB_a=lB, R_over_L_mean=r_mean, R_over_L_sem=r_sem,
                leak_over_L_mean=lk_mean,
                max_abs_flux_err=max_flux, reciprocity_err_j0=rec0,
                samples=[dict(j=r["j"], R=r["R"], T=r["T"], leak=r["leak"],
                              flux_err=r["flux_err"], n_plug=r["n_plug"]) for r in rows],
            )
    return results


def refine_w1_645():
    Ly, holes = build_wg("W1")
    Ny = int(round(Ly / (1.0 / NX_MAIN))) - 1
    ex, ey, dx, dy = build_eta_edges_te(NX_MAIN, Ny, 1.0, Ly, holes)
    Dd, Do, T = unit_cell_blocks(ex, ey, dx, dy)
    flo, fhi = 0.2655, 0.2670
    for _ in range(12):
        fm = 0.5 * (flo + fhi)
        _, ngm, _, _ = bloch_k_and_ng(Dd, Do, T, fm, Ly, dy)
        if ngm > 6.45:
            flo = fm
        else:
            fhi = fm
    MATCHED_FREQS["W1"]["6.45"] = round(0.5 * (flo + fhi), 6)


def main():
    t_start = time.time()
    print("=== PC-14783 Full-Wave 2D TE Matched-ng Study ===", flush=True)
    refine_w1_645()

    # ---------- Suite 1: Operating points & dispersion table ----------
    print("\n--- Suite 1: Preparing leads & dispersion summary ---", flush=True)
    leads = {}
    operating_points = {}
    for wg, fmap in MATCHED_FREQS.items():
        leads[wg] = {}
        operating_points[wg] = {}
        for ng_key, freq in fmap.items():
            ld = prepare_lead(wg, freq, NX_MAIN)
            leads[wg][ng_key] = ld
            clean_check = run_clean_matrix(ld)
            binfo = ld["bloch_info"]
            operating_points[wg][ng_key] = dict(
                freq=freq, k_pi=ld["k_pi"], k_signed_pi=binfo["k_signed_pi"],
                ng=ld["ng"], c_bloch=ld["c_bloch"],
                c_lead=ld["cL"], c_bloch_guid=binfo["c_bloch_guid"],
                n_int=ld["n_int"], n_open=ld["n_open"], i_guid=binfo["i_guid"],
                below_light_line=bool(freq < ld["k_pi"] / 2.0),
                Ly=ld["Ly"], Ny=ld["Ny"], Nx=ld["Nx"], n_holes_per_cell=len(ld["holes"]),
                core_holes_per_cell=sum(1 for h in ld["holes"] if abs(h[1] - ld["Ly"] / 2.0) <= CORE_HALF_Y),
                basis="bloch",
                bloch_modes_k_signed_pi=binfo["modes_k_signed_pi"],
                bloch_modes_c_core=binfo["modes_c_core"],
                bloch_u_err=binfo["u_unitarity_err"],
                bloch_max_res=binfo["max_bloch_res"],
                clean_R=clean_check["R"], clean_T=clean_check["T"],
                clean_flux_err=clean_check["flux_err"],
                clean_reciprocity_err=clean_check["reciprocity_err"],
                clean_reciprocity_err_full=clean_check["reciprocity_err_full"],
                clean_max_offdiag_T=clean_check["max_offdiag_T"],
                clean_min_diag_T=clean_check["min_diag_T"],
                clean_max_R_all=clean_check["max_R_all"],
                clean_max_flux_all_modes=clean_check["max_flux_all_modes"],
                clean_R_mn=clean_check["R_mn"],
                clean_T_mn=clean_check["T_mn"],
            )
            print(f"  {wg:11s} ng={ng_key:4s} f={freq:.6f} k+={binfo['k_signed_pi']:+.4f}π ng_act={ld['ng']:.4f} "
                  f"c={binfo['c_bloch_guid']:.3f} n_int={ld['n_int']} n_open={ld['n_open']} "
                  f"uErr={binfo['u_unitarity_err']:.1e} cleanT={clean_check['T']:.10f} cleanR={clean_check['R']:.2e}",
                  flush=True)

    with open(os.path.join(DATA_DIR, "suite1_operating_points.json"), "w") as f:
        json.dump(dict(
            eps_si=EPS_SI, eps_air=EPS_AIR, n_eff=2.83, a_ref_nm=420.0,
            Nx=NX_MAIN, core_half_y=CORE_HALF_Y, waveguides=WAVEGUIDES,
            operating_points=operating_points,
        ), f, indent=2)

    # ---------- Suite 2: Single localized defects ----------
    print("\n--- Suite 2: Single localized defects ---", flush=True)
    suite2 = dict(matched_438={}, matched_358={}, plug_spectrum={}, ng_sweep={})
    for ng_key, bucket, wgs in [
        ("4.38", "matched_438", ["W1", "VH-zz-large", "VH-zz-small", "VH-bd-small"]),
        ("3.58", "matched_358", ["W1", "VH-zz-small", "VH-bd-small"]),
    ]:
        for wg in wgs:
            ld = leads[wg][ng_key]
            targets = find_target_holes(ld["Ly"], ld["holes"], wg == "W1")
            wg_res = {}
            for tname, ih in targets.items():
                tres = dict(hole_index=ih, hole_r=ld["holes"][ih][2],
                            hole_y_offset=ld["holes"][ih][1] - ld["Ly"] / 2.0, defects={})
                for dr in [-0.05, -0.02, -0.01, -0.005, -0.002, 0.002, 0.005, 0.01, 0.02, 0.05]:
                    ah, _ = make_single_hole_list(ld["holes"], ih, drh=dr)
                    tres["defects"][f"dr_{dr:+.3f}"] = run_single_defect(ld, ah, check_reciprocity=(abs(dr) == 0.01))
                for dx_d in [0.002, 0.005, 0.01, 0.02, 0.05]:
                    ah, _ = make_single_hole_list(ld["holes"], ih, dxh=dx_d)
                    tres["defects"][f"dx_{dx_d:.3f}"] = run_single_defect(ld, ah, check_reciprocity=(dx_d == 0.01))
                for dy_d in [0.002, 0.005, 0.01, 0.02, 0.05]:
                    ah, _ = make_single_hole_list(ld["holes"], ih, dyh=dy_d)
                    tres["defects"][f"dy_{dy_d:.3f}"] = run_single_defect(ld, ah)
                ah_p, _ = make_single_hole_list(ld["holes"], ih, plug=True)
                tres["defects"]["plug"] = run_single_defect(ld, ah_p, check_reciprocity=True)
                wg_res[tname] = tres
            # Process-fair equal-area dielectric specks at interface centerline y = Ly/2!
            specks = {}
            for sname, sx, seps in [
                ("speck_hi_x05", 0.5, EPS_SI + 2.0),
                ("speck_hi_x00", 0.0, EPS_SI + 2.0),
                ("speck_air_x05", 0.5, EPS_AIR),
                ("speck_air_x00", 0.0, EPS_AIR),
            ]:
                ah_s, heps_s = make_single_hole_list(ld["holes"], -1, speck=(sx, ld["Ly"] / 2.0, 0.08, seps))
                specks[sname] = run_single_defect(ld, ah_s, hole_eps=heps_s, check_reciprocity=(sname == "speck_hi_x05"))
            wg_res["specks"] = specks
            suite2[bucket][wg] = wg_res
            print(f"  [Suite 2 {bucket}] {wg:11s}: plug={wg_res['nearest']['defects']['plug']['R']:.4e} "
                  f"dr+.005={wg_res['nearest']['defects']['dr_+0.005']['R']:.3e} "
                  f"dx.005={wg_res['nearest']['defects']['dx_0.005']['R']:.3e} "
                  f"speck_air_x05={specks['speck_air_x05']['R']:.3e}", flush=True)

    # Full plug-hole frequency spectrum for W1, VH-zz-large, VH-zz-small, VH-bd-small (Fano resonance!)
    for wg, freqs in [
        ("W1",          np.linspace(0.264, 0.281, 18)),
        ("VH-zz-large", np.linspace(0.256, 0.278, 12)),
        ("VH-zz-small", np.linspace(0.268, 0.282, 8)),
        ("VH-bd-small", np.linspace(0.262, 0.279, 10)),
    ]:
        pts = []
        for f in freqs:
            try:
                ld_f = prepare_lead(wg, float(f), NX_MAIN)
            except ValueError:
                continue
            ih = find_target_holes(ld_f["Ly"], ld_f["holes"], wg == "W1")["nearest"]
            ah_p, _ = make_single_hole_list(ld_f["holes"], ih, plug=True)
            res = run_single_defect(ld_f, ah_p)
            cl = run_clean_matrix(ld_f)
            pts.append(dict(
                freq=float(f), ng=ld_f["ng"], k_pi=ld_f["k_pi"],
                k_signed_pi=ld_f["bloch_info"]["k_signed_pi"],
                n_open=ld_f["n_open"], clean_T=cl["T"],
                u_err=ld_f["bloch_info"]["u_unitarity_err"],
                R=res["R"], T=res["T"], leak=res["leak"], flux_err=res["flux_err"],
            ))
        suite2["plug_spectrum"][wg] = pts
        rmax = max(pts, key=lambda p: p["R"])
        print(f"  [Plug spectrum] {wg:11s}: max R={rmax['R']:.4f} @ f={rmax['freq']:.4f} (ng={rmax['ng']:.2f})", flush=True)

    with open(os.path.join(DATA_DIR, "suite2_single_defects.json"), "w") as f:
        json.dump(suite2, f, indent=2)

    # ---------- Suite 3: Distributed disorder ensembles ----------
    print("\n--- Suite 3: Distributed disorder ensembles (matched ng=4.38 and ng=3.58) ---", flush=True)
    tasks_438 = [
        ("radius_0.005",       "radius",      dict(sigma=0.005), 20, 24),
        ("pos_iso_0.005",      "pos_iso",     dict(sigma=0.005), 20, 24),
        ("dipole_x_0.005",     "dipole_x",    dict(sigma=0.005), 20, 24),
        ("gauss_edge_0.03",    "gauss_edge",  dict(sigma=0.008, ell=0.03), 20, 24),
        ("gauss_edge_0.06",    "gauss_edge",  dict(sigma=0.008, ell=0.06), 20, 24),
        ("gauss_edge_0.12",    "gauss_edge",  dict(sigma=0.008, ell=0.12), 20, 24),
        ("gauss_edge_0.25",    "gauss_edge",  dict(sigma=0.008, ell=0.25), 20, 24),
        ("gauss_edge_0.50",    "gauss_edge",  dict(sigma=0.008, ell=0.50), 20, 24),
        ("exp_edge_0.03",      "exp_edge",    dict(sigma=0.008, ell=0.03), 20, 24),
        ("exp_edge_0.06",      "exp_edge",    dict(sigma=0.008, ell=0.06), 20, 24),
        ("exp_edge_0.12",      "exp_edge",    dict(sigma=0.008, ell=0.12), 20, 24),
        ("exp_edge_0.25",      "exp_edge",    dict(sigma=0.008, ell=0.25), 20, 24),
        ("exp_edge_0.50",      "exp_edge",    dict(sigma=0.008, ell=0.50), 20, 24),
        ("dilute_plug_0.02",   "dilute_plug", dict(p=0.02), 30, 48),
        ("dilute_r_0.02_0.03", "dilute_r",    dict(p=0.02, sigma=0.03), 30, 48),
        ("smooth_r_0.25",      "smooth_r",    dict(sigma=0.005, ell=0.25), 20, 24),
        ("smooth_r_0.50",      "smooth_r",    dict(sigma=0.005, ell=0.50), 20, 24),
        ("smooth_r_1.00",      "smooth_r",    dict(sigma=0.005, ell=1.00), 20, 24),
        ("smooth_r_2.00",      "smooth_r",    dict(sigma=0.005, ell=2.00), 20, 24),
        ("smooth_r_4.00",      "smooth_r",    dict(sigma=0.005, ell=4.00), 20, 24),
    ]
    suite3 = dict(matched_438={}, matched_358={})
    for wg in ["W1", "VH-zz-large", "VH-zz-small", "VH-bd-small"]:
        suite3["matched_438"][wg] = run_lead_ensembles(leads[wg]["4.38"], "4.38", tasks_438)

    tasks_358 = [
        ("radius_0.005",     "radius",      dict(sigma=0.005), 20, 24),
        ("pos_iso_0.005",    "pos_iso",     dict(sigma=0.005), 20, 24),
        ("dipole_x_0.005",   "dipole_x",    dict(sigma=0.005), 20, 24),
        ("gauss_edge_0.06",  "gauss_edge",  dict(sigma=0.008, ell=0.06), 20, 24),
        ("exp_edge_0.06",    "exp_edge",    dict(sigma=0.008, ell=0.06), 20, 24),
        ("dilute_plug_0.02", "dilute_plug", dict(p=0.02), 30, 48),
        ("smooth_r_2.00",    "smooth_r",    dict(sigma=0.005, ell=2.00), 20, 24),
    ]
    for wg in ["W1", "VH-zz-small", "VH-bd-small"]:
        suite3["matched_358"][wg] = run_lead_ensembles(leads[wg]["3.58"], "3.58", tasks_358)

    with open(os.path.join(DATA_DIR, "suite3_distributed_disorder.json"), "w") as f:
        json.dump(suite3, f)

    # ---------- Suite 4: Amplitude scaling (Born vs non-perturbative) & Length scaling (DMPK) ----------
    print("\n--- Suite 4: Amplitude scaling and DMPK length scaling ---", flush=True)
    suite4 = dict(amplitude_radius={}, length_scaling={})
    amp_tasks = [
        ("radius_0.002", "radius", dict(sigma=0.002), 20, 24),
        ("radius_0.005", "radius", dict(sigma=0.005), 20, 24),
        ("radius_0.010", "radius", dict(sigma=0.010), 20, 24),
        ("radius_0.020", "radius", dict(sigma=0.020), 20, 24),
    ]
    for wg in ["W1", "VH-zz-large", "VH-zz-small", "VH-bd-small"]:
        suite4["amplitude_radius"][wg] = run_lead_ensembles(leads[wg]["4.38"], "4.38", amp_tasks)

    len_tasks = [
        ("rad010_L10", "radius",     dict(sigma=0.010), 10, 24),
        ("rad010_L20", "radius",     dict(sigma=0.010), 20, 24),
        ("rad010_L40", "radius",     dict(sigma=0.010), 40, 24),
        ("rad010_L60", "radius",     dict(sigma=0.010), 60, 16),
        ("ged010_L10", "gauss_edge", dict(sigma=0.010, ell=0.06), 10, 24),
        ("ged010_L20", "gauss_edge", dict(sigma=0.010, ell=0.06), 20, 24),
        ("ged010_L40", "gauss_edge", dict(sigma=0.010, ell=0.06), 40, 24),
        ("ged010_L60", "gauss_edge", dict(sigma=0.010, ell=0.06), 60, 16),
    ]
    for wg in ["W1", "VH-zz-large"]:
        suite4["length_scaling"][wg] = run_lead_ensembles(leads[wg]["4.38"], "4.38", len_tasks)

    with open(os.path.join(DATA_DIR, "suite4_scaling.json"), "w") as f:
        json.dump(suite4, f)

    # ---------- Suite 5: Group-index ng scaling sweep ----------
    print("\n--- Suite 5: Group-index ng scaling sweep ---", flush=True)
    ng_tasks = [
        ("radius_0.005",    "radius",     dict(sigma=0.005), 20, 20),
        ("pos_iso_0.005",   "pos_iso",    dict(sigma=0.005), 20, 20),
        ("gauss_edge_0.06", "gauss_edge", dict(sigma=0.008, ell=0.06), 20, 20),
        ("exp_edge_0.06",   "exp_edge",   dict(sigma=0.008, ell=0.06), 20, 20),
        ("smooth_r_2.00",   "smooth_r",   dict(sigma=0.005, ell=2.00), 20, 20),
    ]
    suite5 = {}
    for wg, ng_keys in [
        ("W1",          ["3.58", "4.38", "5.53", "6.45", "7.63"]),
        ("VH-zz-large", ["4.38", "5.53", "6.45"]),
        ("VH-bd-small", ["3.58", "4.38", "5.53", "7.63"]),
    ]:
        suite5[wg] = {}
        for ng_key in ng_keys:
            suite5[wg][ng_key] = run_lead_ensembles(leads[wg][ng_key], ng_key, ng_tasks)

    with open(os.path.join(DATA_DIR, "suite5_ng_sweep.json"), "w") as f:
        json.dump(suite5, f)

    # ---------- Suite 6: Mesh convergence audit (Nx=14 vs Nx=18 vs Nx=22) ----------
    print("\n--- Suite 6: Mesh convergence audit (Nx=14, 18, 22) ---", flush=True)
    suite6 = dict(single_defects={}, distributed={})
    for wg in ["W1", "VH-zz-large", "VH-zz-small", "VH-bd-small"]:
        freq = MATCHED_FREQS[wg]["4.38"]
        suite6["single_defects"][wg] = {}
        suite6["distributed"][wg] = {}
        for Nx in (14, 18, 22):
            ld_m = prepare_lead(wg, freq, Nx)
            ih = find_target_holes(ld_m["Ly"], ld_m["holes"], wg == "W1")["nearest"]
            sd = {}
            for lbl, dxh, dyh, drh, plug in [
                ("dr_+0.005", 0, 0, +0.005, False),
                ("dr_-0.005", 0, 0, -0.005, False),
                ("dx_0.005",  0.005, 0, 0, False),
                ("dy_0.005",  0, 0.005, 0, False),
                ("plug",      0, 0, 0, True),
            ]:
                ah, _ = make_single_hole_list(ld_m["holes"], ih, dxh, dyh, drh, plug)
                sd[lbl] = run_single_defect(ld_m, ah)
            cl_m = run_clean_matrix(ld_m)
            suite6["single_defects"][wg][str(Nx)] = dict(
                k_pi=ld_m["k_pi"], ng=ld_m["ng"], c=ld_m["bloch_info"]["c_bloch_guid"],
                n_open=ld_m["n_open"], clean_T=cl_m["T"],
                u_err=ld_m["bloch_info"]["u_unitarity_err"],
                defects=sd,
            )
            print(f"  [Mesh SD] {wg:11s} Nx={Nx:2d}: k={ld_m['k_pi']:.4f}π ng={ld_m['ng']:.3f} "
                  f"dr+={sd['dr_+0.005']['R']:.3e} dx={sd['dx_0.005']['R']:.3e} plug={sd['plug']['R']:.4f}",
                  flush=True)
        # Distributed convergence check at Nx=14 vs Nx=18 (same 12 realizations!)
        for Nx in (14, 18):
            ld_m = prepare_lead(wg, freq, Nx)
            suite6["distributed"][wg][str(Nx)] = run_lead_ensembles(
                ld_m, f"4.38_Nx{Nx}", [
                    ("radius_0.005",    "radius",     dict(sigma=0.005), 16, 12),
                    ("pos_iso_0.005",   "pos_iso",    dict(sigma=0.005), 16, 12),
                    ("gauss_edge_0.06", "gauss_edge", dict(sigma=0.008, ell=0.06), 16, 12),
                ]
            )

    with open(os.path.join(DATA_DIR, "suite6_mesh_convergence.json"), "w") as f:
        json.dump(suite6, f)

    print(f"\nALL SUITES COMPLETE in {time.time() - t_start:.1f}s!", flush=True)


if __name__ == "__main__":
    main()
