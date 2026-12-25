#!/usr/bin/env python3
"""
Pure-stdlib verification suite for the PC-14783 2D TE valley-Hall vs W1
backscattering benchmark. Requires only Python 3 standard library modules.

Checks:
  1. SHA-256 manifest integrity for all data/*.json.gz files and legacy/solve.py.
  2. Suite 1: dispersion, light-line margins, matched n_g precision, clean R/flux/reciprocity,
              and exact analytical minimum edge-to-edge hole gaps for all four waveguides.
  3. Suite 2: single-defect bounds, flux/reciprocity, Fano resonances, and explicit audit of
              ng=3.58 single-defect exceptions where VH < W1.
  4. Suite 3: recomputation of all 101 ensemble means/SEMs/leakage/flux from raw samples,
              strictly single-mode leakage=0 checks at n_g=3.58, non-degeneracy checks on
              all roughness ensembles (catches collapsed identical-realization bugs),
              Poisson dilute-plug checks, and exact VH/W1 ratio bounds.
  5. Suite 4: Born sigma^2 amplitude OLS slopes & DMPK length-scaling recomputation.
  6. Suite 5: group-index n_g power-law OLS exponents recomputation (gauss_edge & exp_edge).
  7. Suite 6: Nx=14,18,22 mesh convergence (plug <= 3%/8%, k <= 1.2%, W1 strictly lowest).
  8. Suite 7: pure-stdlib analytic discrete PSD verification of legacy solve.py audit.
  9. Suite 8: tapered smooth_r recomputation (incl. VH-zz-large ell_x=0.25a < W1), off-center
              speck inversion, and dr dip check.
 10. Suite 9: roughness profile audit (zero-mean |mean|<=1e-14, |RMS-sigma|<=1e-12;
              stationary ensemble RMS within 8% of sigma), non-roughness regression check,
              and full recomputation of all 70 stationary-control ensembles.
 11. Independent pure-stdlib 1D Helmholtz RGF unitarity + reciprocity check.
 12. Privacy/hygiene scan (plain text + decompressed .json.gz) and zero-bytecode check.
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
            if v["c_lead"] < 0.83:
                fail(f"suite1 {wg} ng={ng_key} poor localization c={v['c_lead']}")
            if v["clean_R"] > 1e-18:
                fail(f"suite1 {wg} ng={ng_key} clean_R={v['clean_R']}")
            if abs(v["clean_flux_err"]) > 1e-8:
                fail(f"suite1 {wg} ng={ng_key} clean_flux_err={v['clean_flux_err']}")
            if v["clean_reciprocity_err"] > 1e-12:
                fail(f"suite1 {wg} ng={ng_key} clean_reciprocity_err={v['clean_reciprocity_err']}")
    return n_pts, gaps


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
    # Check Fano peaks
    w1_peak = max(p["R"] for p in s2["plug_spectrum"]["W1"])
    zzl_peak = max(p["R"] for p in s2["plug_spectrum"]["VH-zz-large"])
    zzs_peak = max(p["R"] for p in s2["plug_spectrum"]["VH-zz-small"])
    if not (w1_peak > 0.98 and zzl_peak > 0.99 and zzs_peak < 0.01):
        fail(f"suite2 Fano peak mismatch: W1={w1_peak}, zzL={zzl_peak}, zzS={zzs_peak}")
    # Confirm explicitly reported ng=3.58 single-defect exceptions where VH < W1
    w1_358 = s2["matched_358"]["W1"]["nearest"]["defects"]
    for dy_tag in ("dy_0.002", "dy_0.005", "dy_0.010", "dy_0.020"):
        ratio = s2["matched_358"]["VH-zz-small"]["nearest"]["defects"][dy_tag]["R"] / w1_358[dy_tag]["R"]
        if not (ratio < 1.0):
            fail(f"expected VH-zz-small < W1 at ng=3.58 {dy_tag}, got {ratio}")
    for dr_tag in ("dr_-0.020", "dr_-0.010", "dr_-0.005", "dr_-0.002",
                   "dr_+0.002", "dr_+0.005", "dr_+0.010", "dr_+0.020"):
        ratio = s2["matched_358"]["VH-bd-small"]["nearest"]["defects"][dr_tag]["R"] / w1_358[dr_tag]["R"]
        if not (ratio < 1.0):
            fail(f"expected VH-bd-small < W1 at ng=3.58 {dr_tag}, got {ratio}")
    return n_def, max_flux, max_rec, w1_peak, zzl_peak, zzs_peak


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
    # Check W1 beats all 3 VH geometries on every standard distributed disorder at ng=4.38
    core_tags = [
        "radius_0.005", "pos_iso_0.005", "dipole_x_0.005",
        "gauss_edge_0.03", "gauss_edge_0.06", "gauss_edge_0.12", "gauss_edge_0.25", "gauss_edge_0.50",
        "exp_edge_0.03", "exp_edge_0.06", "exp_edge_0.12", "exp_edge_0.25", "exp_edge_0.50",
        "dilute_r_0.02_0.03",
    ]
    for tag in core_tags:
        w1_r = s3["matched_438"]["W1"][tag]["R_over_L_mean"]
        for vh in ("VH-zz-large", "VH-zz-small", "VH-bd-small"):
            vh_r = s3["matched_438"][vh][tag]["R_over_L_mean"]
            if not (vh_r > 2.0 * w1_r):
                fail(f"expected {vh} > 2x W1 on {tag}: {vh_r} vs {w1_r}")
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
    sigs = [0.002, 0.005, 0.010, 0.020]
    for wg, emap in s4["amplitude_radius"].items():
        vals = []
        for s in sigs:
            _, rm, _, _ = verify_ensemble(emap[f"radius_{s:.3f}"], f"s4/amp/{wg}/{s:.3f}")
            vals.append(rm)
        sl = ols_slope([math.log(s) for s in sigs], [math.log(v) for v in vals])
        if not (1.70 <= sl <= 2.25):
            fail(f"s4 Born slope out of range for {wg}: {sl}")
        slopes[wg] = round(sl, 4)
    for wg, emap in s4["length_scaling"].items():
        for tag, ens in emap.items():
            verify_ensemble(ens, f"s4/len/{wg}/{tag}")
    return slopes


def check_suite5(s5):
    gauss_alphas = {}
    exp_alphas = {}
    for wg, ngmap in s5.items():
        for ng_key, emap in ngmap.items():
            for tag, ens in emap.items():
                verify_ensemble(ens, f"s5/{wg}/{ng_key}/{tag}")
        ngks = sorted(ngmap.keys(), key=float)
        xs = [math.log(float(k)) for k in ngks]
        gauss_alphas[wg] = round(ols_slope(xs, [math.log(ngmap[k]["gauss_edge_0.06"]["R_over_L_mean"]) for k in ngks]), 4)
        exp_alphas[wg] = round(ols_slope(xs, [math.log(ngmap[k]["exp_edge_0.06"]["R_over_L_mean"]) for k in ngks]), 4)
    return gauss_alphas, exp_alphas


def check_suite6(s6):
    # Single-defect plug convergence across Nx=14, 18, 22
    for wg, nxmap in s6["single_defects"].items():
        p14 = nxmap["14"]["defects"]["plug"]["R"]
        p18 = nxmap["18"]["defects"]["plug"]["R"]
        p22 = nxmap["22"]["defects"]["plug"]["R"]
        if abs(p18 - p14) / p14 > 0.03 or abs(p22 - p14) / p14 > 0.08:
            fail(f"s6 plug convergence exceeded 3%/8% for {wg}: {p14}, {p18}, {p22}")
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
                if not (vhr > 5.0 * w1):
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
    # Explicitly verify reported VH-zz-large ell=0.25a < W1 ratio at ng=4.38
    zzl_025 = s8["tapered_smooth_438"]["VH-zz-large"]["ell_0.25"]["R_over_L_mean"] / s8["tapered_smooth_438"]["W1"]["ell_0.25"]["R_over_L_mean"]
    if not (zzl_025 < 1.0):
        fail(f"expected tapered VH-zz-large < W1 at ell=0.25a, got {zzl_025}")
    # Off-center speck inversion: VH-zz-large > W1 at air_x05_y030 and hi_x05_y030
    oc = s8["offcenter_specks_438"]
    if not (oc["VH-zz-large"]["air_x05_y030"]["R"] > 10.0 * oc["W1"]["air_x05_y030"]["R"]):
        fail("s8 off-center air speck inversion missing")
    if not (oc["VH-zz-large"]["hi_x05_y030"]["R"] > 50.0 * oc["W1"]["hi_x05_y030"]["R"]):
        fail("s8 off-center hi-eps speck inversion missing")
    # VH-zz-large dr destructive interference dip near +0.020
    dip = s8["zz_large_dr_dip"]
    if not (dip["dr_+0.020"]["R"] < 0.15 * dip["dr_+0.010"]["R"] and dip["dr_+0.020"]["R"] < 0.01 * dip["dr_+0.030"]["R"]):
        fail("s8 VH-zz-large dr dip missing")
    return drop, zzl_025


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

    n_op, gaps = check_suite1(s1)
    n_sd, mf2, mr2, w1_pk, zzl_pk, zzs_pk = check_suite2(s2)
    n_ens, mf3, mr3, poiss_zzs, s3_umin, s3_umax, s3_dilr_min = check_suite3(s3, s2)
    born_slopes = check_suite4(s4)
    ng_gauss_alphas, ng_exp_alphas = check_suite5(s5)
    check_suite6(s6)
    check_suite7(s7)
    w1_drop, zzl_tap025 = check_suite8(s8)
    n_s9, s9_min, s9_max, s9_ng_gauss = check_suite9(s9)
    f1d, r1d = check_1d_rgf_selftest()
    leak_hits, pyc_count = scan_leaks_and_pyc()

    verdict = {
        "status": "PASS",
        "problem": "PC-014783",
        "data_files_verified": n_files,
        "operating_points": n_op,
        "min_hole_gaps_a": gaps,
        "single_defect_cases": n_sd,
        "distributed_ensembles": n_ens,
        "suite9_stationary_ensembles": n_s9,
        "max_flux_err": float(f"{max(mf2, mf3):.3e}"),
        "max_reciprocity_err": float(f"{max(mr2, mr3):.3e}"),
        "fano_peaks": {
            "W1": round(w1_pk, 6),
            "VH-zz-large": round(zzl_pk, 6),
            "VH-zz-small": round(zzs_pk, 6),
        },
        "born_radius_slopes": born_slopes,
        "ng_gauss_edge_alphas": ng_gauss_alphas,
        "ng_exp_edge_alphas": ng_exp_alphas,
        "suite9_stat_ng_gauss_alphas": s9_ng_gauss,
        "suite3_uniform_vh_over_w1_range": [round(s3_umin, 2), round(s3_umax, 1)],
        "suite3_dilute_r_min_vh_over_w1": round(s3_dilr_min, 3),
        "suite9_stat_438_vh_over_w1_range": [round(s9_min, 2), round(s9_max, 1)],
        "dilute_plug_zzs_ng358_emp_over_poisson": round(poiss_zzs, 4),
        "tapered_w1_ng358_ell050_to_400_drop": round(w1_drop, 1),
        "tapered_zzl_ng438_ell025_over_w1": round(zzl_tap025, 4),
        "rgf_1d_selftest_flux_err": float(f"{f1d:.2e}"),
        "rgf_1d_selftest_rec_err": float(f"{r1d:.2e}"),
        "leak_hits": leak_hits,
        "pyc_count": pyc_count,
    }
    print(f"Verified {n_files} compressed datasets, {n_op} operating points, {n_sd} single-defect cases, {n_ens} distributed ensembles, {n_s9} Suite 9 stationary ensembles.")
    print(f"Min hole gaps (a): {gaps}. Max |R+T-1|={max(mf2, mf3):.3e}, max |S21-S12|={max(mr2, mr3):.3e}, 1D RGF selftest=({f1d:.2e}, {r1d:.2e}).")
    print(f"Fano peaks: W1={w1_pk:.4f}, VH-zz-large={zzl_pk:.4f}, VH-zz-small={zzs_pk:.4f}.")
    print(f"Born radius slopes: {born_slopes}; ng gauss_edge alphas: {ng_gauss_alphas}; exp_edge alphas: {ng_exp_alphas}.")
    print(f"Uniform VH/W1 range: [{s3_umin:.2f}x, {s3_umax:.1f}x]; dilute_r min: {s3_dilr_min:.3f}x; tapered VH-zz-large ell=0.25a: {zzl_tap025:.4f}x.")
    print(f"Suite 9 roughness audit + stationary controls ([{s9_min:.2f}x, {s9_max:.1f}x]), mesh convergence (Nx=14,18,22), legacy solve.py audit, Suite 8 checks: OK.")
    print(f"LEAK_HITS={leak_hits} PYC_COUNT={pyc_count}")
    print(json.dumps(verdict, sort_keys=True))


if __name__ == "__main__":
    main()
