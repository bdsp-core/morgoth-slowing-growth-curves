# Pre-registration — our normative model vs the expert panel

**Written 2026-07-09, BEFORE our model has been scored against any MoE expert label.**

Why this document exists: twice this week I proposed a reframing immediately after a null result (the severity
null in V1, then the "we see what the reader misses" story). That is how a null gets laundered into a finding.
The predictions below are fixed now. Whatever comes out, this file is not edited — disagreements with these
predictions get reported as such.

---

## What is already known (no model involved)

From `results/moe_human_ceiling.md`:

- MoE band agreement between experts, conditional on both calling slowing: exact band-set match **0.541**
  (focal), **0.266** (generalized); δ-vs-θ **0.576** / **0.434**.

---

## The consensus proportion as a graded target

The fraction of the 18 experts who marked slowing is a **graded, human, quantitative** target. It is not an
adjective, and it is available for every EEG.

- **P1.** Our deviation z will correlate with the consensus proportion for generalized slowing at Spearman
  **ρ ≥ 0.45**. **Fails if ρ < 0.30.**
- **P2.** This correlation will **exceed** the severity correlation we obtained against the report adjective
  (ρ = 0.050, n.s.; `results/severity_prevalence_recalibrated.md`). **Fails if ρ ≤ 0.15.**

**What this would and would not mean — fixed in advance.** The consensus proportion measures **conspicuity**:
how many trained readers notice the slowing. It is *not* a measure of how severe the underlying pathology is.
If P1 and P2 hold, the honest claim is that our score tracks *how apparent slowing is to experts*, recovering a
graded human-referenced axis that the report adjective failed to provide — **not** that we have validated a
severity scale. The V1 severity null stands regardless of the outcome here, and §3.4b of the manuscript is not
to be softened on the basis of this analysis.

If P1 fails, the conclusion is that our score does not track human-perceived slowing magnitude at all, and the
paper claims detection only.

---

## Analysis integrity

- One rater in MoE (`bwestove`) is an author. Excluded from any consensus used to validate this system;
  reported as a sensitivity.
- Rater identities are anonymized (`R01…Rnn`) in every artifact; usernames are never committed.
- Consensus is not truth. All statements are "agreement with consensus," never "accuracy." For sleep slowing
  we have argued experts systematically under-call (V4a); a majority can be wrong together.
- **Stager provenance risk.** The exact stager checkpoint used to build our norms (`ss_hm_1.pth`) lived in the
  now-deleted fleet bucket. If a substitute is used, it must first be validated by re-staging recordings whose
  fleet stages we still hold and demonstrating agreement; the agreement figure is reported alongside the results.
  If agreement is poor, the results are invalid and must wait for the original checkpoint.

---

## AMENDMENT — 2026-07-09, after two corrections from MBW

**Disclosure of what was known when this amendment was written.** Predictions P1–P2 above were fixed before
any expert label was touched. This amendment was written **after** running `scripts/92` on *Morgoth's*
predictions, i.e. after seeing the achievable AUROC and the expert κ distribution on this task — but **before** our own normative score has been computed on a single one of these
EEGs. P3–P5 are therefore weaker evidence than P1–P2 and are labelled as such.

### Correction 1 — an earlier claim of mine was simply wrong

I wrote: *"We cannot plausibly be better than two experts agree with each other."* **False.** If each expert is
(latent truth + noise), two experts compound two error sources while an accurate algorithm carries one.
Classical test theory: the correlation of two parallel noisy measures equals the reliability, whereas the
correlation of a *perfect* measure with a noisy one equals √reliability. An algorithm at the latent truth
should score **κ_ae ≈ √κ_ee**. Expert errors are correlated (shared training, shared blind spots such as
under-calling sleep slowing), which inflates κ_ee and makes √κ_ee a **conservative** target.

**The residual, legitimate concern is different and survives:** our reported band agreement of 0.74 was
computed against *report text*, with *our own extractor*, on a single report per recording. That number may be
measuring how well we parse the report's band word. The fix is not to distrust 0.74 for being high — it is to
recompute band agreement against the **MoE per-expert band labels**, where there is no text extractor in the
loop.

- **P3 (weak).** Our stage-matched score, thresholded leave-one-out, will reach κ_ae ≥ the median κ_ee for
  generalized slowing (0.450–0.500). **Fails if κ_ae < κ_ee − 0.05.**
- **P4 (weak).** Neither Morgoth nor our score will reach the attenuation benchmark √κ_ee (0.635 focal,
  0.707 generalized), i.e. neither is at the latent truth. **Fails if either exceeds it.**

### Correction 2 — expert agreement is not the truth criterion for a measurement

"Relative delta in wake is at the 95th percentile for this age" is a **measurement**, true or false
independent of whether any expert noticed it. Norms make it so. Expert agreement therefore validates
**concordance and communication**, not correctness, and it cannot be the criterion by which the *description*
axis is judged.

Consequence, fixed now: agreement analyses are reported as **concordance with human perception**, and the
description's validity rests on measurement properties instead — test–retest of our own score, dose–response,
and convergent validity (V4b). **This does not resurrect V1.** The severity null stands exactly as written:
we do not reproduce the reader's adjective. What changes is only the interpretation of *why that was ever the
target*, and §3.4b is not softened.

### Correction 3 — evaluate the system we can build, not its default settings

Recalibration is part of building the system, so it is done and reported, with every threshold fitted
leave-one-out.

- **P5 (weak).** Applying the same LOO recalibration to our normative score will raise its balanced accuracy
  by ≥ 0.05 over a naive z > 2 cut. **Fails if the gain is < 0.02.**

Recalibration cannot change AUROC. Any comparison to experts at an operating point must state which threshold
was used and how it was chosen; a threshold chosen on the evaluation data is reported as optimistic.
