#!/usr/bin/env python3
"""Negative tamper-detection tests for verify.py (pure stdlib, >= 8 cases)."""
import gzip
import hashlib
import json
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

    n_pass = sum(cases)
    print(f"Tamper suite: {n_pass}/{len(cases)} detected.")
    sys.exit(0 if n_pass == len(cases) else 1)


if __name__ == "__main__":
    main()
