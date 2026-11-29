# Abbreviated deterministic Mersenne primality certificates
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24663526.svg)](https://doi.org/10.5281/zenodo.24663526)
**Luis Noguera — research release 0.1.0 (2026-11-29)**  
Preprint and offline experimental software; not an official GIMPS work type. AI-assisted derivation, drafting and programming; author review and independent scientific review pending.

For odd `p >= 5`, let `N = 2^p - 1`, `j = floor(p/3)+1` and `T(x) = x*x-2 mod N`. A canonical residue `c` with `T^(j-2)(c)=0` is sufficient to prove `N` prime in exact arithmetic. See [the proof](docs/paper.pdf). Its provenance from seed 4 need not be trusted.

## Reported matched gwnum experiment

Known prime M756839, official Prime95 30.19b21 source, two threads, FFT length 40960. User-run Colab results (one pair, arithmetic loops only):

| Operation | Squarings | Seconds | Final residue |
|---|---:|---:|---|
| Full Lucas–Lehmer | 756837 | 200.574942596 | 0 |
| Certificate verification | 252278 | 65.651957553 | 0 |
| Candidate construction | 504559 | 134.476570979 | nonzero candidate |

**3.055125x observed verification speedup; 67.268116% observed time reduction; 66.666799% exact squaring reduction.** Construction plus verification costs the same number of squares as ordinary LL. The timings do not establish a faster first primality test. The CPU model, complete environment and independent repetitions were not recorded. The two full FFT runs share an arithmetic implementation; they are not independent exact verification. A previous separate GMP Colab run reported the same primality conclusion using the supplied certificate. No new prime is claimed.

## Quick start

From the repository root (Python 3):

```sh
python src/reference.py --selftest
python -m pip install gmpy2
python src/reference.py data/certificado_M756839.json
```

The second reference command is a full exact verification and may take minutes or longer. A failed arbitrary certificate is not proof of compositeness.

### Official gwnum benchmark (Linux x86-64)

```sh
sudo apt-get update
sudo apt-get install -y build-essential libgmp-dev libsqlite3-dev libhwloc-dev libqd-dev unzip wget
python src/build_gwnum.py
python src/benchmark.py --p 3217 --full
python src/benchmark.py --p 756839 --full --threads 2 --repetitions 3
```

The build script pins the official source SHA-256, obtains upstream's precompiled assembly archive and compiles the C/C++ components. If the download fails, obtain the exact archive from https://www.mersenne.org/download/ and pass `--archive /path/to/p95v3019b21.source.zip`. The benchmark alternates the order of repetitions, compares full residues on a 300-step exact control, reports loop and wall time, and checks that both complete computations finish at zero with the same FFT length. Without `--full` it stops after preliminary controls. The reference code and the packaged benchmark are not the exact saved source bytes of the original Colab session: the latter is reconstructed from the successful cell and has additional validation and reporting. The reconstructed build has not been rerun against gwnum in the packaging environment.

For Colab, upload `colab/Mersenne_gwnum.ipynb` and run the single code cell. It embeds the original exact certificate and the research sources; edit `P`, `FULL`, `THREADS`, and `REPETITIONS` at the top. It downloads upstream separately and does not communicate with PrimeNet.

## Contents

- `docs/paper.pdf`, `paper.tex`: English research note, proof, experimental interpretation and references.
- `docs/earlier_spanish_manuscript.*`: earlier work, retained as historical supplementary material (not the current benchmark report).
- `src/reference.py`: exact verifier, optional gmpy2 acceleration.
- `src/bench_gwnum.c`, `build_gwnum.py`, `benchmark.py`: offline reproducibility harness.
- `data/`: unchanged user-supplied certificate and reported measurement JSON, provenance note.
- `tests/`: local exact self-test output, additional regression checks.
- `publication/`: ready-to-copy forum post and GitHub publication checklist.
- `SHA256SUMS`: hashes of release files (excluding the manifest itself).

## Scope and request for review

The cubic argument is related to classical N+1 primality criteria and divisors in residue classes (Brillhart–Lehmer–Selfridge, 1975; Lenstra, 1984). Historical priority has not been established. GIMPS PRP execution proofs serve a different purpose and are already very fast to check. This proposal concerns deterministic primality confirmations, not replacing PRP proofs or claiming a 67% reduction in the overall GIMPS workload. Floating-point roundoff checks and exact spot comparisons are not complete fault-detection guarantees. Production use needs independent verification, maintainer review, and the full error/recovery policies of Prime95. No server submission is supported.

## Licensing and attribution

Only original project files are provided. No Prime95, gwnum, GMP or SQLite source/binary is redistributed here. Upstream terms apply to downloaded software: https://www.mersenne.org/legal/ and https://github.com/gwoltman/prime95. The author should explicitly select a license before public release (see `publication/PUBLISH.md`). Until then, this review package does not grant a new open-source license.
