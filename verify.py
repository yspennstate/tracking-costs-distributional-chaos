"""Reproduce the published finite checks with Python 3.10 or newer."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
PROGRAMS = ("gauges", "cover", "capacity", "reset", "circuits", "short")
FILES = {"README.md", "AUDIT.md", "tracking.pdf", "tracking.tex", "verify.py"}
FILES.update(f"{name}.py" for name in PROGRAMS)
FILES.update(f"outputs/{name}.txt" for name in PROGRAMS)


def manifest():
    rows = (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    seen = set()
    for row in rows:
        digest, name = row.split("  ", 1)
        if name not in FILES or name in seen:
            raise SystemExit(f"Unexpected or repeated manifest entry for {name}")
        path = ROOT / name
        if path.resolve() != path or sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit(f"Checksum mismatch for {name}")
        seen.add(name)
    if seen != FILES:
        raise SystemExit(f"Missing entries {sorted(FILES - seen)}")
    print("Checked", len(seen), "file digests.", flush=True)


def run():
    if sys.version_info < (3, 10) or not __debug__:
        raise SystemExit("Use Python 3.10 or later with assertions enabled.")
    manifest()
    runner = (
        "import sys, runpy, pathlib\n"
        "sys.path.insert(0, str(pathlib.Path.cwd()))\n"
        "runpy.run_path(sys.argv[1], run_name='__main__')\n"
    )
    for name in PROGRAMS:
        result = subprocess.run(
            [sys.executable, "-I", "-B", "-X", "utf8", "-c", runner, name + ".py"],
            cwd=ROOT, capture_output=True, check=False,
        )
        if result.returncode or result.stderr:
            sys.stderr.buffer.write(result.stderr)
            raise SystemExit(f"{name} failed with exit status {result.returncode}")
        actual = result.stdout.replace(b"\r\n", b"\n")
        expected = (ROOT / "outputs" / (name + ".txt")).read_bytes()
        if actual != expected:
            raise SystemExit(f"Output differs for {name}")
        print(name, "matched", flush=True)


if __name__ == "__main__":
    run()
