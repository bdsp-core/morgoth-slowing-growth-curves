# The human ceiling — what MoE contains, and how to use it

Explored 2026-07-09. This dataset supplies the missing anchor identified as **V2** in
`docs/validation_plan.md`: what two neurophysiologists agree on **with each other**. Without it, "equal value
to a clinical neurophysiologist" is not merely unproven — it is unfalsifiable.

Box path (read via `rclone`, remote `box:`):
`Brandon - DeID/0_People/ChenXiSun/ChenXiSun/Morgoth1/Datasets/MoE`

**PHI/identity note.** MoE label columns are the raters' *usernames* (real people, incl. `bwestove`). Never
commit rater names. Anonymize to `R01…R18` in every derived artifact.

---

## 1. What is actually in it

### MoE — event-level, band-resolved

| item | value |
|---|---|
| structure | `labels/{r1,r2,r3}_csv_labels_20241028/moe_<n><category>.csv`; one CSV per category, **raters as columns**, events as rows |
| raters | **18** (round 2), 13 (round 3) |
| events | round 2: 1,000; round 3: 962 — **zero shared event ids** |
| categories | 57 in rounds 2–3 (45 in round 1), incl. **`focalslowing-{alpha,beta,delta,theta}`** and **`genslowing-{…}`**, plus stages (W/N1/N2/N3/REM), IEDs, artifacts, burst-suppression |
| cohort mix | of 1,000 round-2 events, **500 are BDSP** (`sub-S000…_task-rEEG`), 500 are `icare_*` (cardiac-arrest ICU) |
| BDSP linkage | 493 unique `bdsp_id`; **only 157 in `labels_unified`, 145 in `channel_stage_features`** |
| signals | `events_raw/*.mat`, `events/*.mat` (1,761 / 2,761 files) — the event snippets |

**Two important limits.** (i) Rater coverage is wildly unbalanced: votes per rater range **7 → 1,000**; only
13 of 18 covered ≥500 events. Restrict to well-covered raters. (ii) Rounds are **disjoint event batches**, not
repeat reads, so **MoE yields no within-rater test–retest.**

**Open question for ChenXi Sun:** what distinguishes rounds r1/r2/r3 (taxonomy grew 45→57), and were raters
blinded to each other between rounds?

---

## 2. The ceiling, measured (already computed)

### MoE — band-resolved slowing, round 2, 13 well-covered raters

| category | prevalence | pairwise Cohen κ (median) |
|---|---|---|
| focalslowing-delta | 0.117 | 0.352 |
| **focalslowing-theta** | 0.028 | **0.087** |
| genslowing-delta | 0.392 | 0.323 |
| genslowing-theta | 0.356 | 0.317 |

Experts barely agree on the **band** of slowing at all. This directly re-frames our band agreement of 0.74.

---

## 3. Plan

### Phase A — the graded target that may rescue the severity axis

The **consensus proportion** — what fraction of 18 experts saw slowing — is a *graded, human, quantitative*
target. It is not an adjective, it is a measurement of **conspicuity**.

Test: does our deviation z correlate with consensus proportion? If it does, we have a severity-like axis
validated against humans, recovering honestly what the report adjective failed to give us (V1's null).

**Say plainly what it is.** This measures *how conspicuous the slowing is*, not *how severe the pathology is*.
Those coincide often but not always. Pre-register the prediction and the interpretation **before** running it,
so this cannot become another post-hoc rescue of a null (see the standing risk in V4).

### Phase B — MoE: the band ceiling, and focal-vs-generalized

1. Anonymize raters → `R01…R18`; keep only the 13 with ≥500 events.
2. Report between-rater κ per band and per focal/generalized, with bootstrap CIs. This contextualizes our band
   agreement (0.74) against a ceiling that appears to be **κ ≈ 0.09–0.35**.
3. Features: 145 of the BDSP recordings are already in `channel_stage_features`; for the rest, compute from
   `events_raw/*.mat` (structure not yet inspected — check channels/fs/duration first).
4. Consider excluding the `icare_*` events (cardiac-arrest ICU) — a different population from our norms.

### Phase C — write-up

- New Results section **"The human ceiling for slowing"**.
- Rewrite every agreement claim as *"X against a ceiling of Y."*
- Revise the V1 severity null: it must now be read against expert band κ ≈ 0.09–0.35. Our failure to
  reproduce the adjective is at least partly a **ceiling effect**, not purely our defect — but this must be argued with the numbers, not asserted.
- `bwestove` is a rater in MoE. Disclose it, and exclude that rater from any analysis used to validate a
  system this author built.

---

## 4. Caveats to state up front

1. **MoE rater imbalance** (7–1,000 events) and **disjoint rounds**; no within-rater estimate available there.
2. **Consensus is not truth.** A majority of experts can be wrong together, and for sleep slowing we have
   argued they systematically are (V4a). Report agreement *with consensus*, never *accuracy*.
