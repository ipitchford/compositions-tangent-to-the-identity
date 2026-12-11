# Independent coefficient conditions for compositions tangent to the identity

Author: Anonymous. Dated 11 December 2026. Text CC0-1.0; code MIT (see `LICENSE.md`).
AI-assisted; internally checked; not peer reviewed; not formalised.

Version 0.1.1-candidate. DOI [10.5281/zenodo.25097947](https://doi.org/10.5281/zenodo.25097947) (all versions: [10.5281/zenodo.25091667](https://doi.org/10.5281/zenodo.25091667)). Repository: https://github.com/ipitchford/compositions-tangent-to-the-identity.

## Correction (version 0.1.1-candidate, 11 December 2026)

Version 0.1.0-candidate ([10.5281/zenodo.25091668](https://doi.org/10.5281/zenodo.25091668), tag `v0.1.0-candidate`, archived unchanged) miscounted the pairs (d,e) checked for the Polydegree Ideal Conjecture: three rows of the table in `VERIFICATION.md` said 30 pairs with d+e <= 9 and e <= 5, and 39 pairs in all, and `CITATION.cff`, `.zenodo.json` and the Zenodo description said 39 pairs. Those counts included the pairs with d = 1, which the conjecture does not cover: PIC(d,e) is stated and proved (Theorem 12) for d >= 2, and `code/checks.py` checks only pairs with d >= 2. The correct counts are 25 pairs with d+e <= 9 and e <= 5, and 34 pairs in all with the nine larger pairs; `code/expected_output.txt` has exactly 34 `PIC` lines, 25 of them with d+e <= 9 and e <= 5. Version 0.1.1-candidate corrects those counts. The mathematics of the paper, the code, the recorded output and the conclusions are unchanged; the manuscript differs from the earlier version only in its DOI line.

## What this release contains

One research paper, `manuscript.pdf` (LaTeX source `manuscript.tex`, figure `figures/figure1.pdf`).

Compose polynomials that fix 0 with derivative 1 and expand the composite as z + c_1 z^2 + c_2 z^3 + .... The paper proves that, away from the all-identity tuple, every vanishing initial block c_1, ..., c_k has linearly independent differentials in the factor coefficients, and even in the distinct roots of the factors with multiplicities fixed. Consequences proved in the paper:

- exact counts of reduced special fibres (N!/prod m_i! points; N! with prescribed root multiplicities) and the rotation action on them;
- both clauses of the Polydegree Ideal Conjecture PIC(d,e) of Lewis, Perry and Straub for every d >= 2, e >= 1, with binom(d+e-1, e) simple points, and an unconditional form of their Theorem 5 on closures of root-subgroup groups;
- gap, sharpness and counting theorems for factorial moments of (X_1...X_m)^a (mu_1 X_1 + ... + mu_m X_m);
- Conjecture 1 of Erman, Smith and Varilly-Alvarado for Laurent polynomials with a pole of order two at either end, the count 2^(D-1) - D of reduced solutions, a labelled count, and the filtered Hilbert series and rotation action of the solution set.

Table 1 of the paper lists every claim, where it is proved and how it was checked. The section "Scope, limits and checks" states what is not claimed.

## Files

| Path | Content |
|---|---|
| `manuscript.pdf`, `manuscript.tex` | the paper |
| `figures/figure1.pdf` | Figure 2 of the paper (the 26 solutions for D = 6) |
| `code/checks.py` | independent finite exact checks (SymPy + Singular over Q) |
| `code/expected_output.txt` | output of `checks.py` recorded for this release |
| `code/figure.py` | regenerates the figure |
| `VERIFICATION.md` | what was checked, how, and with which tools |
| `REVIEW.md` | summary of the internal review and how each objection was resolved |
| `AI_INDEX.md` | machine-oriented summary of claims and anchors |
| `LICENSE.md`, `SHA256SUMS` | licences and file hashes |
| `CITATION.cff`, `.zenodo.json` | citation and archive metadata |
| `RESEARCH_GATES.json` | dated prior-work searches, sources read and open limitations |
| `REPLAY_RECEIPT.md`, `ENVIRONMENT.txt` | release replay and environment |
| `.github/workflows/verify.yml` | CI: digests and the `--quick` checks |

## Reproducing the checks

Requirements: Python 3 with SymPy, Singular 4.x on `PATH` (or `SINGULAR=/path/to/Singular`).

    python3 -B code/checks.py            # full run, about 16 minutes on one core, under 0.5 GB
    python3 -B code/checks.py --quick    # subset, about 1 minute
    python3 -B code/figure.py out.pdf    # figure; needs matplotlib and mpmath

The full run should reproduce `code/expected_output.txt` line for line. It also prints a final line `elapsed ... s` with the wall time; that line is not recorded in `expected_output.txt`, so leave it out of the comparison:

    cd code && python3 -B checks.py > full.txt && grep -v '^elapsed ' full.txt | diff - expected_output.txt

Every line printed by `--quick`, apart from its own `elapsed` line, is one of the lines of `expected_output.txt`.

The checks test finite instances only; no proof in the paper depends on them.
