#!/usr/bin/env python3
"""Negative tamper-detection tests for verify.py (pure stdlib, 15 cases)."""
import gzip
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run_verify(workdir):
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        [sys.executable, "-B", "verify.py"],
        cwd=workdir,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True,
    )


def update_manifest(workdir, fname):
    p = os.path.join(workdir, "data", fname)
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    mp = os.path.join(workdir, "data", "MANIFEST.sha256")
    lines = []
    for line in open(mp, "r", encoding="utf-8"):
        parts = line.strip().split()
        if len(parts) == 2 and parts[1] == fname:
            lines.append(f"{h}  {fname}\n")
        elif line.strip():
            lines.append(line if line.endswith("\n") else line + "\n")
    with open(mp, "w", encoding="utf-8") as f:
        f.writelines(lines)


def mutate_gz(workdir, fname, fn, rehash=True):
    p = os.path.join(workdir, "data", fname)
    with gzip.open(p, "rt", encoding="utf-8") as f:
        d = json.load(f)
    fn(d)
    with gzip.open(p, "wt", encoding="utf-8") as f:
        json.dump(d, f)
    if rehash:
        update_manifest(workdir, fname)


def main():
    cases = []

    def test_case(name, mutator, expect_substr):
        with tempfile.TemporaryDirectory() as tmp:
            dst = os.path.join(tmp, "repo")
            shutil.copytree(REPO, dst, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            mutator(dst)
            res = run_verify(dst)
            combined = res.stdout + res.stderr
            ok = (res.returncode != 0) and (expect_substr in combined)
            print(f"  [{'PASS' if ok else 'FAIL'}] {name} (rc={res.returncode})")
            if not ok:
                print(f"    expected substring: {expect_substr!r}")
                print(f"    got: {combined[:400]!r}")
            cases.append(ok)

    # 1. Corrupt byte in suite3 without updating manifest
    def m1(d):
        p = os.path.join(d, "data", "suite3_distributed_disorder.json.gz")
        b = bytearray(open(p, "rb").read())
        b[-1] ^= 0xFF
        open(p, "wb").write(b)
    test_case("1_manifest_sha256_mismatch", m1, "SHA-256 mismatch")

    # 2. Alter stored inv_lB_mean (with updated manifest) -> recomputation mismatch
    def m2(d):
        mutate_gz(d, "suite3_distributed_disorder.json.gz",
                  lambda j: j["matched_438"]["W1"]["radius_0.005"].__setitem__("inv_lB_mean", 9.99e-5))
    test_case("2_ensemble_recomputation_mismatch", m2, "inv_lB_mean")

    # 3. Inject flux_err > 1e-8 into suite2 single defect
    def m3(d):
        mutate_gz(d, "suite2_single_defects.json.gz",
                  lambda j: j["matched_438"]["W1"]["nearest"]["defects"]["plug"].__setitem__("flux_err", 1e-4))
    test_case("3_unitarity_flux_breach", m3, "flux_err")

    # 4. Corrupt reciprocity_err_j0 in suite3
    def m4(d):
        mutate_gz(d, "suite3_distributed_disorder.json.gz",
                  lambda j: j["matched_438"]["W1"]["radius_0.005"].__setitem__("reciprocity_err_j0", 1e-5))
    test_case("4_reciprocity_breach", m4, "reciprocity_err_j0")

    # 5. Corrupt clean_R in suite1
    def m5(d):
        mutate_gz(d, "suite1_operating_points.json.gz",
                  lambda j: j["operating_points"]["W1"]["4.38"].__setitem__("clean_R", 1e-6))
    test_case("5_clean_lead_reflection_breach", m5, "clean_R")

    # 6. Modify legacy/solve.py by 1 byte
    def m6(d):
        p = os.path.join(d, "legacy", "solve.py")
        with open(p, "ab") as f:
            f.write(b"\n")
    test_case("6_legacy_solve_py_tamper", m6, "legacy/solve.py SHA-256 mismatch")

    # 7. Flip below_light_line flag in suite1
    def m7(d):
        mutate_gz(d, "suite1_operating_points.json.gz",
                  lambda j: j["operating_points"]["W1"]["4.38"].__setitem__("below_light_line", False))
    test_case("7_light_line_flag_tamper", m7, "above light line")

    # 8. Inject forbidden path pattern in README.md
    def m8(d):
        p = os.path.join(d, "README.md")
        with open(p, "a", encoding="utf-8") as f:
            f.write("\n/" + "pscr" + "atch/synthetic_leak_test\n")
    test_case("8_leak_scanner_detection", m8, "leak pattern hit")

    # 9. Collapse all 24 gauss_edge_0.50 realizations to a single value (with consistent summary)
    def collapse_roughness(j):
        ens = j["matched_438"]["VH-zz-small"]["gauss_edge_0.50"]
        s0 = dict(ens["samples"][0])
        ens["samples"] = [dict(s0, j=k) for k in range(ens["n_rep"])]
        L = ens["L"]
        inv = -math.log(max(1e-15, s0["T"])) / L
        ens["inv_lB_mean"] = inv
        ens["inv_lB_sem"] = 0.0
        ens["lB_a"] = 1.0 / inv
        ens["R_over_L_mean"] = s0["R"] / L
        ens["R_over_L_sem"] = 0.0
        ens["leak_over_L_mean"] = s0["leak"] / L
        ens["max_abs_flux_err"] = abs(s0["flux_err"])
    def m9(d):
        mutate_gz(d, "suite3_distributed_disorder.json.gz", collapse_roughness)
    test_case("9_roughness_collapsed_realizations", m9, "collapsed roughness realizations")

    # 10. Inject nonzero angular mean into Suite 9 zero_mean profile audit
    def m10(d):
        mutate_gz(d, "suite9_roughness_controls.json.gz",
                  lambda j: j["profile_audit"]["zero_mean"]["gauss_edge_s0.008_r0.09_ell0.50"].__setitem__("max_abs_mean", 0.01))
    test_case("10_roughness_nonzero_mean", m10, "max_abs_mean too large")

    # 11. Inject inflated RMS (0.033a, matching the old bug) into Suite 9 audit
    def m11(d):
        mutate_gz(d, "suite9_roughness_controls.json.gz",
                  lambda j: j["profile_audit"]["zero_mean"]["gauss_edge_s0.008_r0.09_ell0.25"].__setitem__("rms_max", 0.033))
    test_case("11_roughness_rms_drift", m11, "RMS drift")

    # 12. Alter stationary control inv_lB_mean in Suite 9
    def m12(d):
        mutate_gz(d, "suite9_roughness_controls.json.gz",
                  lambda j: j["stationary_438"]["W1"]["gauss_edge_stat_0.06"].__setitem__("inv_lB_mean", 1.23e-4))
    test_case("12_suite9_stat_recomputation_mismatch", m12, "inv_lB_mean")

    # 13. Alter VH-zz-large hole radius to fake a larger minimum gap
    def m13(d):
        mutate_gz(d, "suite1_operating_points.json.gz",
                  lambda j: j["waveguides"]["VH-zz-large"].__setitem__("r1", 0.17))
    test_case("13_hole_gap_geometry_tamper", m13, "gap mismatch")

    # 14. Inject mixed-channel clean_T = 0.4505 (old broadening-basis bug) into VH-bd-small ng=4.38
    def m14(d):
        mutate_gz(d, "suite1_operating_points.json.gz",
                  lambda j: j["operating_points"]["VH-bd-small"]["4.38"].__setitem__("clean_T", 0.4505))
    test_case("14_bloch_clean_T_breach", m14, "clean_T")

    # 15. Alter distributed grid-offset ensemble mean in Suite 10
    def m15(d):
        mutate_gz(d, "suite10_mesh_offset_audit.json.gz",
                  lambda j: j["distributed_offset_438"]["N14_qdxdy"]["W1"]["radius_0.005"].__setitem__("inv_lB_mean", 9.87e-5))
    test_case("15_suite10_offset_recomputation_mismatch", m15, "inv_lB_mean")

    n_pass = sum(cases)
    print(f"Tamper suite: {n_pass}/{len(cases)} detected.")
    sys.exit(0 if n_pass == len(cases) else 1)


if __name__ == "__main__":
    main()
