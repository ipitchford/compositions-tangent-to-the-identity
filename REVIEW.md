# Review summary

This paper was reviewed internally with AI assistance. It has not been peer reviewed. This file records the substantive objections and how each was resolved.

## Process

1. A five-role review of the source draft: editor, methodology, domain, cross-disciplinary perspective and devil's advocate.
2. Line-by-line rederivation by the lead editor, with independent exact computations (`code/checks.py`).
3. Two adversarial proof audits by a second AI system. The first covered the rank theorem and the Polydegree Ideal Conjecture. The second covered the period-two theorem and the double-pole results. Each audit had its own prompt and asked only whether each step was correct.
4. An independent adversarial audit of every proof in the rewritten manuscript.

No reviewer or audit found an error in a headline theorem. The rewritten paper has no open correctness issue.

## Objections and resolutions

| Objection | Resolution |
|---|---|
| The source draft led with the Polydegree Ideal Conjecture, although a November 2026 preprint by liqsweep had already proved Furter's rigidity conjecture, the finite flat degree, generic reducedness, the length-two closure description and the Strong Factorial Conjecture for X_1...X_m(sum mu_i X_i). | The introduction and Section 10 state exactly what liqsweep proved. The new contribution is stated as transversality on special fibres and what follows from it: the second clause of the conjecture, reduced special fibres, exact counts, and the Laurent results. |
| Novelty relative to Epstein's quadratic-differential transversality method was asserted, not shown. | The method is credited to Thurston, Epstein, Buff-Epstein and Banerjee-Buff-Canela-Epstein. The paper claims only the adaptation to factor parameters. It states that it has not determined whether a general deformation theorem implies the rank theorem. |
| The weighted counting lemma was stated only for degrees 1, ..., N, but was used with other degrees. | It is restated and proved for arbitrary positive weights and degrees (Lemma 9). |
| The annihilator step in the Hilbert-series theorem was under-argued. | A new two-sided proof is given (Theorem 22). A determinant gives the upper bound on the weight, and Gorenstein duality in R/(Y) gives the lower bound. |
| The labelled double-pole count used an unstated local-length fact. | The fact is stated with its source (Valabrega-Valla). The initial forms are proved to have only the trivial common zero, by power sums and a Vandermonde determinant. |
| Rotation descents with poles, and several general families (exponential factors, signed and logarithmic windows, general resonant iterates), were compressed. | These general families are removed and are not claimed. The rotation corollary for polynomial factors is proved in full (Corollary 11). |
| The outer-annulus area argument did not cover rational maps, which the period-two map needs. | It is replaced by one mass-deficit lemma valid for rational maps (Lemma 4). The deficit comes from a single inverse branch, because a grouped sum of branches can cancel. |
| The push-forward lemma, with exponents of both signs: at sigma = 0 the point at infinity can be critical, so holomorphy there was not enough. | Repaired. The numerator then has degree exactly m - b, so the differential vanishes to order b - 1 at infinity (Lemma 3). The applications in the paper (sigma > 0 for polynomials, sigma < 0 for the period-two map) never meet this case. |
| The trace may have a simple pole at infinity; "no poles except at 0" would be too strong. | Lemma 3 states this precisely: S(w) = O(w^-3) as w tends to infinity. |
| Credit for the circular-permutation picture. | Credited to Erman-Smith-Varilly-Alvarado, Section 3, after Postnikov and Lam-Postnikov. |
| Claim regarding the basis question of ESV Section 4.2. | Withdrawn. The paper states that it does not give an explicit basis. |
| Missing context and references. | Added: Duistermaat-van der Kallen, Buff-Epstein, Lam-Postnikov, Reiner-Stanton-White (cyclic sieving), and the earlier Evidence Press releases, each with what is new relative to it. Added a claims table, a notation table, a plain-language introduction and a plain-English summary. |
| Minor: the residue of zf'/f at a slot; "total degree i" should be "at most i"; reducedness in the simple-pole remark; a crude bound; an unsupported remark about the chart x_1 = 1. | All corrected. |
| Sturmfels endpoint. | Checked against the web draft. The literal printed endpoint fails at n = 2 (exact example, Remark 20). The worked example in the draft uses the indexing of Erman-Smith-Varilly-Alvarado. |

## Remaining limits

The paper does not treat the Erman-Smith-Varilly-Alvarado conjecture when both pole orders are at least three, closures of longer polydegrees, or an explicit permutation-indexed basis. The paper is not formalised in a proof assistant.
