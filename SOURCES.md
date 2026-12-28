# Provenance and Attribution

The comparison baseline is the snapshot read on 28 December 2026 from [`teorth/optimizationproblems`](https://github.com/teorth/optimizationproblems) (`main` `cf8f9a10cc317af6b0da7387edc5b7a068c6388b`):

- [`constants/31b.md`](https://github.com/teorth/optimizationproblems/blob/cf8f9a10cc317af6b0da7387edc5b7a068c6388b/constants/31b.md), Git blob `5d02bbde8745db09ed245b11f0c3089a9e4244dd`
- [`constants/31a.md`](https://github.com/teorth/optimizationproblems/blob/cf8f9a10cc317af6b0da7387edc5b7a068c6388b/constants/31a.md), Git blob `df941234b4e5deb52d7c89fba1b189a91159aa85`

These are snapshot comparisons only; no priority claim over unindexed or later work is intended. Prior registry entries include unrefereed results.

## Credits and prior work

This work builds on the path framework of Vladimír Dančík and George S. Lueker, the mask-closed single-step construction of [W. Kirschenman](https://github.com/willk30/optimization-certificates/tree/ab5bedb47f8814abfc041291aa6f8dc27ed3b259/c31b-upper) (`[Kir2026]`), and [Sonny's reduced construction](https://github.com/SonnyChecksIn/chvatal-sankoff-upper-bound-31b/tree/462628e227dba4c6afdfe2eb8bdda51f5884a21a) (`[Son2026h]`), including prefix padding attributed to Alex Gu (`[Gu2026]`) and removal of irrelevant leading letters adapted from Zachary Frazier (`[Fra2026]`). The use of local letter repetitions in LCS upper bounds has precedent in [Jiarui Xu's block method](https://github.com/kryptonite309/lcs-block-bounds/tree/4b9028cb584df88da88f737da1a1ac43468fd8d2) (`[Xu2026blocks]`).

Row-by-row comparison baselines:

- **`k = 3`:** Registry lists `0.737495*` (`[J2026a]`). [Leandre Jack's `k`-ary certificate](https://github.com/leandrejack-afk/chvatal-sankoff-bound/tree/f5f250f/kary) (`certify_k3_h7.out`) prints `0.737494265019612` (`primary/verify.py` uses the slightly tighter comparison threshold `0.7374942650`, leaving gap `~6.84e-4`).
- **`k = 4`:** Registry lists `< 677442958670394/10^15 = 0.677442958670394*` (`[Col2026-31b-ub]`, Theo Coleman, [commit `933cd06d`](https://github.com/c1theo/c31b-chvatal-sankoff-certificate/tree/933cd06dec0ed37b78567d8b6d0f4ff1448eace9), building on `[NW2026-31b]` Devin Wright, `[Son2026-31b-ub]`, `[Tir2026-31b-v3]`, `[Tir2026-31b-v2]`, and `[Son2026h]`). The lower endpoint of `[Col2026-31b-ub]`'s enclosure is `0.6774429586703933`. None of those four-letter graph parameters or external witnesses are assumed in the direct proof here.
- **`k = 5..8`:** [Aditya Veer Parmar's multi-alphabet work](https://github.com/avp1598/c31b-kary-chvatal-sankoff/tree/cd229c7cc1075ba4044fb31376f3059a05870fba) (`[Par2026b]`), listing finer values `0.639167276173`, `0.610127381510`, `0.581400049293`, and `0.557119055223` respectively.
- **`k = 9..12`:** [Jiarui Xu's auxiliary bounds](https://github.com/kryptonite309/lcs-block-bounds/tree/4b9028cb584df88da88f737da1a1ac43468fd8d2) (`[Xu2026blocks]`), using exact fractions `(k+8)/(8k) + r_k/10^10` with `r_9..r_12 = 2993523618, 2886242220, 2785626526, 2691208268`.

## Scope and review state

This repository contains only the ten direct upper-bound witnesses (`primary/`, `logs.py`, `replay.py`, and release-asset digests). No conditional extension or imported witness is included. Work was prepared using the GCY Standard AI-enabled workflow under Sonny's direction and review. Independent third-party replay has not yet been completed; all rows retain `*`.
