# Chvátal–Sankoff Upper Bounds (`k = 3..12`) via Repetition Weights

Sonny (`GoCheckYourself.org`) · 28 December 2026 · Unrefereed

Ten direct strict upper bounds on the Chvátal–Sankoff constants $\gamma_k$ for two independent uniformly random words of equal length over an alphabet of size $k \in \{3, \ldots, 12\}$. The main four-letter bound is

$$\gamma_4 < 0.676635618136.$$

It uses a selective $7 \times 6$ truncated boundary with two repetition weights (lags $1$ and $2$ on each word) and requires no imported spectral witness or chain redistribution.

## Direct bounds

| Letters ($k$) | Previous registry decimal | New strict upper bound (`*`) | States | Labelled transitions |
| ---: | ---: | ---: | ---: | ---: |
| 3 | `0.737495` | `0.736810348340` | `14,047,538` | `68,894,565` |
| 4 | `0.677442958670394` | `0.676635618136` | `81,207,859` | `527,242,108` |
| 5 | `0.639168` | `0.636481355399` | `1,960,717` | `15,251,850` |
| 6 | `0.610128` | `0.601050134192` | `3,274,563` | `29,434,964` |
| 7 | `0.581401` | `0.572066568849` | `4,683,384` | `47,930,987` |
| 8 | `0.557120` | `0.547495597887` | `6,125,953` | `70,924,863` |
| 9 | `0.535463472912` | `0.526517450163` | `7,576,459` | `98,409,446` |
| 10 | `0.513624222001` | `0.508064106167` | `9,030,035` | `130,365,298` |
| 11 | `0.494471743510` | `0.491675056626` | `10,486,322` | `166,795,688` |
| 12 | `0.477454160134` | `0.477088897421` | `11,945,313` | `207,708,426` |

Totals: **`150,338,143` canonical states** and **`1,362,958,195` labelled transitions**. Each decimal is strictly outward above the exact rational enclosure of $(2\log(kz) + (2/k)\log(ab))/\log\lambda$. All finite integer inequalities are verified in `__int128_t` with zero floating-point arithmetic in the checker. The covering argument in [primary/PROOF.md](primary/PROOF.md) and [primary/METHOD.md](primary/METHOD.md) is a paper proof draft (not formalized in Lean 4); all rows remain marked `*` pending independent third-party replay.

## Method summary

Each word charges factor $a$ for repeating the previous letter and factor $b$ for repeating the letter two positions back (with padding $w_{-1} = w_0 = 0$). Exact linearity of expectation gives $\mathbb{E}[\log G(X) + \log G(Y)] = 2n\log(ab)/k$, and the suffix-restoration bound $z(k - 1 + ab) \le 1$ is enforced in integer arithmetic by `primary/check.cpp`. Both newest letters on each arm survive the leading-`1` reduction. For $k = 4$, `encode` selectively lowers the oldest `X` value by `1` whenever the next two `X` increments are `01`, replacing `01` by `11` while keeping all lower-bound invariants and both lag letters intact. `primary/compare.py` independently re-checks all ten log enclosures with a 256-term Mercator series for $-\log(1 - u)$.

## Witness assets (release `v1.0.0`)

The ten little-endian `uint32` witness vectors (`574 MiB` total raw) are distributed as zstd release assets rather than committed to Git:

- `vectors-k3-k12.tar.zst` (`471 MiB`, SHA-256 `1e9d172c36f27475c90f5616cae2d361c1535461ad888659db2e9149f51e5c10`) — all ten vectors `k3.u32` through `k12.u32`
- `k5.u32.zst` (`5.45 MiB`, SHA-256 `74ee5a56ce9252979e9a21df1ced1d8a0d5f43da9812bda42252c4605e53afb7`) — optional standalone `k = 5` vector for quick replay

Individual raw vector digests are in [VECTOR_HASHES.txt](VECTOR_HASHES.txt); release archive digests are in [RELEASE_ASSETS_SHA256SUMS.txt](RELEASE_ASSETS_SHA256SUMS.txt).

## Offline replay

Requirements: 64-bit Linux, Python 3.10+, `g++` (C++17 with `__int128_t`), and `zstd`. No network, Python packages, or optimizer are needed after downloading the release asset.

```sh
# 1. Verify tracked files and restore witness vectors
sha256sum --strict -c SHA256SUMS.txt
sha256sum --strict -c RELEASE_ASSETS_SHA256SUMS.txt
mkdir -p primary/vectors
zstd -d -c vectors-k3-k12.tar.zst | tar -xf - -C primary/vectors
sha256sum --strict -c VECTOR_HASHES.txt

# 2. Quick check (manifest, rational log cross-check, tiny/short audits, k=5)
python3 -B -O -I -S -W error replay.py --quick

# 3. Full exact check (all ten witnesses k=3..12, ~2.1 GiB peak RSS at JOBS=1)
JOBS=1 python3 -B -O -I -S -W error replay.py

# 4. Optional second exact four-letter pass (grouped transitions, ~4.5 GiB peak RSS)
python3 -B -O -I -S -W error replay.py --dual
```

A single alphabet can be checked with `python3 -B -O -I -S -W error primary/verify.py 5`. Optional candidate regeneration (`primary/generate.py`) requires `g++` with OpenMP; regenerated floating-point vectors must always be re-checked by `primary/check.cpp`.

## Provenance and disclosures

Upstream credits and baseline snapshot SHAs are recorded in [SOURCES.md](SOURCES.md). Code, proof drafts, and checks were prepared using the GCY Standard AI-enabled workflow under Sonny's direction and review. This repository holds only the direct `k = 3..12` upper-bound certificates; no imported spectral witness or conditional extension is included.
