# Proposed integration, for maintainers' review

The experimental benchmark directly calls `gwsetup`, `binarytogw`, `gwsetaddin(-2)`, `gwsquare2`, and `gwtobinary`. It is a stand-alone program rather than a patch to Prime95. The downloaded, pinned 30.19b21 package is used as supplied; only its compilation flags and the independent adapter are changed.

## Export during ordinary LL

Use mathematical indexing s_0=4 and s_(k+1)=s_k^2-2 modulo N. At k=p-j, export a canonical **full** residue, preserving p and j. Continue LL to p-2 and only publish the candidate as a validated certificate if final LL is zero. In the previously reviewed public Prime95 source, the LL counter begins at 2, so the suggested export boundary is counter=p-j+2; confirm this in the target version and account for the placement of the increment. Export only after the normal error checks. Normalize FFT state before conversion; reverse any random cyclic residue shift (if stored x=2^u*s modulo N, rotate x right by u bits within p bits). A 64-bit residue is insufficient. Resuming past the boundary requires an already saved certificate or reconstruction; do not claim it was exported if it was not.

## Independent verification

Parse the complete residue and strict parameters. Verify j=floor(p/3)+1, odd p>=5 and 0<=c<N. Run j-2 steps with the target engine, preserving its complete arithmetic and fault-detection policy, and check canonical full zero. Do not require the verifier to retrace the producer's prefix. Reject malformed data, noncanonical residues, wrong parameters and nonzero final values. Invalid certificates alone do not prove compositeness.

## Before production adoption

- Independently review the exact theorem and classical antecedents.
- Repeat on several primes and composites, independent hardware and engines; include faulty or truncated certificate tests and numerical fault injection.
- Retain production roundoff, sum checks, restart/recovery, checkpoint policies and diversify arithmetic paths. A common library and same zero result are not a substitute for independent fault resistance.
- Design a separate result/work type and data format only with maintainer approval. Existing CERT and .proof formats are PRP execution certification; no PrimeNet upload is implemented here.

References: https://github.com/gwoltman/prime95 (source); https://www.mersenne.org/various/math.php (LL and PRP); https://www.mersenne.org/worktypes/ (work types).
