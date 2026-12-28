"""Check the preserved WEB archive and reproducibility of its research index."""
import hashlib
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "data/scripture/original/eng-web_usfm.zip"
INDEX = ROOT / "data/scripture/web"
EXPECTED_SHA256 = (
    "a12508411d99565f17597fc7bc48758db0a28e9370c08bbe24cd7c888939487f"
)


def validate():
    digest = hashlib.sha256(ARCHIVE.read_bytes()).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("Original WEB archive checksum changed.")
    with zipfile.ZipFile(ARCHIVE) as source:
        if source.testzip() is not None:
            raise ValueError("Original WEB archive is corrupted.")
    print("PASS: Original WEB archive matches preserved SHA-256.", flush=True)

    with tempfile.TemporaryDirectory() as directory:
        output = Path(directory)
        subprocess.run([
            sys.executable, str(ROOT / "tools/convert_web.py"),
            str(ARCHIVE), "--output", str(output)
        ], check=True)
        expected = {p.name for p in output.glob("*.json")}
        actual = {p.name for p in INDEX.glob("*.json")}
        if len(expected) != 67 or expected != actual:
            raise ValueError("Research index file inventory mismatch.")
        for name in sorted(expected):
            if (output / name).read_bytes() != (INDEX / name).read_bytes():
                raise ValueError(f"Research index differs: {name}")
    print("PASS: All 67 research index JSON files match fresh conversion.")
    print("Full-fidelity rendering and textual accuracy are not verified.")


if __name__ == "__main__":
    try:
        validate()
    except (OSError, ValueError, zipfile.BadZipFile,
            subprocess.CalledProcessError) as error:
        sys.exit(f"ERROR: {error}")
