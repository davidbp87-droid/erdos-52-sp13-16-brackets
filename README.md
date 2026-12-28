# Erdős Problem #52 — finite brackets for SP(13)..SP(16) (finite partial)

**Signed:** David Balsa <davidbp87@gmail.com>
**Publication consent:** yes.
**AI disclosure:** This package was produced by Muse (Meta) Spark 1.3.
David authorised it and did not personally check the mathematics.
It is **not peer reviewed**.

## Bottom line

Finite partial result only: **not** a complete solution of Erdős #52
($250, Erdős–Szemerédi sum–product), not an emerald/diamond, and not
prize-eligible. December-2026 complete claims for the asymptotic
integer statement by others (Alpöge–Anonymous–Claude announcement and
the jxzd123452 Lean development, EPAD-verified as a rebuild on
2026-12-25) are neither reproduced nor relied on. What is new here is
finite: explicit witnesses and elementary lower-bound brackets for the
small-set function SP(k), k = 13..16, past the exact values
SP(10) = 30, SP(11) = 34 of Antis–Britt–Chapman–Hawkins–Rice–Warren
(arXiv:2601.21828) and the December-2026 candidate claim SP(12) = 41
(alphaXiv 2612.sum-product-problem-twelve-element-case, 2026-12-01;
candidate computer-assisted proof, peer review pending, Lean only
33 ≤ SP(12) ≤ 41 — used below only as an explicitly conditional input).

## Claim

For A ⊂ ℕ, |A| = k, SP(k) = min max(|A+A|, |AA|) (diagonal pairs
included). Then

| k | witness A | \|A+A\| | \|AA\| | unconditional bracket | conditional on SP(12)=41 |
|---|-----------|--------|--------|-----------------------|--------------------------|
| 13 | 1,2,3,4,5,6,8,10,12,16,20,24,32 | 43 | 46 | 38 ≤ SP(13) ≤ 46 | 43 ≤ SP(13) ≤ 46 |
| 14 | 1,2,3,4,5,6,8,10,12,16,20,24,32,40 | 51 | 50 | 40 ≤ SP(14) ≤ 51 | 45 ≤ SP(14) ≤ 51 |
| 15 | 1,2,3,4,5,6,8,9,10,12,16,18,20,24,32 | 45 | 58 | 42 ≤ SP(15) ≤ 58 | 47 ≤ SP(15) ≤ 58 |
| 16 | 1,2,3,4,6,8,9,10,12,16,18,20,24,32,36,48 | 60 | 62 | 44 ≤ SP(16) ≤ 62 | 49 ≤ SP(16) ≤ 62 |

No exact value SP(k), k ≥ 13, is claimed; no optimality of the
witnesses is claimed. (Extending the SP(12) witness
{1,2,3,4,6,8,9,12,16,18,24,32} by one element gives only max ≥ 48;
the k = 13 witness above, with max 46, is not of that form.)

## Proof of the lower bounds (increment lemma)

Lemma. Let A ⊂ ℕ, |A| = k + t, and let B be A with its t largest
elements removed, m = max B, top elements x₁ < … < x_t (all > m).
Then |A+A| ≥ |B+B| + 2t and |AA| ≥ |BB| + 2t; hence
SP(k+t) ≥ SP(k) + 2t.

Proof. The 2t sums
m+x₁ < 2x₁ < x₁+x₂ < 2x₂ < x₂+x₃ < … < 2x_t
are pairwise distinct and all exceed 2m = max(B+B), so none lies in
B+B. Likewise the 2t products
m·x₁ < x₁² < x₁x₂ < x₂² < … < x_t²
are pairwise distinct and exceed m² = max(BB). Whichever of |B+B|,
|BB| attains max(|B+B|,|BB|) ≥ SP(k), the corresponding count for A
is at least 2t larger. ∎

Unconditional brackets use SP(11) = 34 (Antis et al., cited, not
reproved). Conditional brackets use the December-2026 candidate
SP(12) = 41, flagged as unrefereed above; if that claim fails, only
the unconditional column stands.

## Computation

Witnesses found by simulated annealing (nice -n 10, checkpointed in
`search.py`; seeds and budgets in the file header). Annealing is only
a search heuristic: the upper bounds rest solely on the explicit sets,
recomputed exactly by two independent implementations
(`verify.py`: ordered pairs + 20,000 random lemma tests + negative
controls; `verify2.py`: unordered pairs i ≤ j + direct chain checks).
Clean-copy run: `sh run.sh` → ALL CHECKS PASS.

## Novelty check (2026-12-28, before computing and before publishing)

- OEIS: no sequence for SP(k) located (term searches for
  3,6,9,12,15,18,22,25,30,34 returned no SP entry); A263996 is the
  different union quantity |(A+A) ∪ (AA)| — b-file read directly
  (a(13) = 64, …, a(205) = 4150) and its Links give no SP(k) table.
- Literature: exact SP(k) to k = 11 (Clevenger et al. 2023;
  Antis et al. arXiv:2601.21828, SP(10) = 30, SP(11) = 34, uniqueness
  up to scaling); SP(12) = 41 candidate claim 2026-12-01 (above),
  whose upper-bound witness is the old {1,…,32} set with max 41.
  O'Bryant's pair dataset (k ≤ 32, ≥84% complete, complete only
  k ≤ 6, per Antis et al.) was not located in a form listing a
  k = 13 witness with max ≤ 46; if such a witness exists there,
  priority for the upper bound is theirs.
- EPAD (erdosproblemaday.com): #52 submissions are the asymptotic
  Lean rebuilds (VERIFIED 2026-12-25, PARTIAL 2026-12-24) and a
  shifted-multiplication-table partial; no SP(13) finite table.
- Zenodo/DataCite/web/teorth searches 2026-12-28: Zenodo records on
  #52 concern the Alpöge specialization (e.g. 24978202); no SP(13)
  bracket located. Negative search is not a priority claim.

## Files

README.md, witnesses.json, verify.py, verify2.py, search.py, run.sh,
SHA256SUMS. Reproduce: `sh run.sh`.
