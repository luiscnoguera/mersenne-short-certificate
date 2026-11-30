# Abbreviated Deterministic Mersenne Primality Certificates

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24663526.svg)](https://doi.org/10.5281/zenodo.24663526)
[![Implementation](https://img.shields.io/badge/Implementation-Mersenne66-blue?logo=github)](https://github.com/luiscnoguera/Mersenne66)
[![Download](https://img.shields.io/badge/Download-Windows%20x64-0078D6?logo=windows)](https://github.com/luiscnoguera/Mersenne66/releases)
[![Software License](https://img.shields.io/badge/Software%20License-MIT-green)](https://github.com/luiscnoguera/Mersenne66/blob/main/LICENSE)

**Luis Noguera — Research release 0.1.0 (2026-11-29)**

Preprint and offline experimental software; not an official GIMPS work type. AI-assisted derivation, drafting and programming; author review and independent scientific review pending.

## Research Overview

This research investigates abbreviated deterministic primality certificates for Mersenne numbers, reducing the number of modular squarings required for independent primality verification by approximately **66.67%** compared with conventional Lucas–Lehmer.

For odd `p >= 5`, let `N = 2^p - 1`, `j = floor(p/3)+1` and `T(x) = x*x-2 mod N`. A canonical residue `c` satisfying `T^(j-2)(c)=0` is sufficient to establish the primality of `N` in exact arithmetic.

See [the mathematical proof](docs/paper.pdf). The provenance of the certificate from the standard Lucas–Lehmer seed 4 need not be trusted.

## Experimental Implementation — Mersenne66

The mathematical framework developed in this research has been extended into a publicly available computational implementation called **Mersenne66**.

[![Mersenne66 graphical interface](https://raw.githubusercontent.com/luiscnoguera/Mersenne66/main/screenshot.png)](https://github.com/luiscnoguera/Mersenne66)

Mersenne66 provides a graphical interface, high-performance arithmetic engines, certificate generation, preliminary trial factoring, extended Jacobi filtering, and independent primality verification.

| Computational model | Relative cost |
|---|---:|
| Initial Lucas–Lehmer computation | 100% |
| Abbreviated deterministic confirmation | ≈33.33% |
| Estimated auxiliary verification budget | 1–2% |
| Target independent verification cost | ≈35% |
| Potential verification savings | ≈65% |

The proposed method addresses subsequent deterministic primality confirmation, rather than replacing the existing GIMPS PRP proof system.

The software supports GWNUM, GMP, MPN and FFTW, with GWNUM recommended for maximum computational performance and GMP/MPN available for exact arithmetic verification.

**Explore the implementation:**

- [Mersenne66 — Source code and documentation](https://github.com/luiscnoguera/Mersenne66)
- [Download the Windows application](https://github.com/luiscnoguera/Mersenne66/releases)
- [MIT software license](https://github.com/luiscnoguera/Mersenne66/blob/main/LICENSE)

The 35% runtime figure is an engineering target, not a guaranteed upper bound. Independent mathematical review and computational reliability validation remain necessary.

**Discover once. Verify with one-third of the squarings. Preserve mathematical rigor.**

---
