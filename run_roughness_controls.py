"""
Generates Suite 9 (data/suite9_roughness_controls.json.gz):
  1. Per-hole roughness profile RMS / mean / min-radius audit for both
     zero-mean per-hole roughness (gauss_edge, exp_edge; primary Suites 3-6)
     and stationary periodic Gaussian roughness retaining m=0
     (gauss_edge_stat, exp_edge_stat; analytical ensemble RMS=sigma).
  2. Stationary-process (m=0 retained) control ensembles at matched ng=4.38
     (ell_c in {0.03, 0.06, 0.12, 0.25, 0.50}), strictly single-mode ng=3.58
     (ell_c=0.06), and the Suite 5 ng sweep (ell_c=0.06).
  3. Clean-environment check: recomputes the exact Suite 3 W1 ng=4.38
     radius_0.005 ensemble and records max |dR|, |dT| against the stored file.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

import gzip
import json
import math
import time
import numpy as np

from run_study import (
    SEED_BASE, NX_MAIN, MATCHED_FREQS, DATA_DIR,
    prepare_lead, run_lead_ensembles, refine_w1_645, stable_seed,
)


def audit_profiles():
    """Audit raw generated dr(theta) statistics across all radii/ells/conventions."""
    M = 64
    out = {"zero_mean": {}, "stationary": {}}
    configs = [
        ("gauss_edge", 0.008, [0.03, 0.06, 0.12, 0.25, 0.50]),
        ("gauss_edge", 0.010, [0.06]),
        ("exp_edge",   0.008, [0.03, 0.06, 0.12, 0.25, 0.50]),
    ]
    n_draws = 400
    for mode, suffix in [("zero_mean", ""), ("stationary", "_stat")]:
        for base_kind, sigma, ells in configs:
            kind = base_kind + suffix
            for hr in (0.30, 0.25, 0.09):
                for ell in ells:
                    rng = np.random.default_rng(stable_seed(SEED_BASE, "audit", kind, hr, sigma, ell))
                    mq = np.fft.fftfreq(M, d=1.0 / M) / hr
                    if base_kind == "gauss_edge":
                        filt = np.exp(-0.25 * (ell * mq) ** 2)
                    else:
                        filt = 1.0 / np.sqrt(1.0 + (ell * mq) ** 2)
                    if mode == "stationary":
                        filt = filt * (sigma / math.sqrt(float(np.mean(filt ** 2))))
                    else:
                        filt[0] = 0.0
                    means, rms_vals, abs_maxes, min_rlocs, var_list = [], [], [], [], []
                    for _ in range(n_draws):
                        u = rng.normal(size=M)
                        dr = np.fft.ifft(np.fft.fft(u) * filt).real
                        if mode == "zero_mean":
                            dr -= np.mean(dr)
                            dr *= sigma / max(1e-15, np.std(dr))
                        means.append(abs(float(np.mean(dr))))
                        ms = float(np.mean(dr ** 2))
                        var_list.append(ms)
                        rms_vals.append(math.sqrt(ms))
                        abs_maxes.append(float(np.max(np.abs(dr))))
                        min_rlocs.append(float(hr + np.min(dr)))
                    key = f"{base_kind}_s{sigma:.3f}_r{hr:.2f}_ell{ell:.2f}"
                    out[mode][key] = dict(
                        kind=kind, sigma=sigma, hr=hr, ell=ell, n_draws=n_draws,
                        max_abs_mean=float(max(means)),
                        rms_min=float(min(rms_vals)),
                        rms_median=float(np.median(rms_vals)),
                        rms_max=float(max(rms_vals)),
                        ensemble_rms=math.sqrt(float(np.mean(var_list))),
                        max_abs_dr=float(max(abs_maxes)),
                        min_r_loc=float(min(min_rlocs)),
                    )
    return out


def main():
    t0 = time.time()
    refine_w1_645()
    print("=== Suite 9: Roughness Profile Audit & Stationary (m=0 retained) Controls ===", flush=True)
    profile_audit = audit_profiles()
    zm_max_mean = max(v["max_abs_mean"] for v in profile_audit["zero_mean"].values())
    zm_rms_err = max(max(abs(v["rms_min"] - v["sigma"]), abs(v["rms_max"] - v["sigma"]))
                     for v in profile_audit["zero_mean"].values())
    zm_min_r = min(v["min_r_loc"] for v in profile_audit["zero_mean"].values())
    st_max_rel = max(abs(v["ensemble_rms"] - v["sigma"]) / v["sigma"]
                     for v in profile_audit["stationary"].values())
    print(f"  Profile audit: zero_mean max|mean|={zm_max_mean:.2e} max|RMS-sig|={zm_rms_err:.2e} "
          f"min_r_loc={zm_min_r:.4f}a | stationary max|ensRMS/sig-1|={st_max_rel:.3f}", flush=True)

    # Prepare leads needed
    leads = {}
    for wg, ng_keys in [
        ("W1",          ["3.58", "4.38", "5.53", "6.45", "7.63"]),
        ("VH-zz-large", ["4.38", "5.53", "6.45"]),
        ("VH-zz-small", ["3.58", "4.38"]),
        ("VH-bd-small", ["3.58", "4.38", "5.53", "7.63"]),
    ]:
        leads[wg] = {nk: prepare_lead(wg, MATCHED_FREQS[wg][nk], NX_MAIN) for nk in ng_keys}

    # Regression check vs stored Suite 3 W1 ng=4.38 radius_0.005
    s3_path = os.path.join(DATA_DIR, "suite3_distributed_disorder.json.gz")
    with gzip.open(s3_path, "rt", encoding="utf-8") as f:
        s3_old = json.load(f)
    reg = run_lead_ensembles(leads["W1"]["4.38"], "4.38", [
        ("radius_0.005", "radius", dict(sigma=0.005), 20, 24),
    ])["radius_0.005"]
    old_reg = s3_old["matched_438"]["W1"]["radius_0.005"]
    max_dR = max(abs(a["R"] - b["R"]) for a, b in zip(reg["samples"], old_reg["samples"]))
    max_dT = max(abs(a["T"] - b["T"]) for a, b in zip(reg["samples"], old_reg["samples"]))
    print(f"  Regression check (W1/4.38/radius_0.005): max|dR|={max_dR:.2e} max|dT|={max_dT:.2e}", flush=True)

    # Stationary controls @ ng=4.38
    stat_438_tasks = [
        (f"{base}_stat_{ell:.2f}", f"{base}_stat", dict(sigma=0.008, ell=ell), 20, 24)
        for base in ("gauss_edge", "exp_edge")
        for ell in (0.03, 0.06, 0.12, 0.25, 0.50)
    ]
    stationary_438 = {}
    print("\n--- Stationary (m=0 retained) @ ng=4.38 ---", flush=True)
    for wg in ["W1", "VH-zz-large", "VH-zz-small", "VH-bd-small"]:
        stationary_438[wg] = run_lead_ensembles(leads[wg]["4.38"], "4.38", stat_438_tasks)

    # Stationary controls @ ng=3.58
    stat_358_tasks = [
        ("gauss_edge_stat_0.06", "gauss_edge_stat", dict(sigma=0.008, ell=0.06), 20, 24),
        ("exp_edge_stat_0.06",   "exp_edge_stat",   dict(sigma=0.008, ell=0.06), 20, 24),
    ]
    stationary_358 = {}
    print("\n--- Stationary (m=0 retained) @ ng=3.58 ---", flush=True)
    for wg in ["W1", "VH-zz-small", "VH-bd-small"]:
        stationary_358[wg] = run_lead_ensembles(leads[wg]["3.58"], "3.58", stat_358_tasks)

    # Stationary controls ng sweep
    stat_ng_tasks = [
        ("gauss_edge_stat_0.06", "gauss_edge_stat", dict(sigma=0.008, ell=0.06), 20, 20),
        ("exp_edge_stat_0.06",   "exp_edge_stat",   dict(sigma=0.008, ell=0.06), 20, 20),
    ]
    stationary_ng_sweep = {}
    print("\n--- Stationary (m=0 retained) ng sweep ---", flush=True)
    for wg, ng_keys in [
        ("W1",          ["3.58", "4.38", "5.53", "6.45", "7.63"]),
        ("VH-zz-large", ["4.38", "5.53", "6.45"]),
        ("VH-bd-small", ["3.58", "4.38", "5.53", "7.63"]),
    ]:
        stationary_ng_sweep[wg] = {}
        for nk in ng_keys:
            stationary_ng_sweep[wg][nk] = run_lead_ensembles(leads[wg][nk], nk, stat_ng_tasks)

    out = dict(
        profile_audit=profile_audit,
        non_roughness_regression_check=dict(
            ensemble="s3/matched_438/W1/radius_0.005",
            max_abs_dR=max_dR,
            max_abs_dT=max_dT,
        ),
        stationary_438=stationary_438,
        stationary_358=stationary_358,
        stationary_ng_sweep=stationary_ng_sweep,
    )
    out_path = os.path.join(DATA_DIR, "suite9_roughness_controls.json")
    with open(out_path, "w") as f:
        json.dump(out, f)
    print(f"\nSuite 9 complete in {time.time() - t0:.1f}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
