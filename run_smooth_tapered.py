"""
Supplemental Suite 8:
  (a) Smoothly tapered (raised-cosine 8a ends, L=40a) longitudinal correlated
      radius modulation smooth_r_tapered across ell_x in {0.25, 0.50, 1.0, 2.0, 4.0}
      eliminating the abrupt lead-interface impedance-step artifact.
  (b) Off-center equal-area dielectric specks (y = Ly/2 + 0.30a) vs centerline.
  (c) Fine scan of VH-zz-large dr destructive-interference dip (0.010..0.030).
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import json, math, time, multiprocessing as mp
import numpy as np

from maxwell2d import EPS_SI, EPS_AIR, build_eta_edges_te, unit_cell_blocks, rgf_smatrix_bloch
from run_study import (
    SEED_BASE, NX_MAIN, CORE_HALF_Y, MATCHED_FREQS, DATA_DIR,
    prepare_lead, stable_seed, make_single_hole_list, run_single_defect, find_target_holes
)

def build_tapered_smooth(holes_base, Ly, L, Nx, Ny, ell, sigma, rng, taper=8):
    yc = Ly / 2.0
    L_tot = L + 2
    q = 2.0 * np.pi * np.fft.fftfreq(L)
    u = rng.normal(size=L)
    prof = np.fft.ifft(np.fft.fft(u) * np.exp(-0.25 * (ell * q) ** 2)).real
    # Smooth raised-cosine taper on first/last `taper` cells so value AND slope vanish at s=0, L+1
    win = np.ones(L)
    idx = np.arange(taper)
    ramp = 0.5 * (1.0 - np.cos(np.pi * (idx + 0.5) / taper))
    win[:taper] = ramp
    win[-taper:] = ramp[::-1]
    # Normalize RMS on the flat interior to sigma, then apply window
    interior = prof[taper:-taper]
    prof = prof * (sigma / max(1e-15, np.std(interior))) * win
    L_eff = float(np.sum(win ** 2))  # effective variance-weighted length in units of a!

    all_holes = []
    for s in range(1, L + 1):
        dr_s = float(prof[s - 1])
        for hx, hy, hr in holes_base:
            r = max(0.01, hr + dr_s) if abs(hy - yc) <= CORE_HALF_Y else hr
            all_holes.append((s + hx, hy, r))
    for s in (0, L + 1):
        for hx, hy, hr in holes_base:
            all_holes.append((s + hx, hy, hr))
    ex, ey, dx, dy = build_eta_edges_te(L_tot * Nx, Ny, float(L_tot), Ly, all_holes)
    Dd, Do, T = unit_cell_blocks(ex, ey, dx, dy)
    return np.vstack([Dd, Dd[:1]]), np.vstack([Do, Do[:1]]), np.vstack([T, T[:1]]), L_eff

_G = {}
def _worker_sm(args):
    j, ell, sigma, L, taper = args
    rng = np.random.default_rng(stable_seed(SEED_BASE, _G["wg"], _G["ng_key"], f"sm_tap_{ell:.2f}", j))
    Ddl, Dol, Tl, L_eff = build_tapered_smooth(
        _G["holes"], _G["Ly"], L, _G["Nx"], _G["Ny"], ell, sigma, rng, taper=taper
    )
    S_LL, S_RL = rgf_smatrix_bloch(
        Ddl, Dol, Tl, _G["E"], _G["SigL"], _G["SigR"], _G["mL"], _G["mR"],
        _G["U_Lp"], _G["U_Lm"], _G["U_Rp"], _G["U_Rm"], reverse=False,
    )
    ig = _G["i_guid"]
    Ri = float(abs(S_LL[ig, ig]) ** 2)
    Ti = float(abs(S_RL[ig, ig]) ** 2)
    Rt = float(np.sum(np.abs(S_LL[:, ig]) ** 2))
    Tt = float(np.sum(np.abs(S_RL[:, ig]) ** 2))
    return dict(j=j, R=Ri, T=Ti, leak=float(Rt + Tt - Ri - Ti), flux_err=float(Rt + Tt - 1.0), L_eff=L_eff)

def main():
    t0 = time.time()
    out = dict(tapered_smooth_438={}, tapered_smooth_358={}, offcenter_specks_438={}, zz_large_dr_dip={})
    ells = [0.25, 0.50, 1.00, 2.00, 4.00]
    L, taper, sigma = 40, 8, 0.005
    n_workers = int(os.environ.get("PC_NWORKERS", "8"))

    print("=== Suite 8a: Tapered smooth_r (L=40, taper=8; n=256 for W1/VH-zz-large ell=0.25,0.50) @ ng=4.38 ===", flush=True)
    for wg in ["W1", "VH-zz-large", "VH-zz-small", "VH-bd-small"]:
        ld = prepare_lead(wg, MATCHED_FREQS[wg]["4.38"], NX_MAIN)
        _G.clear()
        _G.update(wg=wg, ng_key="4.38", holes=ld["holes"], Ly=ld["Ly"], Nx=ld["Nx"], Ny=ld["Ny"],
                  E=ld["E"], SigL=ld["SigL"], SigR=ld["SigR"], mL=ld["mL"], mR=ld["mR"],
                  U_Lp=ld["U_Lp"], U_Lm=ld["U_Lm"], U_Rp=ld["U_Rp"], U_Rm=ld["U_Rm"], i_guid=ld["i_guid"])
        out["tapered_smooth_438"][wg] = {}
        with mp.get_context("fork").Pool(n_workers) as pool:
            for ell in ells:
                n_rep = 256 if (wg in ("W1", "VH-zz-large") and ell in (0.25, 0.50)) else 16
                rows = pool.map(_worker_sm, [(j, ell, sigma, L, taper) for j in range(n_rep)])
                rows.sort(key=lambda x: x["j"])
                L_eff = rows[0]["L_eff"]
                rm = float(np.mean([r["R"] / L_eff for r in rows]))
                rsem = float(np.std([r["R"] / L_eff for r in rows], ddof=1) / math.sqrt(n_rep))
                im = float(np.mean([-math.log(max(1e-15, r["T"])) / L_eff for r in rows]))
                lkm = float(np.mean([r["leak"] / L_eff for r in rows]))
                out["tapered_smooth_438"][wg][f"ell_{ell:.2f}"] = dict(
                    ell=ell, sigma=sigma, L=L, taper=taper, L_eff=L_eff, n_rep=n_rep,
                    R_over_L_mean=rm, R_over_L_sem=rsem, inv_lB_mean=im, leak_over_L_mean=lkm,
                    max_abs_flux_err=float(max(abs(r["flux_err"]) for r in rows)), samples=rows,
                )
                print(f"  {wg:11s} ell={ell:4.2f} (n={n_rep:3d}): R/L={rm:.3e}±{rsem:.1e}  inv_lB={im:.3e}  leak/L={lkm:.2e}", flush=True)

    print("\n=== Suite 8a2: Tapered smooth_r @ strictly single-mode ng=3.58 ===", flush=True)
    n_rep = 16
    for wg in ["W1", "VH-zz-small", "VH-bd-small"]:
        ld = prepare_lead(wg, MATCHED_FREQS[wg]["3.58"], NX_MAIN)
        _G.clear()
        _G.update(wg=wg, ng_key="3.58", holes=ld["holes"], Ly=ld["Ly"], Nx=ld["Nx"], Ny=ld["Ny"],
                  E=ld["E"], SigL=ld["SigL"], SigR=ld["SigR"], mL=ld["mL"], mR=ld["mR"],
                  U_Lp=ld["U_Lp"], U_Lm=ld["U_Lm"], U_Rp=ld["U_Rp"], U_Rm=ld["U_Rm"], i_guid=ld["i_guid"])
        out["tapered_smooth_358"][wg] = {}
        with mp.get_context("fork").Pool(n_workers) as pool:
            for ell in [0.50, 2.00, 4.00]:
                rows = pool.map(_worker_sm, [(j, ell, sigma, L, taper) for j in range(n_rep)])
                rows.sort(key=lambda x: x["j"])
                L_eff = rows[0]["L_eff"]
                rm = float(np.mean([r["R"] / L_eff for r in rows]))
                im = float(np.mean([-math.log(max(1e-15, r["T"])) / L_eff for r in rows]))
                out["tapered_smooth_358"][wg][f"ell_{ell:.2f}"] = dict(
                    ell=ell, sigma=sigma, L=L, taper=taper, L_eff=L_eff, n_rep=n_rep,
                    R_over_L_mean=rm, inv_lB_mean=im,
                    max_abs_flux_err=float(max(abs(r["flux_err"]) for r in rows)), samples=rows,
                )
                print(f"  {wg:11s} ell={ell:4.2f}: R/L={rm:.3e}  inv_lB={im:.3e}", flush=True)

    print("\n=== Suite 8b: Off-center specks (y = Ly/2 + 0.30a) @ ng=4.38 ===", flush=True)
    for wg in ["W1", "VH-zz-large", "VH-zz-small", "VH-bd-small"]:
        ld = prepare_lead(wg, MATCHED_FREQS[wg]["4.38"], NX_MAIN)
        sp = {}
        for sname, sx, sy_off, seps in [
            ("air_x05_y030", 0.5, +0.30, EPS_AIR),
            ("air_x00_y030", 0.0, +0.30, EPS_AIR),
            ("hi_x05_y030",  0.5, +0.30, EPS_SI + 2.0),
            ("hi_x00_y030",  0.0, +0.30, EPS_SI + 2.0),
        ]:
            ah_s, heps_s = make_single_hole_list(ld["holes"], -1, speck=(sx, ld["Ly"]/2.0 + sy_off, 0.08, seps))
            sp[sname] = run_single_defect(ld, ah_s, hole_eps=heps_s)
        out["offcenter_specks_438"][wg] = sp
        print(f"  {wg:11s}: air_x05={sp['air_x05_y030']['R']:.3e} air_x00={sp['air_x00_y030']['R']:.3e} "
              f"hi_x05={sp['hi_x05_y030']['R']:.3e} hi_x00={sp['hi_x00_y030']['R']:.3e}", flush=True)

    print("\n=== Suite 8c: VH-zz-large fine dr dip scan @ ng=4.38 ===", flush=True)
    ld = prepare_lead("VH-zz-large", MATCHED_FREQS["VH-zz-large"]["4.38"], NX_MAIN)
    ih = find_target_holes(ld["Ly"], ld["holes"], False)["nearest"]
    for dr in [0.010, 0.014, 0.016, 0.018, 0.020, 0.022, 0.025, 0.030]:
        ah, _ = make_single_hole_list(ld["holes"], ih, drh=dr)
        res = run_single_defect(ld, ah)
        out["zz_large_dr_dip"][f"dr_{dr:+.3f}"] = res
        print(f"  dr={dr:+.3f}: R={res['R']:.6e}", flush=True)

    p = os.path.join(DATA_DIR, "suite8_tapered_and_specks.json")
    with open(p, "w") as f:
        json.dump(out, f)
    print(f"Done in {time.time()-t0:.1f}s -> {p}", flush=True)

if __name__ == "__main__":
    main()
