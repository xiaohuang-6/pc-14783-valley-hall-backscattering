#!/usr/bin/env python3
"""
Pure-stdlib verification suite for the PC-14783 2D TE valley-Hall vs W1
backscattering benchmark. Requires only Python 3 standard library modules.

Checks:
  1. SHA-256 manifest integrity for all data/*.json.gz files and legacy/solve.py.
  2. Suite 1: dispersion, light-line margins, matched n_g precision, Bloch-mode unitarity,
              mode-resolved clean R_mn/T_mn (clean T=1 across all open modes), reciprocity,
              and exact analytical minimum edge-to-edge hole gaps for all four waveguides.
  3. Suite 2: single-defect bounds, flux/reciprocity, Bloch-resolved plug Fano spectrum.
  4. Suite 3: recomputation of all 101 ensemble means/SEMs/leakage/flux from raw samples,
              strictly single-mode leakage=0 checks at n_g=3.58, non-degeneracy checks on
              all roughness ensembles (catches collapsed identical-realization bugs),
              Poisson dilute-plug checks, and exact VH/W1 ratio bounds.
  5. Suite 4: Born sigma^2 amplitude OLS slopes (R/L & inv_lB) & DMPK length-scaling recomputation.
  6. Suite 5: group-index n_g power-law OLS exponents recomputation (gauss_edge & exp_edge).
  7. Suite 6: Nx=14,18,22 mesh convergence (Bloch clean T=1, plug, k_pi, W1 strictly lowest).
  8. Suite 7: pure-stdlib analytic discrete PSD verification of legacy solve.py audit.
  9. Suite 8: tapered smooth_r recomputation (n=256 Welch test at ell_x=0.25a & 0.50a),
              off-center speck inversion, and single-grid dr dip diagnostic.
 10. Suite 9: roughness profile audit (zero-mean |mean|<=1e-14, |RMS-sigma|<=1e-12;
              stationary ensemble RMS within 8% of sigma), non-roughness regression check,
              and full recomputation of all 70 stationary-control ensembles.
 11. Suite 10: mesh-refinement (Nx=14..32) and grid-offset (dx/4, (dx/4,dy/4), (dx/2,dy/2))
               audit demonstrating non-convergence of withdrawn 2(c)/2(d) single-hole ratios,
               stability of ng=4.38 plugs and speck inversions, and recomputation of 36
               distributed grid-offset ensembles.
 12. Independent pure-stdlib 1D Helmholtz RGF unitarity + reciprocity check.
 13. Privacy/hygiene scan (plain text + decompressed .json.gz) and zero-bytecode check.
"""
import cmath
import gzip
import hashlib
import json
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(ROOT, "data")

# Irreversible SHA-256 digests of forbidden personal/environment tokens (lower-cased).
FORBIDDEN_TOKEN_HASHES = {
    "8c539ae423530aada3e6c95a75a97b23d1fe4e357258ac23de4fefb37136a24d",
    "43d65b3c06aedabfbb39b83db6f9cf2630af1fe65dc8c95527e784dca3f8d5bf",
}

STRUCT_PATTERNS = [
    re.compile(r"/(?:pscr" + r"atch|global/" + r"homes|global/" + r"cfs)/"),
    re.compile(r"\b(?:SLURM_" + r"JOB_ID|SBATCH|srun)\b"),
    re.compile(r"\bpack-\d{6,}-PC-\d+\b"),
    re.compile(r"[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com)[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
]


def fail(msg):
    print(f"FAIL: {msg}", file=sys.stderr)
    print(json.dumps({"status": "FAIL", "problem": "PC-014783", "error": msg}))
    sys.exit(1)


def assert_close(a, b, tol, label):
    if not (math.isfinite(a) and math.isfinite(b)):
        fail(f"non-finite value in {label}: {a} vs {b}")
    if abs(a - b) > tol * max(1.0, abs(b)):
        fail(f"mismatch in {label}: {a:.12e} vs {b:.12e} (tol={tol})")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_gz_json(name):
    with gzip.open(os.path.join(DATA_DIR, name), "rt", encoding="utf-8") as f:
        return json.load(f)


def ols_slope(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den


def mean_sem(vals):
    n = len(vals)
    m = sum(vals) / n
    if n < 2:
        return m, 0.0
    var = sum((x - m) ** 2 for x in vals) / (n - 1)
    return m, math.sqrt(var / n)


def check_manifest():
    mpath = os.path.join(DATA_DIR, "MANIFEST.sha256")
    if not os.path.isfile(mpath):
        fail("missing data/MANIFEST.sha256")
    expected = {}
    with open(mpath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            digest, fname = line.split()
            expected[fname] = digest
    actual_files = sorted(fn for fn in os.listdir(DATA_DIR) if fn.endswith(".json.gz"))
    if sorted(expected.keys()) != actual_files:
        fail(f"manifest file list mismatch: {sorted(expected.keys())} vs {actual_files}")
    for fname, digest in expected.items():
        got = sha256_file(os.path.join(DATA_DIR, fname))
        if got != digest:
            fail(f"SHA-256 mismatch for {fname}: {got} != {digest}")
    return len(expected)


def check_hole_gaps(s1):
    wgs = s1["waveguides"]
    d_hc = 1.0 / math.sqrt(3.0)
    expected_gaps = {
        "W1": 1.0 - 2.0 * wgs["W1"]["r"],
        "VH-zz-large": d_hc - 2.0 * wgs["VH-zz-large"]["r1"],
        "VH-zz-small": d_hc - wgs["VH-zz-small"]["r1"] - wgs["VH-zz-small"]["r2"],
        "VH-bd-small": d_hc - wgs["VH-bd-small"]["r1"] - wgs["VH-bd-small"]["r2"],
    }
    reference = {
        "W1": 0.400000,
        "VH-zz-large": 1.0 / math.sqrt(3.0) - 0.50,
        "VH-zz-small": 1.0 / math.sqrt(3.0) - 0.34,
        "VH-bd-small": 1.0 / math.sqrt(3.0) - 0.34,
    }
    for wg, gap in expected_gaps.items():
        if abs(gap - reference[wg]) > 1e-9:
            fail(f"suite1 minimum hole gap mismatch for {wg}: {gap:.6f} vs {reference[wg]:.6f}")
    return {k: round(v, 5) for k, v in expected_gaps.items()}


def check_suite1(s1):
    gaps = check_hole_gaps(s1)
    n_pts = 0
    max_u_err = 0.0
    min_diag_T = 1.0
    max_offdiag_T = 0.0
    for wg, m in s1["operating_points"].items():
        for ng_key, v in m.items():
            n_pts += 1
            target = float(ng_key)
            if abs(v["ng"] - target) > 0.002:
                fail(f"suite1 {wg} ng={ng_key} drift: {v['ng']}")
            if not v["below_light_line"]:
                fail(f"suite1 {wg} ng={ng_key} above light line")
            if not (v["freq"] < v["k_pi"] / 2.0):
                fail(f"suite1 {wg} ng={ng_key} light-line arithmetic mismatch")
            if v.get("basis") != "bloch":
                fail(f"suite1 {wg} ng={ng_key} not Bloch-resolved: {v.get('basis')}")
            if v["c_bloch_guid"] < 0.83:
                fail(f"suite1 {wg} ng={ng_key} poor localization c={v['c_bloch_guid']}")
            if v["bloch_u_err"] > 1e-6:
                fail(f"suite1 {wg} ng={ng_key} Bloch basis non-unitary: {v['bloch_u_err']}")
            max_u_err = max(max_u_err, v["bloch_u_err"])
            if v["clean_R"] > 1e-18:
                fail(f"suite1 {wg} ng={ng_key} clean_R={v['clean_R']}")
            if abs(v["clean_T"] - 1.0) > 1e-8:
                fail(f"suite1 {wg} ng={ng_key} clean_T={v['clean_T']}")
            # Independently verify full mode-resolved R_mn, T_mn matrices
            n_op = v["n_open"]
            rmn = v["clean_R_mn"]
            tmn = v["clean_T_mn"]
            if len(rmn) != n_op or len(tmn) != n_op:
                fail(f"suite1 {wg} ng={ng_key} R_mn/T_mn shape mismatch")
            for i in range(n_op):
                col_sum = sum(rmn[j][i] + tmn[j][i] for j in range(n_op))
                if abs(col_sum - 1.0) > 1e-8:
                    fail(f"suite1 {wg} ng={ng_key} mode {i} clean flux err={col_sum - 1.0}")
                min_diag_T = min(min_diag_T, tmn[i][i])
                if abs(tmn[i][i] - 1.0) > 1e-8:
                    fail(f"suite1 {wg} ng={ng_key} mode {i} clean T_ii={tmn[i][i]}")
                for j in range(n_op):
                    if rmn[j][i] > 1e-14:
                        fail(f"suite1 {wg} ng={ng_key} clean R[{j},{i}]={rmn[j][i]}")
                    if j != i:
                        max_offdiag_T = max(max_offdiag_T, tmn[j][i])
                        if tmn[j][i] > 1e-12:
                            fail(f"suite1 {wg} ng={ng_key} clean offdiag T[{j},{i}]={tmn[j][i]}")
            if abs(v["clean_flux_err"]) > 1e-8:
                fail(f"suite1 {wg} ng={ng_key} clean_flux_err={v['clean_flux_err']}")
            if v["clean_reciprocity_err"] > 1e-12:
                fail(f"suite1 {wg} ng={ng_key} clean_reciprocity_err={v['clean_reciprocity_err']}")
            if v["clean_reciprocity_err_full"] > 1e-6:
                fail(f"suite1 {wg} ng={ng_key} clean_reciprocity_err_full={v['clean_reciprocity_err_full']}")
    return n_pts, gaps, max_u_err, min_diag_T, max_offdiag_T


def check_suite2(s2):
    max_flux = 0.0
    max_rec = 0.0
    n_def = 0
    for bucket in ("matched_438", "matched_358"):
        for wg, wdata in s2[bucket].items():
            for group, gdata in wdata.items():
                dmap = gdata["defects"] if group in ("nearest", "second_sublattice") else gdata
                for dname, d in dmap.items():
                    n_def += 1
                    if not (0.0 <= d["R"] <= 1.0 and 0.0 <= d["T"] <= 1.0):
                        fail(f"suite2 {bucket}/{wg}/{group}/{dname} out of bounds")
                    max_flux = max(max_flux, abs(d["flux_err"]))
                    if abs(d["flux_err"]) > 1e-8:
                        fail(f"suite2 flux_err {d['flux_err']} in {bucket}/{wg}/{group}/{dname}")
                    if "reciprocity_err" in d:
                        max_rec = max(max_rec, d["reciprocity_err"])
                        if d["reciprocity_err"] > 1e-12:
                            fail(f"suite2 reciprocity_err {d['reciprocity_err']} in {bucket}/{wg}/{group}/{dname}")
    # Check Bloch-resolved plug spectrum clean_T and Fano peaks
    for wg, pts in s2["plug_spectrum"].items():
        for p in pts:
            if abs(p["clean_T"] - 1.0) > 1e-7:
                fail(f"suite2 plug_spectrum {wg} f={p['freq']} clean_T={p['clean_T']}")
    w1_peak = max(p["R"] for p in s2["plug_spectrum"]["W1"])
    zzl_peak = max(p["R"] for p in s2["plug_spectrum"]["VH-zz-large"])
    zzs_peak = max(p["R"] for p in s2["plug_spectrum"]["VH-zz-small"])
    bds_peak = max(p["R"] for p in s2["plug_spectrum"]["VH-bd-small"])
    if not (w1_peak > 0.98 and zzl_peak > 0.99 and zzs_peak < 0.01 and bds_peak < 0.02):
        fail(f"suite2 Fano peak mismatch: W1={w1_peak}, zzL={zzl_peak}, zzS={zzs_peak}, bdS={bds_peak}")
    # Check nearest-hole plug at ng=4.38 (VH-bd-small Bloch-resolved R/W1 ~ 0.0055x)
    w1_p438 = s2["matched_438"]["W1"]["nearest"]["defects"]["plug"]["R"]
    bds_p438 = s2["matched_438"]["VH-bd-small"]["nearest"]["defects"]["plug"]["R"]
    if not (0.004 < bds_p438 / w1_p438 < 0.008):
        fail(f"suite2 VH-bd-small ng=4.38 plug ratio unexpected: {bds_p438 / w1_p438}")
    return n_def, max_flux, max_rec, w1_peak, zzl_peak, zzs_peak, bds_peak


def verify_ensemble(ens, label, max_rec_tol=1e-11):
    rows = ens["samples"]
    if len(rows) != ens["n_rep"]:
        fail(f"{label}: sample count {len(rows)} != {ens['n_rep']}")
    L = ens["L"]
    inv_vals = [-math.log(max(1e-15, r["T"])) / L for r in rows]
    r_vals = [r["R"] / L for r in rows]
    lk_vals = [r["leak"] / L for r in rows]
    im, isem = mean_sem(inv_vals)
    rm, rsem = mean_sem(r_vals)
    lkm, _ = mean_sem(lk_vals)
    assert_close(ens["inv_lB_mean"], im, 1e-12, f"{label} inv_lB_mean")
    assert_close(ens["inv_lB_sem"], isem, 1e-12, f"{label} inv_lB_sem")
    assert_close(ens["R_over_L_mean"], rm, 1e-12, f"{label} R_over_L_mean")
    assert_close(ens["R_over_L_sem"], rsem, 1e-12, f"{label} R_over_L_sem")
    assert_close(ens["leak_over_L_mean"], lkm, 1e-12, f"{label} leak_over_L_mean")
    mf = max(abs(r["flux_err"]) for r in rows)
    assert_close(ens["max_abs_flux_err"], mf, 1e-12, f"{label} max_abs_flux_err")
    if mf > 5e-7:
        fail(f"{label}: max_abs_flux_err={mf}")
    if ens.get("reciprocity_err_j0") is not None and ens["reciprocity_err_j0"] > max_rec_tol:
        fail(f"{label}: reciprocity_err_j0={ens['reciprocity_err_j0']}")
    if ens["lB_a"] is not None:
        assert_close(ens["lB_a"], 1.0 / im, 1e-12, f"{label} lB_a")
    return im, rm, lkm, mf


def check_suite3(s3, s2):
    n_ens = 0
    max_flux = 0.0
    max_rec = 0.0
    for bucket in ("matched_438", "matched_358"):
        for wg, emap in s3[bucket].items():
            for tag, ens in emap.items():
                n_ens += 1
                im, rm, lkm, mf = verify_ensemble(ens, f"s3/{bucket}/{wg}/{tag}")
                max_flux = max(max_flux, mf)
                max_rec = max(max_rec, ens["reciprocity_err_j0"])
                if bucket == "matched_358" and abs(lkm) > 1e-15:
                    fail(f"s3/matched_358/{wg}/{tag}: non-zero leakage {lkm}")
                if wg in ("W1", "VH-zz-small") and abs(lkm) > 1e-15:
                    fail(f"s3/{bucket}/{wg}/{tag}: non-zero leakage {lkm}")
                # Catch collapsed identical-realization bug on roughness ensembles
                if ens["kind"] in ("gauss_edge", "exp_edge"):
                    n_unique = len({round(r["R"], 12) for r in ens["samples"]})
                    if n_unique < ens["n_rep"] // 2:
                        fail(f"s3/{bucket}/{wg}/{tag}: collapsed roughness realizations (n_unique={n_unique}/{ens['n_rep']})")
    # Check W1 beats all 3 VH geometries on every uniform continuous disorder and dilute_r at ng=4.38
    core_tags = [
        "radius_0.005", "pos_iso_0.005", "dipole_x_0.005",
        "gauss_edge_0.03", "gauss_edge_0.06", "gauss_edge_0.12", "gauss_edge_0.25", "gauss_edge_0.50",
        "exp_edge_0.03", "exp_edge_0.06", "exp_edge_0.12", "exp_edge_0.25", "exp_edge_0.50",
    ]
    for tag in core_tags:
        w1_r = s3["matched_438"]["W1"][tag]["R_over_L_mean"]
        for vh in ("VH-zz-large", "VH-zz-small", "VH-bd-small"):
            vh_r = s3["matched_438"][vh][tag]["R_over_L_mean"]
            if not (vh_r > 2.0 * w1_r):
                fail(f"expected {vh} > 2x W1 on {tag}: {vh_r} vs {w1_r}")
    w1_dr = s3["matched_438"]["W1"]["dilute_r_0.02_0.03"]["R_over_L_mean"]
    for vh in ("VH-zz-large", "VH-zz-small", "VH-bd-small"):
        vh_dr = s3["matched_438"][vh]["dilute_r_0.02_0.03"]["R_over_L_mean"]
        if not (vh_dr > w1_dr):
            fail(f"expected {vh} > W1 on dilute_r_0.02_0.03: {vh_dr} vs {w1_dr}")
    # Exact VH/W1 bounds for uniform continuous disorder vs dilute_r
    uniform_ratios = []
    for bucket, vhs in [("matched_438", ("VH-zz-large", "VH-zz-small", "VH-bd-small")),
                        ("matched_358", ("VH-zz-small", "VH-bd-small"))]:
        for tag, w1e in s3[bucket]["W1"].items():
            if tag.startswith(("radius", "pos_iso", "dipole_x", "gauss_edge", "exp_edge")):
                for vh in vhs:
                    uniform_ratios.append(s3[bucket][vh][tag]["R_over_L_mean"] / w1e["R_over_L_mean"])
    dilute_r_min = min(
        s3["matched_438"][vh]["dilute_r_0.02_0.03"]["R_over_L_mean"] / s3["matched_438"]["W1"]["dilute_r_0.02_0.03"]["R_over_L_mean"]
        for vh in ("VH-zz-large", "VH-zz-small", "VH-bd-small")
    )
    # Check Poisson dilute-plug exact ratio for VH-zz-small @ ng=3.58
    d = s3["matched_358"]["VH-zz-small"]["dilute_plug_0.02"]
    r1 = s2["matched_358"]["VH-zz-small"]["nearest"]["defects"]["plug"]["R"]
    p_eff = sum(r["n_plug"] for r in d["samples"]) / (d["n_rep"] * d["L"])
    inv_poiss = -p_eff * math.log(1.0 - r1)
    if not (0.85 <= d["inv_lB_mean"] / inv_poiss <= 1.15):
        fail(f"unexpected VH-zz-small Poisson ratio: {d['inv_lB_mean']/inv_poiss}")
    return n_ens, max_flux, max_rec, d["inv_lB_mean"] / inv_poiss, min(uniform_ratios), max(uniform_ratios), dilute_r_min


def check_suite4(s4):
    slopes = {}
    slopes_inv_lB = {}
    sigs = [0.002, 0.005, 0.010, 0.020]
    for wg, emap in s4["amplitude_radius"].items():
        vals = []
        invs = []
        for s in sigs:
            im, rm, _, _ = verify_ensemble(emap[f"radius_{s:.3f}"], f"s4/amp/{wg}/{s:.3f}")
            vals.append(rm)
            invs.append(im)
        sl = ols_slope([math.log(s) for s in sigs], [math.log(v) for v in vals])
        sl_l = ols_slope([math.log(s) for s in sigs], [math.log(v) for v in invs])
        if not (1.70 <= sl <= 2.75) or not (1.75 <= sl_l <= 2.35):
            fail(f"s4 Born slope out of range for {wg}: R/L={sl}, inv_lB={sl_l}")
        slopes[wg] = round(sl, 4)
        slopes_inv_lB[wg] = round(sl_l, 4)
    for wg, emap in s4["length_scaling"].items():
        for tag, ens in emap.items():
            verify_ensemble(ens, f"s4/len/{wg}/{tag}")
    return slopes, slopes_inv_lB


def check_suite5(s5):
    gauss_alphas = {}
    exp_alphas = {}
    gauss_inv_lB_alphas = {}
    exp_inv_lB_alphas = {}
    for wg, ngmap in s5.items():
        for ng_key, emap in ngmap.items():
            for tag, ens in emap.items():
                verify_ensemble(ens, f"s5/{wg}/{ng_key}/{tag}")
        ngks = sorted(ngmap.keys(), key=float)
        xs = [math.log(float(k)) for k in ngks]
        gauss_alphas[wg] = round(ols_slope(xs, [math.log(ngmap[k]["gauss_edge_0.06"]["R_over_L_mean"]) for k in ngks]), 4)
        exp_alphas[wg] = round(ols_slope(xs, [math.log(ngmap[k]["exp_edge_0.06"]["R_over_L_mean"]) for k in ngks]), 4)
        gauss_inv_lB_alphas[wg] = round(ols_slope(xs, [math.log(ngmap[k]["gauss_edge_0.06"]["inv_lB_mean"]) for k in ngks]), 4)
        exp_inv_lB_alphas[wg] = round(ols_slope(xs, [math.log(ngmap[k]["exp_edge_0.06"]["inv_lB_mean"]) for k in ngks]), 4)
    return gauss_alphas, exp_alphas, gauss_inv_lB_alphas, exp_inv_lB_alphas


def check_suite6(s6):
    # Single-defect plug convergence across Nx=14, 18, 22 (and Bloch clean_T=1)
    for wg, nxmap in s6["single_defects"].items():
        for nx_s in ("14", "18", "22"):
            if abs(nxmap[nx_s]["clean_T"] - 1.0) > 1e-8:
                fail(f"s6 clean_T drift for {wg} Nx={nx_s}: {nxmap[nx_s]['clean_T']}")
        p14 = nxmap["14"]["defects"]["plug"]["R"]
        p18 = nxmap["18"]["defects"]["plug"]["R"]
        p22 = nxmap["22"]["defects"]["plug"]["R"]
        tol18, tol22 = (0.08, 0.15) if wg == "VH-bd-small" else (0.03, 0.08)
        if abs(p18 - p14) / p14 > tol18 or abs(p22 - p14) / p14 > tol22:
            fail(f"s6 plug convergence exceeded {tol18:.0%}/{tol22:.0%} for {wg}: {p14}, {p18}, {p22}")
        k14 = nxmap["14"]["k_pi"]
        k22 = nxmap["22"]["k_pi"]
        if abs(k22 - k14) / k14 > 0.012:
            fail(f"s6 k_pi convergence exceeded 1.2% for {wg}: {k14}, {k22}")
    # Distributed convergence: recompute + confirm W1 strictly lowest at BOTH Nx=14 and Nx=18
    for wg, nxmap in s6["distributed"].items():
        for nx_s, emap in nxmap.items():
            for tag, ens in emap.items():
                verify_ensemble(ens, f"s6/dist/{wg}/Nx{nx_s}/{tag}", max_rec_tol=1e-11)
    for nx_s in ("14", "18"):
        for tag in ("radius_0.005", "pos_iso_0.005", "gauss_edge_0.06"):
            w1 = s6["distributed"]["W1"][nx_s][tag]["R_over_L_mean"]
            for vh in ("VH-zz-large", "VH-zz-small", "VH-bd-small"):
                vhr = s6["distributed"][vh][nx_s][tag]["R_over_L_mean"]
                if not (vhr > 2.0 * w1):
                    fail(f"s6 ranking broke at Nx={nx_s} {tag}: {vh}={vhr} vs W1={w1}")
    return True


def check_suite7(s7):
    legacy_path = os.path.join(ROOT, "legacy", "solve.py")
    if not os.path.isfile(legacy_path):
        fail("missing legacy/solve.py")
    got_sha = sha256_file(legacy_path)
    if got_sha != s7["solve_py_sha256"]:
        fail(f"legacy/solve.py SHA-256 mismatch: {got_sha} != {s7['solve_py_sha256']}")
    N = s7["N"]
    p = s7["dilute_task4_stats"]["p"]
    lam = p * N
    assert_close(s7["dilute_task4_stats"]["expected_n_def"], lam, 1e-12, "s7 expected_n_def")
    assert_close(s7["dilute_task4_stats"]["std_n_def"], math.sqrt(N * p * (1.0 - p)), 1e-12, "s7 std_n_def")
    assert_close(s7["dilute_task4_stats"]["prob_zero_defects"], math.exp(-lam), 1e-12, "s7 p_zero")
    # Pure-stdlib exact analytic PSD check for tid=1 at k0_iv_int and k0_ref_int
    k0_iv = s7["bin_rounding"]["k0_iv_int"]
    k0_ref = s7["bin_rounding"]["k0_ref_int"]
    ana1_iv = sum(1.0 - math.cos(2.0 * math.pi * m / N) for m in range(k0_iv - 8, k0_iv + 9)) / 17.0
    ana1_ref = sum(1.0 - math.cos(2.0 * math.pi * m / N) for m in range(k0_ref - 8, k0_ref + 9)) / 17.0
    assert_close(s7["tasks"]["1"]["overall_iv_ana"], ana1_iv, 1e-12, "s7 tid=1 iv_ana")
    assert_close(s7["tasks"]["1"]["overall_ref_ana"], ana1_ref, 1e-12, "s7 tid=1 ref_ana")
    for tid, tdata in s7["tasks"].items():
        if tdata["n_samples"] != 8192 or tdata["n_nan"] != 0 or tdata["n_inf"] != 0:
            fail(f"s7 tid={tid} bad integrity")
        if max(tdata["max_abs_z_iv"], tdata["max_abs_z_ref"]) > 4.0:
            fail(f"s7 tid={tid} large z-score")
    return True


def check_suite8(s8):
    for bucket in ("tapered_smooth_438", "tapered_smooth_358"):
        for wg, emap in s8[bucket].items():
            for tag, ens in emap.items():
                rows = ens["samples"]
                L_eff = ens["L_eff"]
                rm, _ = mean_sem([r["R"] / L_eff for r in rows])
                im, _ = mean_sem([-math.log(max(1e-15, r["T"])) / L_eff for r in rows])
                assert_close(ens["R_over_L_mean"], rm, 1e-12, f"s8/{bucket}/{wg}/{tag} R/L")
                assert_close(ens["inv_lB_mean"], im, 1e-12, f"s8/{bucket}/{wg}/{tag} inv_lB")
                if max(abs(r["flux_err"]) for r in rows) > 5e-7:
                    fail(f"s8/{bucket}/{wg}/{tag} flux_err too large")
    # Tapered W1 @ ng=3.58 drops > 10,000x from ell=0.50 to ell=4.00
    drop = s8["tapered_smooth_358"]["W1"]["ell_0.50"]["R_over_L_mean"] / s8["tapered_smooth_358"]["W1"]["ell_4.00"]["R_over_L_mean"]
    if drop < 10000.0:
        fail(f"s8 tapered W1 drop unexpectedly small: {drop}")
    # Verify n=256 Welch test for VH-zz-large vs W1 at ell=0.25a and ell=0.50a (ng=4.38)
    welch_out = {}
    for ell in ("0.25", "0.50"):
        w1e = s8["tapered_smooth_438"]["W1"][f"ell_{ell}"]
        zze = s8["tapered_smooth_438"]["VH-zz-large"][f"ell_{ell}"]
        if w1e["n_rep"] != 256 or zze["n_rep"] != 256:
            fail(f"s8 ell_{ell} expected n_rep=256, got {w1e['n_rep']}, {zze['n_rep']}")
        va = [r["R"] / zze["L_eff"] for r in zze["samples"]]
        vb = [r["R"] / w1e["L_eff"] for r in w1e["samples"]]
        ma, sea = mean_sem(va)
        mb, seb = mean_sem(vb)
        assert_close(zze["R_over_L_sem"], sea, 1e-12, f"s8 zzl ell_{ell} sem")
        assert_close(w1e["R_over_L_sem"], seb, 1e-12, f"s8 W1 ell_{ell} sem")
        se_diff = math.sqrt(sea * sea + seb * seb)
        t_val = (ma - mb) / se_diff
        welch_out[ell] = (ma / mb, t_val)
    if not (welch_out["0.25"][0] < 1.0 and welch_out["0.25"][1] < -4.0):
        fail(f"s8 ell_0.25 Welch separation failed: {welch_out['0.25']}")
    if not (abs(welch_out["0.50"][1]) < 1.5):
        fail(f"s8 ell_0.50 expected indistinguishable: {welch_out['0.50']}")
    # Off-center speck inversion: all three VH guides > W1 at air_x05_y030 and hi_x05_y030
    oc = s8["offcenter_specks_438"]
    for vh, min_air, min_hi in [("VH-zz-large", 10.0, 50.0), ("VH-zz-small", 4.0, 15.0), ("VH-bd-small", 2.0, 5.0)]:
        if not (oc[vh]["air_x05_y030"]["R"] > min_air * oc["W1"]["air_x05_y030"]["R"]):
            fail(f"s8 off-center air speck inversion missing for {vh}")
        if not (oc[vh]["hi_x05_y030"]["R"] > min_hi * oc["W1"]["hi_x05_y030"]["R"]):
            fail(f"s8 off-center hi-eps speck inversion missing for {vh}")
    # Single-grid Suite 8c diagnostic dr dip near +0.018..+0.020 (withdrawn as physical claim; audited in Suite 10)
    dip = s8["zz_large_dr_dip"]
    if not (dip["dr_+0.018"]["R"] < 0.05 * dip["dr_+0.010"]["R"] and dip["dr_+0.018"]["R"] < 0.01 * dip["dr_+0.030"]["R"]):
        fail("s8 VH-zz-large single-grid dr dip diagnostic unexpected")
    return drop, welch_out["0.25"][0], welch_out["0.25"][1], welch_out["0.50"][0], welch_out["0.50"][1]


def check_suite9(s9):
    pa = s9["profile_audit"]
    for key, v in pa["zero_mean"].items():
        if v["max_abs_mean"] > 1e-14:
            fail(f"s9 zero_mean max_abs_mean too large in {key}: {v['max_abs_mean']}")
        sig = v["sigma"]
        if abs(v["rms_min"] - sig) > 1e-12 or abs(v["rms_max"] - sig) > 1e-12:
            fail(f"s9 zero_mean RMS drift in {key}: [{v['rms_min']}, {v['rms_max']}] vs {sig}")
        if v["min_r_loc"] <= 0.04:
            fail(f"s9 zero_mean min_r_loc too small in {key}: {v['min_r_loc']}")
    for key, v in pa["stationary"].items():
        sig = v["sigma"]
        if abs(v["ensemble_rms"] / sig - 1.0) > 0.08:
            fail(f"s9 stationary ensemble RMS drift in {key}: {v['ensemble_rms']} vs {sig}")
        if v["min_r_loc"] <= 0.03:
            fail(f"s9 stationary min_r_loc too small in {key}: {v['min_r_loc']}")
    reg = s9["non_roughness_regression_check"]
    if reg["max_abs_dR"] > 1e-13 or reg["max_abs_dT"] > 1e-13:
        fail(f"s9 non-roughness regression mismatch: dR={reg['max_abs_dR']}, dT={reg['max_abs_dT']}")
    n_ens = 0
    for wg, emap in s9["stationary_438"].items():
        for tag, ens in emap.items():
            n_ens += 1
            verify_ensemble(ens, f"s9/stat438/{wg}/{tag}")
    for wg, emap in s9["stationary_358"].items():
        for tag, ens in emap.items():
            n_ens += 1
            _, _, lkm, _ = verify_ensemble(ens, f"s9/stat358/{wg}/{tag}")
            if abs(lkm) > 1e-15:
                fail(f"s9/stat358/{wg}/{tag}: non-zero leakage {lkm}")
    stat_ng_gauss = {}
    for wg, ngmap in s9["stationary_ng_sweep"].items():
        for nk, emap in ngmap.items():
            for tag, ens in emap.items():
                n_ens += 1
                verify_ensemble(ens, f"s9/stat_ng/{wg}/{nk}/{tag}")
        ngks = sorted(ngmap.keys(), key=float)
        xs = [math.log(float(k)) for k in ngks]
        stat_ng_gauss[wg] = round(ols_slope(xs, [math.log(ngmap[k]["gauss_edge_stat_0.06"]["R_over_L_mean"]) for k in ngks]), 4)
    stat_ratios = [
        s9["stationary_438"][vh][tag]["R_over_L_mean"] / s9["stationary_438"]["W1"][tag]["R_over_L_mean"]
        for tag in s9["stationary_438"]["W1"]
        for vh in ("VH-zz-large", "VH-zz-small", "VH-bd-small")
    ]
    return n_ens, min(stat_ratios), max(stat_ratios), stat_ng_gauss


def check_suite10(s10):
    cfgs = [c["label"] for c in s10["grid_configs"]]
    if len(cfgs) < 8:
        fail("s10 missing grid configs")
    for bucket in ("single_358", "single_438"):
        for lbl in cfgs:
            for wg, wdata in s10[bucket][lbl].items():
                if abs(wdata["clean_T"] - 1.0) > 1e-8:
                    fail(f"s10/{bucket}/{lbl}/{wg} clean_T={wdata['clean_T']}")
                if wdata["u_err"] > 1e-6:
                    fail(f"s10/{bucket}/{lbl}/{wg} u_err={wdata['u_err']}")
    # Confirm non-convergence evidence for withdrawn 2(c)/2(d) cases
    dy020 = [s10["single_358"][l]["VH-zz-small"]["R"]["dy_0.020"] / s10["single_358"][l]["W1"]["R"]["dy_0.020"] for l in cfgs]
    drm020 = [s10["single_358"][l]["VH-bd-small"]["R"]["dr_-0.020"] / s10["single_358"][l]["W1"]["R"]["dr_-0.020"] for l in cfgs]
    zzl_drp020 = [s10["single_438"][l]["VH-zz-large"]["R"]["dr_+0.020"] / s10["single_438"][l]["W1"]["R"]["dr_+0.020"] for l in cfgs]
    w1_dy005 = [s10["single_438"][l]["W1"]["R"]["dy_0.005"] for l in cfgs]
    if not (min(dy020) < 0.3 and max(dy020) > 2.0):
        fail(f"s10 dy_0.020 spread unexpected: {min(dy020)}, {max(dy020)}")
    if not (min(drm020) < 0.5 and max(drm020) > 3.0):
        fail(f"s10 dr_-0.020 spread unexpected: {min(drm020)}, {max(drm020)}")
    if not (min(zzl_drp020) < 0.1 and max(zzl_drp020) > 1.5):
        fail(f"s10 zzl dr_+0.020 spread unexpected: {min(zzl_drp020)}, {max(zzl_drp020)}")
    if not (max(w1_dy005) / min(w1_dy005) > 100.0):
        fail(f"s10 W1 dy_0.005 spread unexpected: {min(w1_dy005)}, {max(w1_dy005)}")
    # Confirm robustness of ng=4.38 plugs and speck inversions across all 8 grids/offsets
    for lbl in cfgs:
        e = s10["single_438"][lbl]
        wp = e["W1"]["R"]["plug"]
        if not (0.75 < e["VH-zz-large"]["R"]["plug"] / wp < 1.0):
            fail(f"s10 plug VH-zz-large ratio drift at {lbl}")
        if not (0.04 < e["VH-zz-small"]["R"]["plug"] / wp < 0.08):
            fail(f"s10 plug VH-zz-small ratio drift at {lbl}")
        if not (0.004 < e["VH-bd-small"]["R"]["plug"] / wp < 0.01):
            fail(f"s10 plug VH-bd-small ratio drift at {lbl}")
        if not (e["VH-zz-large"]["R"]["air_x05_y030"] > 10.0 * e["W1"]["R"]["air_x05_y030"]):
            fail(f"s10 air_x05_y030 inversion lost at {lbl}")
        if not (e["VH-zz-large"]["R"]["hi_x05_y030"] > 30.0 * e["W1"]["R"]["hi_x05_y030"]):
            fail(f"s10 hi_x05_y030 inversion lost at {lbl}")
        if not (e["VH-zz-large"]["R"]["speck_air_x05"] < 1e-3 * e["W1"]["R"]["speck_air_x05"]):
            fail(f"s10 speck_air_x05 suppression lost at {lbl}")
    # Recompute all 36 distributed grid-offset ensembles and verify W1 strictly lowest (>5x)
    n_ens10 = 0
    for lbl, wm in s10["distributed_offset_438"].items():
        for wg, emap in wm.items():
            for tag, ens in emap.items():
                n_ens10 += 1
                verify_ensemble(ens, f"s10/dist/{lbl}/{wg}/{tag}")
        for tag in ("radius_0.005", "pos_iso_0.005", "gauss_edge_0.06"):
            w1r = wm["W1"][tag]["R_over_L_mean"]
            for vh in ("VH-zz-large", "VH-zz-small", "VH-bd-small"):
                if not (wm[vh][tag]["R_over_L_mean"] > 5.0 * w1r):
                    fail(f"s10 distributed ranking broke at {lbl}/{vh}/{tag}")
    return len(cfgs), n_ens10


def check_1d_rgf_selftest():
    """
    Independent pure-stdlib 1D Helmholtz RGF unitarity & reciprocity check
    for a disordered 1D dielectric chain of L=25 sites.
    """
    k = 1.15
    d0 = 2.0
    t = 1.0
    E = d0 - 2.0 * t * math.cos(k)
    sig = -t * cmath.exp(1j * k)
    gamma = 2.0 * t * math.sin(k)
    deltas = [0.22 * math.sin(1.7 * n + 0.3) + 0.09 * math.cos(0.9 * n) for n in range(25)]

    def solve(ds):
        g = 1.0 / (E - (d0 + ds[0]) - sig)
        w = g
        s00 = g
        for n in range(1, len(ds)):
            extra = sig if n == len(ds) - 1 else 0.0
            a = E - (d0 + ds[n]) - extra - t * t * g
            g = 1.0 / a
            tw = t * w
            s00 = s00 + tw * g * tw
            w = -g * tw
        r = -1.0 + 1j * gamma * s00
        tr = 1j * gamma * w
        return r, tr

    r1, t1 = solve(deltas)
    r2, t2 = solve(deltas[::-1])
    flux_err = abs(abs(r1) ** 2 + abs(t1) ** 2 - 1.0)
    rec_err = abs(t1 - t2)
    if flux_err > 1e-13 or rec_err > 1e-13:
        fail(f"1D RGF self-test failed: flux={flux_err}, rec={rec_err}")
    return flux_err, rec_err


def scan_leaks_and_pyc():
    pyc_count = 0
    leak_hits = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        if "__pycache__" in dirnames:
            pyc_count += 1
        for fn in filenames:
            if fn.endswith((".pyc", ".pyo")):
                pyc_count += 1
                continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, ROOT)
            if fn.endswith(".gz"):
                with gzip.open(p, "rt", encoding="utf-8", errors="ignore") as f:
                    text = f.read()
            elif fn.endswith((".py", ".sh", ".md", ".txt", ".sha256", ".json")) or fn == "LICENSE":
                with open(p, "r", encoding="utf-8", errors="ignore") as f:
                    text = f.read()
            else:
                continue
            if rel != "verify.py":
                for pat in STRUCT_PATTERNS:
                    if pat.search(text):
                        leak_hits += 1
                        fail(f"leak pattern hit in {rel}")
            for tok in re.findall(r"[A-Za-z0-9_.-]{4,}", text):
                if hashlib.sha256(tok.lower().encode()).hexdigest() in FORBIDDEN_TOKEN_HASHES:
                    leak_hits += 1
                    fail(f"forbidden token hit in {rel}")
    if pyc_count != 0:
        fail(f"found {pyc_count} bytecode/pycache artifacts")
    return leak_hits, pyc_count


def main():
    n_files = check_manifest()
    s1 = load_gz_json("suite1_operating_points.json.gz")
    s2 = load_gz_json("suite2_single_defects.json.gz")
    s3 = load_gz_json("suite3_distributed_disorder.json.gz")
    s4 = load_gz_json("suite4_scaling.json.gz")
    s5 = load_gz_json("suite5_ng_sweep.json.gz")
    s6 = load_gz_json("suite6_mesh_convergence.json.gz")
    s7 = load_gz_json("suite7_legacy_solve_audit.json.gz")
    s8 = load_gz_json("suite8_tapered_and_specks.json.gz")
    s9 = load_gz_json("suite9_roughness_controls.json.gz")
    s10 = load_gz_json("suite10_mesh_offset_audit.json.gz")

    n_op, gaps, max_u_err, min_diag_T, max_offdiag_T = check_suite1(s1)
    n_sd, mf2, mr2, w1_pk, zzl_pk, zzs_pk, bds_pk = check_suite2(s2)
    n_ens, mf3, mr3, poiss_zzs, s3_umin, s3_umax, s3_dilr_min = check_suite3(s3, s2)
    born_slopes, born_inv_lB_slopes = check_suite4(s4)
    ng_gauss_alphas, ng_exp_alphas, ng_gauss_lB_alphas, ng_exp_lB_alphas = check_suite5(s5)
    check_suite6(s6)
    check_suite7(s7)
    w1_drop, zzl_tap025, zzl_t025, zzl_tap050, zzl_t050 = check_suite8(s8)
    n_s9, s9_min, s9_max, s9_ng_gauss = check_suite9(s9)
    n_s10_cfgs, n_s10_ens = check_suite10(s10)
    f1d, r1d = check_1d_rgf_selftest()
    leak_hits, pyc_count = scan_leaks_and_pyc()

    verdict = {
        "status": "PASS",
        "problem": "PC-014783",
        "data_files_verified": n_files,
        "operating_points": n_op,
        "bloch_max_u_err": float(f"{max_u_err:.2e}"),
        "bloch_clean_min_diag_T": round(min_diag_T, 10),
        "bloch_clean_max_offdiag_T": float(f"{max_offdiag_T:.2e}"),
        "min_hole_gaps_a": gaps,
        "single_defect_cases": n_sd,
        "distributed_ensembles": n_ens,
        "suite9_stationary_ensembles": n_s9,
        "suite10_grid_configs": n_s10_cfgs,
        "suite10_offset_ensembles": n_s10_ens,
        "max_flux_err": float(f"{max(mf2, mf3):.3e}"),
        "max_reciprocity_err": float(f"{max(mr2, mr3):.3e}"),
        "fano_peaks": {
            "W1": round(w1_pk, 6),
            "VH-zz-large": round(zzl_pk, 6),
            "VH-zz-small": round(zzs_pk, 6),
            "VH-bd-small": round(bds_pk, 6),
        },
        "born_radius_slopes": born_slopes,
        "born_radius_inv_lB_slopes": born_inv_lB_slopes,
        "ng_gauss_edge_alphas": ng_gauss_alphas,
        "ng_exp_edge_alphas": ng_exp_alphas,
        "ng_gauss_edge_inv_lB_alphas": ng_gauss_lB_alphas,
        "ng_exp_edge_inv_lB_alphas": ng_exp_lB_alphas,
        "suite9_stat_ng_gauss_alphas": s9_ng_gauss,
        "suite3_uniform_vh_over_w1_range": [round(s3_umin, 2), round(s3_umax, 1)],
        "suite3_dilute_r_min_vh_over_w1": round(s3_dilr_min, 3),
        "suite9_stat_438_vh_over_w1_range": [round(s9_min, 2), round(s9_max, 1)],
        "dilute_plug_zzs_ng358_emp_over_poisson": round(poiss_zzs, 4),
        "tapered_w1_ng358_ell050_to_400_drop": round(w1_drop, 1),
        "tapered_zzl_ng438_ell025_over_w1": round(zzl_tap025, 4),
        "tapered_zzl_ng438_ell025_welch_t": round(zzl_t025, 4),
        "tapered_zzl_ng438_ell050_over_w1": round(zzl_tap050, 4),
        "tapered_zzl_ng438_ell050_welch_t": round(zzl_t050, 4),
        "rgf_1d_selftest_flux_err": float(f"{f1d:.2e}"),
        "rgf_1d_selftest_rec_err": float(f"{r1d:.2e}"),
        "leak_hits": leak_hits,
        "pyc_count": pyc_count,
    }
    print(f"Verified {n_files} compressed datasets, {n_op} Bloch-resolved operating points (min clean T_ii={min_diag_T:.10f}, max offdiag={max_offdiag_T:.2e}, max U err={max_u_err:.2e}), {n_sd} single-defect cases, {n_ens} distributed ensembles, {n_s9} Suite 9 ensembles, {n_s10_ens} Suite 10 offset ensembles.")
    print(f"Min hole gaps (a): {gaps}. Max |R+T-1|={max(mf2, mf3):.3e}, max |S21-S12|={max(mr2, mr3):.3e}, 1D RGF selftest=({f1d:.2e}, {r1d:.2e}).")
    print(f"Fano peaks: W1={w1_pk:.4f}, VH-zz-large={zzl_pk:.4f}, VH-zz-small={zzs_pk:.4f}, VH-bd-small={bds_pk:.4f}.")
    print(f"Born radius slopes (R/L): {born_slopes}; (inv_lB): {born_inv_lB_slopes}.")
    print(f"ng gauss_edge alphas (R/L): {ng_gauss_alphas}; exp_edge alphas (R/L): {ng_exp_alphas}.")
    print(f"Uniform VH/W1 range: [{s3_umin:.2f}x, {s3_umax:.1f}x]; dilute_r min: {s3_dilr_min:.3f}x; tapered VH-zz-large n=256 ell=0.25a: {zzl_tap025:.4f}x (t={zzl_t025:.2f}), ell=0.50a: {zzl_tap050:.4f}x (t={zzl_t050:.2f}).")
    print(f"Suite 9 roughness audit + stationary controls ([{s9_min:.2f}x, {s9_max:.1f}x]), Suite 10 mesh/offset audit ({n_s10_cfgs} grids, {n_s10_ens} ensembles), legacy solve.py audit: OK.")
    print(f"LEAK_HITS={leak_hits} PYC_COUNT={pyc_count}")
    print(json.dumps(verdict, sort_keys=True))


if __name__ == "__main__":
    main()
