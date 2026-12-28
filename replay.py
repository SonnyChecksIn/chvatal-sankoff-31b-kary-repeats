"""Offline verification for the direct k=3..12 upper-bound repository."""
import argparse
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent


def check_manifest(path):
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split("  ", 1)
        target = root / name
        if not target.is_file():
            raise FileNotFoundError("missing " + name)
        h = sha256()
        with target.open("rb") as stream:
            for block in iter(lambda: stream.read(1 << 20), b""):
                h.update(block)
        if h.hexdigest() != digest:
            raise ValueError("checksum mismatch: " + name)


def run(script, *params):
    print("Checking", script, *params, flush=True)
    return subprocess.check_output(
        [sys.executable, "-B", "-I", "-S", "-O", "-W", "error", str(root / script), *params],
        text=True,
    )


def match(log_path, script):
    obs = run(script)
    if obs != (root / log_path).read_text():
        raise ValueError("unexpected output for " + log_path)
    print(obs, flush=True)


parser = argparse.ArgumentParser()
parser.add_argument("--quick", action="store_true", help="check k=5 only among large vectors")
parser.add_argument("--dual", action="store_true", help="run optional grouped k=4 cross-check")
args = parser.parse_args()

check_manifest(root / "SHA256SUMS.txt")
print("Tracked manifest PASS", flush=True)

match("primary/compare.log", "primary/compare.py")
match("primary/tiny.log", "primary/tiny.py")
match("primary/short.log", "primary/short.py")

if args.quick:
    msg = run("primary/verify.py", "5")
    if msg.splitlines()[1] not in (root / "primary/replay.log").read_text().splitlines():
        raise ValueError("k=5 output mismatch")
    print(msg, flush=True)
else:
    check_manifest(root / "VECTOR_HASHES.txt")
    print("Vector digests PASS", flush=True)
    match("primary/replay.log", "primary/verify.py")

if args.dual:
    print(run("primary/dual.py"), flush=True)

print("PASS for selected checks. Direct coverage:", "k=5 only" if args.quick else "k=3 through 12")
print("Paper proof draft in primary/PROOF.md is separate from finite integer checks.")
