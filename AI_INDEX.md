# AI_INDEX

Version 0.1.1-candidate. DOI [10.5281/zenodo.25097947](https://doi.org/10.5281/zenodo.25097947) (all versions 10.5281/zenodo.25091667). Files: [manuscript.pdf](manuscript.pdf) ([source](manuscript.tex)), [code/checks.py](code/checks.py) with recorded output [code/expected_output.txt](code/expected_output.txt), [VERIFICATION.md](VERIFICATION.md), [REVIEW.md](REVIEW.md), [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [RESEARCH_GATES.json](RESEARCH_GATES.json), [LICENSE.md](LICENSE.md), [SHA256SUMS](SHA256SUMS).

Correction (0.1.1-candidate, 11 December 2026): [VERIFICATION.md](VERIFICATION.md) and the archive metadata now count 25 pairs (d,e) with d+e <= 9, e <= 5 and 34 pairs in all, every one with d >= 2; 0.1.0-candidate said 30 and 39, wrongly including d = 1. No claim, proof, code or recorded output changed ([README.md](README.md), "Correction"). 0.1.0-candidate (DOI 10.5281/zenodo.25091668) is archived unchanged.

Machine-oriented summary. Numbers refer to the compiled `manuscript.pdf` (from `manuscript.aux`).

- title: Independent coefficient conditions for compositions tangent to the identity
- subtitle: The Polydegree Ideal Conjecture and the double-pole case of a Laurent constant-term conjecture
- author: Anonymous
- date: 2026-12-11
- licence: text CC0-1.0; code MIT
- status: AI-assisted; internally checked; not peer reviewed; not formalised (no proof assistant)
- fields: complex dynamics (quadratic differentials); commutative algebra; plane polynomial automorphisms; constant terms of Laurent polynomials

## Claims

| id | statement (short) | where | status |
|---|---|---|---|
| rank | non-identity composite of reduced stages z*prod(1+x_j z)^{t_j}, t_j nonzero integers: vanishing rows c_1..c_{r-1} have independent differentials in the slots; r <= total number of slots | Theorem 6, Lemmas 2-4 | proved |
| poly | same for polynomial factors, in coefficients and in distinct roots; contact bound r <= sum of numbers of distinct nonzero roots; Furter rigidity R(m,n) | Corollary 7 | proved (rigidity first proved by liqsweep) |
| count | coefficient map finite free of rank N!/prod m_i!; special fibre N!/prod m_i! simple points; prefix ideals radical, prime in codimension >= 2; labelled multiplicity version N! | Lemma 9, Theorem 10 | proved |
| rot | rotation action on the fibre is isomorphic to rotation of words | Corollary 11 | proved |
| pic | PIC(d,e) of Lewis-Perry-Straub, both clauses, all d>=2, e>=1; a_{d,e}, g_{d+e-1,e}, x_e nonzero at every nonzero point of V(I_{e-1}); binom(d+e-1,e) simple points | Theorem 12 | proved |
| root | LPS Theorem 5 conclusion unconditional: K_{d+e} in closure of <K_d,H_1,K_{e+1}> | Corollary 13 | proved (from Theorem 12 and LPS Theorem 5) |
| mom | factorial moments of (X_1..X_m)^a sum mu_i X_i: gap l (distinct nonzero mu), sharp; M!/(d-1)! points | Theorem 14, Corollary 15 | proved |
| period | rank theorem for the second iterate of -z/A(z) | Theorem 16 | proved |
| double | ESV Conjecture 1 for pole order 2 at either end; 2^(D-1)-D reduced solutions | Theorem 18 (with Lemma 17) | proved |
| lbl | labelled count N!(2^(N-1)-s) | Theorem 21 | proved |
| hil | filtered Hilbert series prod_{i<D}(1+T^i) - T^{(D-1)(D-2)/2}(1+...+T^{D-1}); rotation fixed points; isomorphism with circular orders with two circular ascents | Theorem 22 | proved |
| endpoint | literal printed endpoint of Sturmfels Problem 2.11 fails for n=2 | Remark 20 | computed exactly |

## Not claimed

ESV Conjecture 1 with both pole orders >= 3; full Strong Factorial Conjecture; closures of longer polydegrees; an explicit permutation-indexed basis (ESV 4.2, first question); noninteger exponents; positive characteristic (the contact bound fails there).

## Checks

`code/checks.py` (output `code/expected_output.txt`): exact Groebner computations over Q for finite instances of every counting claim; see `VERIFICATION.md`.

## Related Evidence Press releases

10.5281/zenodo.21864574, 10.5281/zenodo.21909085, 10.5281/zenodo.22072044, 10.5281/zenodo.22100350, 10.5281/zenodo.22727740, 10.5281/zenodo.21939362, 10.5281/zenodo.21855302. Each remains correct as published; Section 10 of the paper states what the present results add.
