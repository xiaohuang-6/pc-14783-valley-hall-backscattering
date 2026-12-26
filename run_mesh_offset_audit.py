"""
Generates Suite 10 (data/suite10_mesh_offset_audit.json.gz):
  1. Single-defect mesh-refinement (Nx in {14, 18, 22, 28, 32}) and grid-offset
     sensitivity (quarter-cell dx/4, quarter-cell (dx/4, dy/4), half-cell (dx/2, dy/2))
     in the exact Bloch-mode basis for:
       - ng = 3.58 (W1, VH-zz-small, VH-bd-small): dy_0.002..0.050, dr_-0.050..+0.050,
         plug, and second_sublattice plug (auditing Section 2(d)).
       - ng = 4.38 (W1, VH-zz-large, VH-zz-small, VH-bd-small): dr_+0.010..+0.030,
         dr_+/-0.005, dx_0.005, dy_0.005, plug, second_sublattice plug, and specks
         (auditing Section 2(c), Suite 6 single defects, and Sections 2(a)-2(b)).
  2. Distributed-disorder grid-offset check at ng = 4.38 (Nx = 14, offset = (dx/4, dy/4)
     and (dx/4, 0)) for radius_0.005, pos_iso_0.005, and gauss_edge_0.06 (L=16, n_rep=12).
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

import json
import time
import numpy as np

from maxwell2d import EPS_SI, EPS_AIR
from run_study import (
    DATA_DIR, MATCHED_FREQS, build_wg, prepare_lead,
    make_single_hole_list, run_single_defect, run_clean_matrix, run_lead_ensembles,
)


def resolve_shift(wg, Nx, sx_mode, sy_mode):
    Ly, _ = build_wg(wg)
    Ny = int(round(Ly / (1.0 / Nx))) - 1
    dx = 1.0 / Nx
    dy = Ly / (Ny + 1)
    sx = 0.25 * dx if sx_mode == "qdx" else (0.5 * dx if sx_mode == "hdx" else float(sx_mode))
    sy = 0.25 * dy if sy_mode == "qdy" else (0.5 * dy if sy_mode == "hdy" else float(sy_mode))
    return sx, sy


def find_targets_shifted(Ly, holes, is_w1, sy):
    yc = Ly / 2.0 + sy
    ih1 = int(np.argmin([abs(h[1] - yc) for h in holes]))
    if is_w1:
        return {"nearest": ih1}
    r1 = holes[ih1][2]
    other = [i for i, h in enumerate(holes) if abs(h[2] - r1) > 1e-4]
    ih2 = int(min(other, key=lambda i: abs(holes[i][1] - yc)))
    return {"nearest": ih1, "second_sublattice": ih2}


def main():
    t0 = time.time()
    print("=== Suite 10: Mesh & Grid-Offset Convergence Audit (Bloch basis) ===", flush=True)
    grid_cfgs = [
        ("N14_s0",       14, 0.0,   0.0),
        ("N14_qdx",      14, "qdx", 0.0),
        ("N14_qdxdy",    14, "qdx", "qdy"),
        ("N14_hdxdy",    14, "hdx", "hdy"),
        ("N18_s0",       18, 0.0,   0.0),
        ("N22_s0",       22, 0.0,   0.0),
        ("N28_s0",       28, 0.0,   0.0),
        ("N32_s0",       32, 0.0,   0.0),
    ]

    out = dict(
        grid_configs=[dict(label=lbl, Nx=nx, sx_mode=sxm, sy_mode=sym) for lbl, nx, sxm, sym in grid_cfgs],
        single_358={},
        single_438={},
        distributed_offset_438={},
    )

    print("\n--- 10a: Single defects @ ng=3.58 ---", flush=True)
    for lbl, Nx, sxm, sym in grid_cfgs:
        t1 = time.time()
        entry = {}
        for wg in ["W1", "VH-zz-small", "VH-bd-small"]:
            sx, sy = resolve_shift(wg, Nx, sxm, sym)
            ld = prepare_lead(wg, MATCHED_FREQS[wg]["3.58"], Nx, shift_x=sx, shift_y=sy)
            cl = run_clean_matrix(ld)
            tgts = find_targets_shifted(ld["Ly"], ld["holes"], wg == "W1", sy)
            ih = tgts["nearest"]
            defs = {}
            for dy_d in [0.002, 0.005, 0.010, 0.020, 0.050]:
                ah, _ = make_single_hole_list(ld["holes"], ih, dyh=dy_d)
                defs[f"dy_{dy_d:.3f}"] = run_single_defect(ld, ah)["R"]
            for dr_d in [-0.050, -0.020, -0.010, -0.005, -0.002, 0.002, 0.005, 0.010, 0.020, 0.050]:
                ah, _ = make_single_hole_list(ld["holes"], ih, drh=dr_d)
                defs[f"dr_{dr_d:+.3f}"] = run_single_defect(ld, ah)["R"]
            ah_p, _ = make_single_hole_list(ld["holes"], ih, plug=True)
            defs["plug"] = run_single_defect(ld, ah_p)["R"]
            if "second_sublattice" in tgts:
                ah_p2, _ = make_single_hole_list(ld["holes"], tgts["second_sublattice"], plug=True)
                defs["plug_2nd"] = run_single_defect(ld, ah_p2)["R"]
            entry[wg] = dict(
                Nx=Nx, shift_x=sx, shift_y=sy, n_open=ld["n_open"], clean_T=cl["T"],
                u_err=ld["bloch_info"]["u_unitarity_err"], R=defs,
            )
        out["single_358"][lbl] = entry
        zzs_r = entry["VH-zz-small"]["R"]
        bds_r = entry["VH-bd-small"]["R"]
        w1_r = entry["W1"]["R"]
        print(f"  {lbl:10s} ({time.time()-t1:4.1f}s) zzs/W1 dy.020={zzs_r['dy_0.020']/w1_r['dy_0.020']:.3f} "
              f"bds/W1 dr-.020={bds_r['dr_-0.020']/w1_r['dr_-0.020']:.3f} "
              f"dr+.050={bds_r['dr_+0.050']/w1_r['dr_+0.050']:.3f} "
              f"plug(zzs,bds)/W1=({zzs_r['plug']/w1_r['plug']:.4f},{bds_r['plug']/w1_r['plug']:.4f})", flush=True)

    print("\n--- 10b: Single defects & specks @ ng=4.38 ---", flush=True)
    for lbl, Nx, sxm, sym in grid_cfgs:
        t1 = time.time()
        entry = {}
        for wg in ["W1", "VH-zz-large", "VH-zz-small", "VH-bd-small"]:
            sx, sy = resolve_shift(wg, Nx, sxm, sym)
            ld = prepare_lead(wg, MATCHED_FREQS[wg]["4.38"], Nx, shift_x=sx, shift_y=sy)
            cl = run_clean_matrix(ld)
            tgts = find_targets_shifted(ld["Ly"], ld["holes"], wg == "W1", sy)
            ih = tgts["nearest"]
            defs = {}
            for dname, dxh, dyh, drh, plug in [
                ("dr_+0.005", 0, 0, +0.005, False),
                ("dr_-0.005", 0, 0, -0.005, False),
                ("dr_+0.010", 0, 0, +0.010, False),
                ("dr_+0.020", 0, 0, +0.020, False),
                ("dr_+0.030", 0, 0, +0.030, False),
                ("dx_0.005",  0.005, 0, 0, False),
                ("dy_0.005",  0, 0.005, 0, False),
                ("plug",      0, 0, 0, True),
            ]:
                ah, _ = make_single_hole_list(ld["holes"], ih, dxh=dxh, dyh=dyh, drh=drh, plug=plug)
                defs[dname] = run_single_defect(ld, ah)["R"]
            if "second_sublattice" in tgts:
                ah_p2, _ = make_single_hole_list(ld["holes"], tgts["second_sublattice"], plug=True)
                defs["plug_2nd"] = run_single_defect(ld, ah_p2)["R"]
            for sname, spx, spy, seps in [
                ("speck_air_x05", 0.5, 0.0, EPS_AIR),
                ("speck_hi_x05",  0.5, 0.0, EPS_SI + 2.0),
                ("air_x05_y030",  0.5, 0.30, EPS_AIR),
                ("hi_x05_y030",   0.5, 0.30, EPS_SI + 2.0),
                ("air_x00_y030",  0.0, 0.30, EPS_AIR),
                ("hi_x00_y030",   0.0, 0.30, EPS_SI + 2.0),
            ]:
                ah_s, heps_s = make_single_hole_list(
                    ld["holes"], -1, speck=((spx + sx) % 1.0, ld["Ly"] / 2.0 + sy + spy, 0.08, seps)
                )
                defs[sname] = run_single_defect(ld, ah_s, hole_eps=heps_s)["R"]
            entry[wg] = dict(
                Nx=Nx, shift_x=sx, shift_y=sy, n_open=ld["n_open"], clean_T=cl["T"],
                u_err=ld["bloch_info"]["u_unitarity_err"], R=defs,
            )
        out["single_438"][lbl] = entry
        zzl_r = entry["VH-zz-large"]["R"]
        zzs_r = entry["VH-zz-small"]["R"]
        bds_r = entry["VH-bd-small"]["R"]
        w1_r = entry["W1"]["R"]
        print(f"  {lbl:10s} ({time.time()-t1:4.1f}s) zzl/W1 dr+.020={zzl_r['dr_+0.020']/w1_r['dr_+0.020']:.3f} "
              f"W1_dy.005={w1_r['dy_0.005']:.2e} "
              f"plug(zzl,zzs,bds)/W1=({zzl_r['plug']/w1_r['plug']:.3f},{zzs_r['plug']/w1_r['plug']:.4f},{bds_r['plug']/w1_r['plug']:.5f}) "
              f"sp_air30={zzl_r['air_x05_y030']/w1_r['air_x05_y030']:.1f} sp_hi30={zzl_r['hi_x05_y030']/w1_r['hi_x05_y030']:.1f}",
              flush=True)

    print("\n--- 10c: Distributed grid-offset check @ ng=4.38 (Nx=14, L=16, n_rep=12) ---", flush=True)
    dist_tasks = [
        ("radius_0.005",    "radius",     dict(sigma=0.005), 16, 12),
        ("pos_iso_0.005",   "pos_iso",    dict(sigma=0.005), 16, 12),
        ("gauss_edge_0.06", "gauss_edge", dict(sigma=0.008, ell=0.06), 16, 12),
    ]
    for lbl, sxm, sym in [("N14_s0", 0.0, 0.0), ("N14_qdx", "qdx", 0.0), ("N14_qdxdy", "qdx", "qdy")]:
        out["distributed_offset_438"][lbl] = {}
        for wg in ["W1", "VH-zz-large", "VH-zz-small", "VH-bd-small"]:
            sx, sy = resolve_shift(wg, 14, sxm, sym)
            ld = prepare_lead(wg, MATCHED_FREQS[wg]["4.38"], 14, shift_x=sx, shift_y=sy)
            out["distributed_offset_438"][lbl][wg] = run_lead_ensembles(ld, "4.38_Nx14_offset", dist_tasks)

    out_path = os.path.join(DATA_DIR, "suite10_mesh_offset_audit.json")
    with open(out_path, "w") as f:
        json.dump(out, f)
    print(f"\nSuite 10 complete in {time.time() - t0:.1f}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
