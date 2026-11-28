"""One-command end-to-end verification for the Zenodo reproduction archive."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile


def verify_sha256sums(root: Path) -> None:
    manifest = root / "SHA256SUMS"
    entries = [line.strip() for line in manifest.read_text(encoding="utf-8").splitlines() if line.strip()]
    for entry in entries:
        expected_hash, rel_path = entry.split(None, 1)
        rel_path = rel_path.strip()
        target = root / rel_path
        if not target.is_file():
            raise FileNotFoundError(f"Missing file listed in SHA256SUMS: {rel_path}")
        actual_hash = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual_hash != expected_hash:
            raise AssertionError(
                f"SHA-256 mismatch for {rel_path}: expected {expected_hash}, got {actual_hash}"
            )
    print(f"[PASS] SHA256SUMS verified ({len(entries)} files).")


def main() -> None:
    root = Path(__file__).resolve().parent
    print(f"Repository root: {root}")
    print(f"Python: {sys.version.split()[0]}")

    verify_sha256sums(root)

    with tempfile.TemporaryDirectory(prefix="spectral_envelope_verify_") as tmp:
        tmp_dir = Path(tmp)

        # 1. Exact certificate regeneration and byte-level comparison
        regen_cert = tmp_dir / "certificates.regenerated.json"
        print("\n[STEP 1/3] Running verify_independent.py ...")
        subprocess.run(
            [sys.executable, "-u", str(root / "verify_independent.py"), "--certificate", str(regen_cert)],
            cwd=root,
            check=True,
        )
        ref_cert = (root / "certificates.json").read_bytes()
        new_cert = regen_cert.read_bytes()
        if ref_cert != new_cert:
            raise AssertionError("Regenerated certificates.json differs from reference certificates.json.")
        print("[PASS] Regenerated certificates.json is byte-identical to reference.")

        # 2. Literature cross-check against Chang-Lin Theorem 1.1
        print("\n[STEP 2/3] Running crosscheck_chang_lin.py ...")
        subprocess.run(
            [sys.executable, str(root / "crosscheck_chang_lin.py")],
            cwd=root,
            check=True,
        )
        print("[PASS] Chang-Lin Theorem 1.1 tree census cross-check passed (198 strict trees).")

        # 3. Plot coordinate data regeneration and byte-level comparison
        regen_tex = tmp_dir / "spectral-data.regenerated.tex"
        print("\n[STEP 3/3] Running generate_figures.py ...")
        subprocess.run(
            [
                sys.executable,
                str(root / "generate_figures.py"),
                "--certificate",
                str(root / "certificates.json"),
                "--out",
                str(regen_tex),
            ],
            cwd=root,
            check=True,
        )
        ref_tex = (root / "figures" / "spectral-data.tex").read_bytes()
        new_tex = regen_tex.read_bytes()
        if ref_tex != new_tex:
            raise AssertionError("Regenerated figures/spectral-data.tex differs from reference.")
        print("[PASS] Regenerated figures/spectral-data.tex is byte-identical to reference.")

    print("\nALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
