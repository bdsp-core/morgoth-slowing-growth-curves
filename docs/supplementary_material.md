# Supplementary Material

**Lifespan and sleep-stage-resolved normative EEG background, deviation-from-normal detection and automated reporting of slowing**

Supplementary methods, robustness analyses and negative results supporting the main text. Section numbers (S1, S2,...) are cited from the main text at the point each is summarised. Every number here is produced by the same scripts as the main text and is covered by the same reproducibility certificate (`scripts/certify_reproducibility.py`).

### Supplementary

*Supplementary figures:*

- **Figure S1 --- Pipeline architecture.** One deviation-from-normal field as the shared substrate for detection (two report-trained heads) and claims-governed description, with held-out validation under each.
- **Figure S2 --- Held-out centile calibration of the normative curves.** Observed versus nominal centile for
data never used to fit the curves, faceted by sleep stage (rows) and feature (columns); the dashed diagonal is
perfect calibration and bands are patient-clustered bootstrap 95% CIs. Blue: 7,216 held-out clean-normal
recordings (6,779 patients), the complement of the seeded sample the norms are fitted on. Purple: the 53
SAI-100 recordings with no expert-majority slowing, an institutionally external reference.
- **Figure S3 --- Scalp topography of the theta/alpha ratio (TAR) by age × sleep stage**. The TAR companion to Figure 1b, confirming that the regional development pattern is not specific to relative delta.
- **Figure S4 --- Stage-resolved curve bank** (rel_delta / TAR / DAR, whole-head).
- **Figure S5 --- Per-segment deviation field**, calibrated & discriminative.
- **Figure S6 --- van Putten indices vs LENS vs Morgoth on the SAI-100 panel** (ROC per axis, expert-majority labels). Focal: LENS 0.930 vs the best hand-crafted index 0.834 (+0.097) and Morgoth 0.976. Generalized: LENS 0.908 vs 0.895 (+0.014) and Morgoth 0.951.
- **Figure S7 --- Description panels D1/D3/D4/D6** (type/amount, anterior--posterior, persistence, generated-word concordance).
- **Figure S8 --- Severity is a null result**.
- **Figure S9 --- Mild example recordings: EEG segments with the automated report vs the clinical report.** The mildest focal and generalized examples, in the same format as Figures 3 and 4, which carry two panels each so that each prints at full size.

*Supplementary tables:*

- **Table S1 --- van Putten qEEG full-family benchmark** (every index × raw/age-conditioned arms on the report cohort). Isolates the age-conditioning dissociation, slowing ratios improve, asymmetry indices do not (§3.5).
- **Table S2 --- Human ceiling on SAI-100** (Fleiss κ, average-reader balanced accuracy, conspicuity ρ).
- **Table S3 --- Band calibration.** The band is read from absolute delta/theta power dominance (mean log(δ/θ), which separates the reports\' delta-from-theta at AUROC 0.74 vs 0.68 for the deviation axis); delta/theta/mixed agreement is at the expert-vs-expert floor (κ≈0.10), marginal-matched to the report distribution.

## Supplementary Methods and Results

Methodological detail, robustness analyses and negative results supporting the main text. Every number here is produced by the same scripts and is covered by the reproducibility certificate.

### S1. Normative curve fitting (GAMLSS) in detail

Each feature × region × sleep stage is fitted separately, so a \"cell\" is one such triple and there are 11 × 5 × 6 = 330 of them. **The unit of observation is the individual 15-second segment**, and the design matrix carries a single continuous covariate (log-transformed age) with no other fixed effects and no patient random effect. Because a 12-hour overnight recording contributes far more segments than a 20-minute routine study, every segment is weighted by 1/(the number of segments that recording contributes to that cell), so **each recording carries equal total weight** regardless of length; the weights enter the GAMLSS fit directly rather than being approximated by subsampling, which would discard the long overnight recordings that carry most of the deep-sleep data. For each cell we estimate normal-population percentile \"growth curves\" as a continuous function of age using GAMLSS, the method behind clinical growth charts (Cole and Green, 1992; Rigby and Stasinopoulos, 2005). Age is entered as `log10(age + 1/12)`, expanding infancy where maturation is fastest. Two families are used according to the feature\'s support: positive features (relative powers, ratios) are fit with a Box--Cox-t (BCT) distribution with penalized-spline median, dispersion and age-varying skewness (`mu`, `sigma`, `nu` each smooth in log-age), which removes an infant-age median bias that a constant-skewness fit produces. The BCT's fourth parameter, the **tail/kurtosis parameter `tau`** (the degrees of freedom of the underlying t), is also fitted per cell and is used in scoring: a value is mapped to its centile through the t CDF at that cell's `tau`, so heavy-tailed cells do not manufacture extreme z-scores. Real-line log features real-line log features (log_delta, log_theta, log_TAR, which take negative values in 15--37% of segments) are fit with a support-aware robust median-in-log-age model on the real line. The Python BCT z-scores are validated exact against R `gamlss` `centiles.pred`. Each curve is checked against a model-free rolling median in a sliding, age-widening window, and both are plotted together in Figure 1a so the reader can see the agreement rather than take it on trust. Agreement is quantified as the median |fitted − rolling| within an age band, scaled by that cell's own interquartile width. An initial fit was too stiff through the infant peak of the ratio features — the sharpest part of the whole lifespan — where the median discrepancy reached 1.37 IQR (DAR in REM) and 0.97 IQR (DAR in wake). Increasing the median spline's degrees of freedom to 20 reduces these to 0.53 and 0.24 IQR while leaving the data-dense adult range untouched (≤ 0.04 IQR in every feature × stage cell at either setting), and is the fit shown. The residual infant discrepancy in the ratio features should not be over-read: bootstrapping the model-free comparator over recordings gives it a 95% interval about 1.2 IQR wide below one year for DAR (n \~200--250 infant recordings, strongly skewed), inside which the fitted median falls at roughly half of grid points; for relative delta, where the comparator is tight (0.43 IQR), the fitted median lies inside it at every grid point.

**Display versus scoring parameterisation.** Two points guard against over-reading Figure 1. The displayed curves are fitted on the raw feature, in the units a reader can interpret; the scoring norms are fitted on the log-transformed feature, a different parameterisation whose skewness the log transform already absorbs. The scoring norms are therefore validated on their own terms rather than by eye: on held-out clean-normal recordings the median wake deviation sits near zero at every age, including infancy (under 1 year: log DAR +0.20, log TAR +0.32, relative delta −0.18 SD; adults: +0.11, +0.19, +0.07), and their centiles are calibrated against held-out data in **Figure S2** (**S19**).

### S2. Band calibration and artifact rejection

**Calibration.** The delta band is defined as **1--4 Hz** rather than the 0.5--4 Hz used by some pipelines, because the 0.5--1 Hz octave in a scalp recording is dominated by sweat, respiration and electrode drift rather than by cerebral delta. Excluding it puts normal whole-head relative delta at \~0.34 of total power, which matches the proportion expected in a healthy adult record; with the 0.5 Hz edge the same recordings read substantially higher, and the excess is artefactual. Because all deviation scoring is z relative to each feature\'s own age/stage normal curve, the scoring, discrimination, and generated descriptions are scale-invariant.

**Artifact rejection.** A per-segment filter marks a 15-second bipolar segment unusable on three explicit criteria (`src/morgoth_slowing/features/artifact.py`). **Flat/disconnected**: median channel peak-to-peak < 1 µV or median channel standard deviation < 0.5 µV, or more than half of channels meeting either test. **High-amplitude**, any channel with peak-to-peak > 500 µV (electrode pop or movement). **EMG-dominated**: the fraction of 1--45 Hz multitaper power lying above 20 Hz, taken as the median across channels, exceeds 0.55. Segments are flagged rather than deleted, and the usable-segment fraction is carried into scoring so low-yield recordings are visible. Burst suppression and electrode disconnection are deliberately out of scope here and handled by a separate detector upstream, since this pipeline measures slowing, not suppression.

### S3. Detector fitting, splits and hyperparameters

*Fitting and hyperparameters.* Recordings are divided by a **patient-level split, stratified on (class, age band)**, where class is {control, focal-only, gen-only, both, other}, so no patient appears in both train and test. **No cross-validation or grid search was run**: the regularisation strength and class weighting were fixed a priori, k was set on the development data, and the model was then fitted once on the training split. Critically, nothing (neither a coefficient nor a threshold) was tuned on SAI-100, which is what makes the external comparison below fair. The model is trained on clinical report labels and tested (external validation) unchanged on an independent, multi-site evaluation set of 100 EEGs annotated by many experts and drawn entirely from hospitals *outside* the training health system: **SAI-100** (the 100-recording holdout set of the SCORE-AI validation study (Tveit et al., 2023), routine EEGs from Haukeland University Hospital (Norway), the Danish Epilepsy Centre (Denmark), and Mayo Clinic (USA), each read by 11 of a 14-expert pool, and with SCORE-AI's own automated predictions available). It is held out entirely from fitting (no patient overlap with the report-trained cohort), at institutions distinct from the training data.

### S4. Top-k recording aggregation

*From segment to recording.* The model's native output is a score for a lone 15-second clip. A recording's score is the **mean of its top-20 segment scores**. The top-k form follows from the label semantics: a report names slowing if it occurs anywhere, so a recording is positive when its *most abnormal* stretch is abnormal, and averaging over all segments would dilute a genuine intermittent finding with normal ones. k = 20 (300 seconds) was chosen on the internal report-test split and on a feasibility bound, never on the external set. On the report-test split detection improves with k on both axes, monotonically for focal and up to k \~ 20 for generalized, which then plateaus (0.701 at k = 20, 0.700 at k = 30, 0.705 at k = 50); each recording contributes at most 80 sampled segments, so beyond about k = 30 the top-k mean degenerates into the plain mean for most recordings; k = 20 leaves ≥90% of recordings with at least k segments and takes most of the available gain.

### S5. Model class and regularisation

*Model class.* LENS is deliberately simple: an **L2-regularised logistic regression** on standardised deviation features (scikit-learn `LogisticRegression`, C = 0.3, `class_weight='balanced'`), fitted at the level of the individual 15-second segment. There is no neural network in the interpretable pipeline; the foundation model appears only as the separate reference detector of §2.7b. Two independent heads are fitted, differing only in which features they see: the **generalized** head takes the six whole-head *amount* deviations (log delta, log theta, relative delta, log DAR, log TAR, relative alpha) plus age; the **focal** head takes, for each of three focal indicators (log delta, relative delta, log TAR), its peak-region z, its focality (peak − median region) and its asymmetry z, plus age.

**The two axes need different read-outs.** Amount of slowing does not separate focal from generalized (both raise it), so the focal head localizes (using peak-region z, focality (peak − median region), asymmetry z, spatial stability, aggregated over the recording); the generalized head pools a diffuse whole-head amount score across segments. Stage-matching unlocks the sleep stages (z-scoring each segment against its own stage's norm keeps only abnormal-for-its-stage slowing).

### S6. The van Putten index family

**2.7c The van Putten benchmark.** We recomputed the van Putten family of indices: the Brain Symmetry Index and its revised pairwise form (r-sBSI), the diffuse-slowing index Q_SLOWING, the anterior--posterior gradient Q_APG, homologous-pair asymmetry Q_ASYM, and the slowing ratios DAR (delta/alpha) and DTABR = (δ+θ)/(α+β), plus the 95% spectral-edge frequency SEF95. Each is evaluated as published and age-conditioned against our normative curves; the clean-panel head-to-head (**Figure S6**) then pits the best index per axis against LENS and Morgoth.

### S7. A worked generated paragraph

> For a lateralised, confident focus the paragraph names the derivation carrying the slowing --- one level finer than the lobe (electrode-level, \~40% of focal recordings) --- localised from left--right delta asymmetry, which cancels the symmetric frontal/eye-movement delta gradient that makes raw power a frontopolar attractor; reports carry no electrode field, so this is an output-granularity gain for automated reporting rather than a scored claim (clause 4e). The discretely checkable components are concordant with the report above the 33% chance rate on side (56%) and region (46%). The band (δ/θ/mixed) call is read off absolute delta/theta power dominance (the whole-head mean of log(δ/θ), not the deviation z), as a clinician who writes \"delta slowing\" generally means delta power dominates the trace, whereas the per-band age/stage z does not track that (normal delta variance is large, so a large delta in a young brain sits at a modest z while a smaller theta excess can win the deviation axis even as delta plainly dominates).
>
The delta-versus-theta call is deliberately calibrated rather than asserted; **S8** below gives the separation achieved and the threshold rule.

### S8. Band (delta vs theta) calibration

> On held-out reports the raw ratio separates delta-from-theta at AUROC 0.74, versus 0.68 for the deviation axis (z_theta − z_delta). Even so the call is deliberately calibrated to the report *distribution* rather than tuned for accuracy: the report band is \~64% \"mixed\", a reader hedge that sits between the two pure bands and is only weakly separable from either, so maximising 3-way accuracy collapses to \"always mixed\". Marginal-matching (default \"mixed\"; a pure delta/theta call only when log(δ/θ) clears a threshold set to the report\'s own rates) reproduces the report distribution and reaches 53% concordance at Cohen κ ≈ 0.10, the low end of published expert-vs-expert band agreement (0.09--0.38), i.e. the human noise floor. We therefore report band as a low-confidence gloss and rely on the continuous dose-response contrast as its valid test.

### S9. Descriptor-to-text assembly

- **D6: words.** Descriptors are assembled into a compact finding line and a full report-style paragraph, governed clause-by-clause by (magnitude as SD/centile; prevalence as a percentage with the ACNS word as an internal gloss; band a low-confidence δ/θ/mixed call on clear dominance; side asserted with the maximum-deviation lobe flagged provisional; anterior--posterior predominance only when it clears the normal centile; stage accentuation and \"present only during sleep\"; and a required abstain path). A representative paragraph: *\"Left temporal theta--delta slowing, maximal over the left temporal region, peaking at T3 (the T3--T5 derivation). Peak deviation 2.8 SD above the age- and stage-matched normal (99th centile), abnormal in 46% of analysed segments; longest continuous run ≈9.1 min over 27 episodes. Present in wakefulness and sleep, most prominent in REM sleep.\"*

### S10. Sleep-verified N3 (adjudicating the staging objection)

**The same holds in deep sleep, which is where the staging objection bites hardest.** Spindles cannot verify N3 directly: they are the defining graphoelement of N2 and are sparse to absent in N3, so requiring one inside an N3 epoch would reject correctly-staged N3. We therefore verify *sleep* rather than *sleep depth*, accepting an N3 segment only when the maximally contiguous non-wake block containing it also holds a spindle-positive N2 segment; a spindle anywhere in that block establishes genuine sleep on evidence independent of delta, which is precisely what an encephalopathic-wake misclassification predicts against. Of 665 staged N3 segments, 320 (48%) sit inside such a verified block. On those, cases still separate from controls on both axes: log delta AUROC **0.767 \[0.645, 0.870\]** (p = 2×10⁻⁴), DAR **0.784 \[0.671, 0.884\]** (p = 7×10⁻⁵), on 41 cases and 28 controls. Deep-sleep deviation in these recordings is therefore not an artefact of slow-wave-keyed staging mistaking encephalopathic wakefulness for N3.

### S11. The width of the normal range in sleep

**The normal range in sleep is genuinely wide, and our reference is a population one.** Sleep depth and slow-wave activity vary substantially between healthy individuals, and much of that variance is constitutional rather than pathological: sleep EEG spectral profiles are heritable (Markovic et al., 2025; Gorgoni et al., 2019; Landolt, 2011; Ambrosius et al., 2008) and modulated by common polymorphisms in adenosine, circadian and neurotrophic genes (Bachmann et al., 2012; Bodenmann et al., 2012; Mazzotti et al., 2012); slow-wave activity changes markedly across the lifespan (Campos-Beltrán and Marshall, 2021); and several drug classes, notably the oxybates and the atypical antipsychotics, raise it directly (Roehrs and Roth, 2010). Phasic phenomena such as the cyclic alternating pattern further alter the spectral content of any given conventional stage. Our norms are conditioned on age and sleep stage but not on genotype, medication, or prior sleep debt, none of which we observe. A recording therefore sits high on our scale either because it is abnormal or because the patient sits high within a wide healthy distribution, and we cannot separate these from the EEG alone. This is the concrete reason the output is framed as a deviation to be adjudicated rather than a diagnosis (§2.11), and it bears most on generalized slowing in deep sleep, where the physiological range is widest. Medication history in particular is a tractable next step, it is present in the health record and would let a future version condition the norm on it.

### S12. Vigilance state in the overnight expansion

**Vigilance state is uncontrolled in the overnight recordings.** A routine EEG is recorded under active alerting by a technologist, whereas the 5,919 overnight/long-term studies are unconstrained: the patient may be drowsy, reading, or eating during nominal wake. Stage-matching absorbs part of this, since a drowsy epoch staged N1 is scored against the N1 norm, but not all of it, task-related rhythms such as reading-induced temporal theta carry no stage label of their own and will sit inside the wake reference. This widens the wake norm, which is conservative for detection (a wider normal is harder to exceed), but it does mean our \"wake\" is a broader physiological state than routine alert wake.

### S13. Why age-conditioning helps the slowing ratios but not the asymmetry indices

**Age-conditioning some metrics helps but does not close the gap (generalized).** For generalized slowing the field relies on population-agnostic slow/fast ratios (Q_SLOWING, DAR, DTABR) thresholded on single disease populations and blind to age and vigilance. Recomputed on our cohort they detect at raw AUROC 0.691--0.732; age-conditioning each against our clean-normal lifespan curves raises them monotonically (+0.03 to +0.05), lifting DTABR to 0.773: a key positive control for the normative framework, since conditioning a *published* metric on our curves improves it, in the direction physiology dictates. Yet even the best age-conditioned arm trails the learned representation, so the residual signal is morphological and stage-topographic, not band-power. This is why the deviation field is deployed as the interpretable, calibrated description and per-stage threshold. This design choice lets physiologic sleep slowing be separated from abnormal-for-stage deviation automatically, something wake-only ratios cannot do, while detection uses the strongest available representation.

**The mechanism of the normative step on the full cohort (Table S1).** A separate full-cohort analysis isolates the *mechanism* of the normative step. Age-conditioning the *slowing* ratios on our normative curves improves them: Q_SLOWING +0.049, DAR +0.037, DTABR +0.046, SEF95 +0.042 (generalized), a clean positive control for the normative framework; whereas age-conditioning the *asymmetry* indices does not (r-sBSI −0.017, Q_ASYM −0.006): interhemispheric symmetry does not vary with age, so an age reference adds variance and no signal. The dissociation is what physiology predicts, confirming that lifespan normalization is a substantial, targeted gain. The head-to-head comparison of §3.5 is made on the SAI-100 panel rather than the full report cohort because single-report labels cap every detector by their own noise, where LENS and the raw indices converge near \~0.73; clean expert labels remove that ceiling.

### S14. Relation to the Brain Symmetry Index

**Beyond the Brain Symmetry Index (focal).** The van Putten BSI (van Putten and Tavy, 2004) and revised pairwise rBSI (van Putten, 2007) established interhemispheric spectral asymmetry as a quantifiable, clinically meaningful signal, but as a bare 0--1 index tuned on small acute-stroke cohorts (n = 21) with no age/sex/stage reference. Our homologous-channel asymmetry feature is a descendant of this idea, normed against the age × stage-matched normal population and, for the detection decision, replaced by a learned representation: on identical signals the strongest van Putten focal arm (raw r-sBSI 0.723) is exceeded by Morgoth at 0.870 (+0.147), and age-conditioning the asymmetry indices makes them slightly *worse*, exactly as physiology predicts, since interhemispheric symmetry does not vary across the lifespan. Beyond detection we provide information that a symmetry scalar cannot: lateralization, posed as a focal-gated left-vs-right task from *signed* asymmetry separates the reported sides monotonically (left +0.43, bilateral +0.07, right −0.54), is band-matched (delta cases lateralized by delta asymmetry, theta by theta), and is stable across the lifespan; and regional localization by relative lobe prominence tracks the reported lobe for temporal, frontal, and posterior foci.

### S15. Prior automated-interpretation benchmarks

The Temple University Hospital Abnormal corpus (TUAB; López et al., 2015; Obeid and Picone, 2016) established binary normal/abnormal classification as a standard benchmark, with ConvNets reaching \~85% (Schirrmeister et al., 2017; Gemein et al., 2020). EEG foundation models (BENDR, Kostas et al., 2021; LaBraM, Jiang et al., 2024; and clinically grounded variants) now dominate representation learning; our foundation-model (which we call \"Morgoth\") sits in this family and serves here as a *reference detector* our interpretable model is measured against. Report NLP has extracted findings from free text (Biswal et al., 2015), and recent systems generate narrative from signal, but none ties generated findings to a lifespan-normative deviation model, nor validates stage-specific slowing sentences against the actual report corpus.

### S16. The historical age-norm literature

Day-to-day clinical EEG reading rests on age norms established decades ago on modest samples. Petersén and Eeg-Olofsson (1971) characterized the developing EEG in children aged 1--15 years, qualitatively-to-semiquantitatively and awake-focused. The most direct precedent for our deviation framing is John et al. (1980), whose \"developmental equations\" gave 32 linear age regressions of band power across four bands and four bilateral regions, fitted on groups of healthy children in the eyes-closed resting state; a companion paper in the same volume then used deviation from those same equations to flag dysfunction, an early \"deviation-from-normal\" idea. The narrow-age-band and eyes-closed-only limitations are properties of the equations themselves and so apply to both papers. John et al. (1988), \"Neurometrics,\" and the commercial normative databases it seeded (NeuroGuide/NxLink lineage) generalized age-regressed z-scoring, but these remain wake-resting, age-banded, of modest and somewhat opaque N, and not reproducible.

### S17. The SAI-100 cohort and pipeline run

The **external benchmark, SAI-100**, tests whether the same unchanged pipeline also transfers across countries and to an independent scoring system. We ran it on 100 routine scalp EEGs from the SCORE-AI validation study (Tveit et al., 2023): drawn from three hospitals in two countries (Haukeland University Hospital, the Danish Epilepsy Centre, and Mayo Clinic), with no overlap with training, for which SCORE-AI (a published automated EEG-interpretation system), Morgoth, and 11 individual expert calls per recording are available. The reader pool numbers 14; because some adult electroencephalographers did not score the paediatric recordings and some paediatric readers did not score the adult ones, every recording carries exactly 11 calls. Each expert is therefore placed as an operating point on the recordings they actually read, graded against the leave-one-out consensus of the other readers of those same recordings. The full pipeline (feature extraction, Morgoth sleep staging, age- and stage-matched deviation, and the report-trained detectors) ran end-to-end on all 100 recordings. Two recordings initially failed to ingest on our side and were re-supplied by the originating centre; the failure was environmental rather than a property of the exports, both of which read cleanly. Ground truth is the expert-vote majority recomputed from the individual expert ratings of each recording. The intermediate results workbook we received carries a single summary column that reproduces the focal *interictal epileptiform* consensus rather than the focal non-epileptiform one, so it is not used; the source data release itself is internally consistent (its focal non-epileptiform consensus agrees with the individual ratings on all 100 recordings).

### S18. Cohort construction and inclusion

The analysis cohort comprises 25,536 recordings from 21,757 unique patients curated from a single academic health system (MGB sites), spanning infancy to \>90 years: 19,617 routine clinical EEGs (\"cohort\") and 5,919 overnight/long-term studies (\"expansion\"). Each recording carries report-derived structured finding flags (normal, abnormal, focal slowing, generalized slowing), which are non-exclusive (a report may note more than one). The normal reference is *clean-normal*, flagged normal in clinical EEG reports (n = 10,189). Slowing groups are evaluated **one-vs-clean-normal**: that is, each slowing class is compared against the clean-normal reference in its own two-group contrast, rather than the classes being forced into a single mutually exclusive multiclass problem. This matches how the findings actually occur: focal and generalized slowing frequently coexist in one recording, so a recording may be a positive case in both contrasts. Focal slowing n = 8,016 and pathologic generalized slowing n = 6,841, of which **2,338 recordings carry both (29.2% of the focal set and 34.2% of the pathologic generalized set)**. Critically, the generalized-slowing flag is split into pathologic vs physiologic slowing, to avoid labeling slowing that occurs in normal drowsy/sleep/hyperventilation as abnormal; only the pathologic set defines the generalized slowing class (physiologic generalized slowing, n = 3,382, is left in the clean-normal reference; 3,009 of them fall in the clean-normal column of **Table 1**, the remainder in recordings excluded by other criteria).

### S19. Held-out centile calibration in detail

**The curves are calibrated on held-out data.** A percentile model is only useful if its percentiles are
real, so we tested them where they were not fitted (**Figure S2**). The norms are fitted on a seeded
3,000-recording sample of the clean-normal reference; the remaining **7,216 clean-normal recordings (6,779
patients)** are therefore held out, and the SAI-100 panel recordings the expert majority called neither
focally nor generally slow (n = 53) provide a second, institutionally external reference. For each held-out
15-second observation we took the model-predicted centile at that observation's own age, stage, region and
feature, and asked what fraction of observations actually fell below it. On the internal held-out normals the
observed and nominal centiles agree closely across every stage and feature, median absolute discrepancy
**1.1 percentage points**, maximum 9.2, so a segment at our nominal 97th centile really is a 97th-centile
segment. On the external no-slowing recordings agreement is looser but still close (median 2.0 points, maximum 8.7). The largest discrepancy, REM relative delta, where the nominal median captures 58.7% of external observations, has a patient-clustered bootstrap interval (45.9--70.6%) that includes the nominal value. Deep sleep is well covered by the internal held-out set: **4,836 held-out N3 observations from 420 patients**, calibrating to a median 3.7-point discrepancy (relative delta essentially exact: 2.98, 51.5 and 97.6 observed at nominal 3, 50 and 97; log DAR the loosest, 56.7 observed at nominal 50). What could not be assessed is N3 in the *external* set: the 53 slowing-free SAI-100 recordings contain too few N3 segments for a calibration estimate. Calibration is therefore good internally in every stage including deep sleep, and close across institutions in the stages the external cohort samples.

### S20. Age and sex provenance

Age and sex are taken from the clinical records; sex is balanced at 49.2% female overall. Age is a critical confound that motivates the entire normative design: abnormal recordings are markedly older than clean-normals (median 53.9 y \[IQR 24.3--69.7\] vs 36.8 y \[18.6--59.2\]), so any unadjusted comparison would conflate slowing with age. Full cohort characteristics: age bands, sex, recording length, usable segments, stage composition, and the abnormal-detail strata (focal side, generalized topography, band), are given in Table 1 (SAP §10). Segment-level feature tables are keyed on the recording; patient is the clustering unit for all confidence intervals (patient-clustered bootstrap), and report-derived quantities are computed only on the `clean_pair` set (§2.6). This work was conducted under IRB protocol number 2022P000417, with the BIDMC IRB granting a waiver of consent.

### S21. Relation to the normative-scoring and automated-interpretation lineages

**The normative lineage and automated interpretation.** Our instrument sits at the confluence of two older lineages. The first is normative deviation scoring: John et al.'s (1980) developmental equations and Neurometrics z-scoring (John et al., 1988) first expressed a clinical EEG as its deviation from age-matched norms, on a few hundred wake-resting, age-banded subjects; Bethlehem et al.'s (2022) MRI brain charts (n = 101,457, GAMLSS centiles) modernized the centile idea for structural imaging. We are the functional-EEG, sleep-stage-resolved analog: GAMLSS growth curves on \~25,000 clinical EEGs, resolved per sleep stage, in open reproducible Python. The second is automated interpretation: the TUAB corpus and its ConvNet classifiers (\~85%) reduce a recording to a binary label with no localization, band, severity, or narrative, and EEG brain-age (Engemann et al., 2022) collapses the spectrum to a single scalar. What we add on top of both is a described, validated, stage-resolved output: the interpretable field detects (at expert level, comparably to SCORE-AI and Morgoth), describes, and emits clinician-style sentences validated against reports, with the one clause reports systematically omit, *\"present in sleep\"*, defensible on spindle-verified N2.

### S22. Clinical reports as a directionally biased reference standard

**Reports are a directionally biased reference, and a normative model can detect what they miss.** Clinical reports are our reference standard, but an *imperfect reference with a known, directional bias*: because theta/delta slowing is normal in sleep and \"how much is too much\" is hard to judge by eye, reports name sleep-confined slowing less often than waking slowing (§3.8, 54% vs 75%), and focal slowing seen only in sleep has low specificity (Beun et al., 1998), so a reader may omit it deliberately rather than miss it. We therefore treat concordance with reports as validation only *where reports are reliable*, and pose the complementary hypothesis: that a per-stage normative model is the better *measuring instrument* exactly where visual reading is weakest, slowing that occurs in sleep. We are careful about what "better" means here (§2.11). LENS measures the deviation more reproducibly than a reader can; it does not thereby establish that every deviation it finds is pathological, and for generalized slowing confined to N3 there are benign explanations (slow-wave rebound, medication) that no spectral measurement can exclude. The claim is that the reader and the instrument disagree systematically and in a direction the instrument can quantify, not that the instrument is right and the reader wrong. This is supported here by dose-response, a within-subject wake→sleep test, and spindle-verified convergent validity. The definitive test is a blinded expert re-read of high-deviation report-normal sleep studies, proposed as prospective validation.

### S23. The settled direction of lifespan spectral change

The direction of lifespan spectral change is settled in the standard clinical references (Schomer and Lopes da Silva, 2018; Ebersole et al., 2014). Low-frequency (delta, theta) power dominates in infancy and declines with maturation; faster rhythms increase; the posterior dominant rhythm accelerates from \~3--4 Hz in infancy to the adult 8--12 Hz alpha by adolescence; aperiodic (1/f) activity flattens with development. In aging the picture is subtler and health-dependent, and much apparent \"age-related slowing\" reflects comorbidity rather than healthy aging. Modern quantification has taken two forms. First, EEG \"brain age\" regresses chronological age on resting spectral (and aperiodic) features, formalized as a reusable M/EEG benchmark by Engemann et al. (2022). Second, and conceptually closest to us, normative centile modeling of brain measures: Bethlehem et al. (2022) built MRI \"brain charts\" across the lifespan (n = 101,457) using GAMLSS to yield individual deviation scores, the structural-imaging analog of what we do here functionally with EEG. Crucially, almost all lifespan quantitative EEG (qEEG) reports *normal values*, not the *deviation of an individual clinical EEG from its matched norm*, and essentially none is sleep-stage-specific.

### S24. Two readings of the sleep-confined deviations

Two readings of this are possible and the data here do not fully separate them. Under the first, these are
genuine abnormalities that visual reading misses because judging "how much delta is too much" against an
internalised stage norm is hard. Under the second, some fraction is physiological, slow-wave rebound in a
sleep-deprived patient, or a pharmacological effect, that the reader correctly declined to call abnormal.
Per §2.11 our claim is the statistical one, and it is the weaker of the two, these recordings deviate from
their stage-matched norm, and reports name that deviation far less often when it is confined to sleep. Which
of them warrant clinical action is exactly the adjudication we leave to the reader, and the blinded re-read
proposed in §4 is the test that would separate the two accounts. Note that the asymmetry is itself
informative, a *focal* deviation confined to sleep has no benign physiological explanation of this kind,
since sleep-related slowing is a diffuse process, whereas a generalized N3 deviation does.

### S25. Descriptor definitions and the claims table

Once slowing has been detected in a recording, LENS generates a structured verbal description of what kind of slowing it is, where it is, and how persistent it is. Per recording, from the deviation field we read off: type/amount (whole-head delta-excess and theta-excess z: p90, mean, prevalence), laterality (signed left-minus-right region z, + = left), region (per-lobe magnitude and relative prominence/focality), anterior--posterior gradient (anterior − posterior z), persistence, and per-sleep-stage versions of each. Persistence has three components, defined on the sequence of 15-second segments: **prevalence**, the fraction of analysed segments that exceed the abnormality threshold; **longest continuous run**, the duration of the longest unbroken block of such segments; and **number of episodes**, the count of maximally contiguous blocks, so that an episode is one uninterrupted stretch of abnormal segments however long. Episode counts scale with recording length and with how fragmented the finding is, a long overnight study whose slowing comes and goes can accumulate hundreds of short episodes alongside a longest run of only a few minutes, which is the signature of a highly intermittent rather than a sustained abnormality. Descriptors are assembled into a compact finding line and a full report-style paragraph, governed clause-by-clause by: magnitude as SD and centile (never a severity adjective), prevalence as a percentage following ACNS (Hirsch et al., 2021) terminology (occasional/frequent/abundant/continuous) as an internal gloss only, band as a low-confidence δ/θ/mixed call read from absolute delta/theta power dominance (whole-head mean log(δ/θ), marginal-matched to the report distribution), side asserted with the maximum-deviation lobe flagged provisional, anterior--posterior predominance asserted only when it clears the normal centile, stage accentuation and \"present only during sleep\", and a required abstain path (\"no lateralizing or regional spectral excess above the normal centile\") so the system never invents a lobe. Validation is by contrast (dose-response), rather than binary classification: each continuous descriptor is compared between recordings whose report *does* and *does not* name the corresponding finding, and must be higher where the report names it.

### S26. Feature extraction in detail

To make the pipeline reproducible and extensible to new recordings, extraction is implemented in Python. The pipeline re-montages the referential 10-20 EEG to 18 bipolar (double-banana) channels, applies a 0.5 Hz high-pass and 50/60 Hz notch, segments the signal into 15-second windows (3000 samples at 200 Hz, step 2800), and computes a multitaper power spectral density (time-bandwidth NW = 4, 7 tapers). Per segment we derive band powers (delta/theta/alpha/beta/gamma/total), relative powers, and inter-band ratios (DAR = delta/alpha, TAR = theta/alpha), for each of the 18 bipolar channels, plus 8 homologous left--right pairs for focal localization. Channels are aggregated into eleven regions (whole-head; anterior and posterior; left/right temporal; left/right parasagittal; and left/right anterior and left/right posterior, so that a frontal or posterior focus can be lateralised directly rather than inferred from the temporal/parasagittal split). Linear powers are log-transformed before z-scoring. The delta-band definition and the artifact filter are in **S2**.

### S27. Report--recording pairing in detail

Reports and recordings are joined through the clinical EEG order. Each clinical report carries an order identifier, and each EEG file carries a patient and a start datetime. Two steps ensure that the correspondence is one-to-one. First, all files sharing a patient and a calendar date are collapsed into a single study, keeping the file closest in time to the report: a long-term recording is written as several files on one day, and treating those as separate studies would multiply one report across them. Second, an order that still spans more than one study date is assigned to the single date nearest the report. A study is marked cleanly paired when its order covers only one study date, or when it is the study that order most plausibly describes; all report-text-derived quantities are computed on clean paired recordings only (1,664 EEGs dropped by the filter).

### S28. What a deviation does, and does not, assert

LENS reports that a recording lies a stated distance outside the range of its age- and sleep-stage-matched normal reference. It does not assert a cause. This distinction is the same one that governs other types of growth charts in clinical use, and it is worth stating explicitly because the two ideas are easy to conflate. A child below the 3rd centile for height is measurably outside the normal range; that remains true when the explanation turns out to be familial short stature in an otherwise healthy family. The measurement is correct, and it is *also* correct that no disease is present. What the centile tells the clinician is not a diagnosis but a calibrated reason to look, after which the finding is either explained and dismissed, or pursued.

EEG background slowing behaves the same way. A recording whose delta sits well above its stage-matched normal may be encephalopathic; it may equally reflect slow-wave rebound after sleep deprivation, a medication effect (main text §5), or constitutional variation in sleep depth. LENS is calibrated to answer *is this unusual for this patient's age and state?* (a question with a defensible statistical answer) and deliberately not *why?*, which requires clinical context. Throughout, we therefore use *abnormal* in its statistical sense, meaning outside the normal reference range, and reserve *pathological* for the cases where a report's own impression asserts a pathological cause. Nothing in this paper should be read as a claim that a deviation, on its own, establishes disease.

### S29. Age-shortcut analyses in detail

Abnormal recordings are on average 17 years older than clean-normals, and chronological age is a feature in both heads, so a classifier could in principle recover that association and use age as a shortcut. Beyond the age-ablation and age-alone results of §3.4, performance also holds *within* decade bands, where age barely varies and a shortcut has almost nothing to exploit (focal 0.60--0.82 across nine bands; generalized 0.65--0.76), and survives inverse-propensity reweighting that equalises the age distributions of positives and negatives (focal 0.737 -\> 0.708 report-test, 0.938 -\> 0.928 SAI-100; generalized 0.717 -\> 0.684 and 0.928 -\> 0.876).

### S30. Severity grading in detail

Among recordings whose report names slowing, our score does not strongly correlate with readers' mild/moderate/marked adjectives (**Figure S8**): Spearman ρ = +0.107 for the max statistic and +0.101 for upper quantile (n = 2,393). An exhaustive sweep over 72 combinations of feature × normalization × stratum × statistic does not rescue it, the largest \|ρ\| anywhere is 0.182. We are explicit that the finding is magnitude, not significance: every combination is positive and 61 of the 72 clear a Bonferroni threshold, because at n ≈ 2,400 even a trivial effect does. The structure is what matters: mild and moderate are indistinguishable (median \|z\| 1.13 vs 1.15) and only the small *marked* tail is elevated (2.58). The panel data explain the reason: an adjective attached to a judgement on which experts agree only at κ ≈ 0.43--0.47 cannot support a strong correlation with any measurement.

### S31. Recovering the stated slowing frequency

We report a band, not a frequency. Clinical reports usually state one (5,785 recordings in our corpus state an explicit frequency inside a slowing clause) whereas LENS reports δ/θ/mixed. We tested whether the frequency can be recovered spectrally and it cannot, at least not this way: a dominant frequency restricted to 1--8 Hz correlates with the stated value at only ρ = 0.13 with a median error of \~2 Hz, and restricting the measurement to the segments that are actually abnormal does not improve it (ρ = 0.04). A raw spectral peak is unusable here because EEG power falls off as roughly 1/f, so the maximum inside any low band sits at its lowest bin; neither an aperiodic-detrended peak nor a band median recovers what a reader writes down. Whether that reflects a limitation of spectral estimation or the unreliability of the stated frequency itself, band agreement between experts is already at κ ≈ 0.10, we cannot say from these data.

### Supplementary references

*Works cited in this Supplement (alphabetical, author--year); all also appear in the main reference list.*

Ambrosius U, Lietzenmaier S, Wehrle R, Wichniak A, Kalus S, Winkelmann J, et al. Heritability of sleep electroencephalogram. *Biol Psychiatry.* 2008;64(4):344--348.

Bachmann V, Klaus F, Bodenmann S, Schäfer N, Brugger P, Huber S, et al. Functional ADA polymorphism increases sleep depth and reduces vigilant attention in humans. *Cereb Cortex.* 2012;22(4):962--970.

Bethlehem RAI, Seidlitz J, White SR, Vogel JW, Anderson KM, Adamson C, et al. Brain charts for the human lifespan. *Nature.* 2022;604(7906):525--533.

Beun AM, van Emde Boas W, Dekker E. Sharp transients in the sleep EEG of healthy adults: a possible pitfall in the diagnostic assessment of seizure disorders. *Electroencephalogr Clin Neurophysiol.* 1998;106(1):44--51.

Biswal S, Nip Z, Moura Junior V, Bianchi MT, Rosenthal ES, Westover MB. Automated information extraction from free-text EEG reports. *Proc IEEE EMBC.* 2015:6804--6807.

Bodenmann S, Hohoff C, Freitag C, Deckert J, Rétey JV, Bachmann V, et al. Polymorphisms of ADORA2A modulate psychomotor vigilance and the effects of caffeine on neurobehavioural performance and sleep EEG after sleep deprivation. *Br J Pharmacol.* 2012;165(6):1904--1913.

Campos-Beltrán D, Marshall L. Changes in sleep EEG with aging in humans and rodents. *Pflugers Arch.* 2021;473(5):841--851.

Cole TJ, Green PJ. Smoothing reference centile curves: the LMS method and penalized likelihood. *Stat Med.* 1992;11(10):1305--1319.

Ebersole JS, Husain AM, Nordli DR, editors. *Current Practice of Clinical Electroencephalography.* 4th ed. Philadelphia: Wolters Kluwer; 2014.

Engemann DA, Mellot A, Höchenberger R, Banville H, Sabbagh D, Gemein L, et al. A reusable benchmark of brain-age prediction from M/EEG resting-state signals. *NeuroImage.* 2022;262:119512.

Gemein LAW, Schirrmeister RT, Chrabąszcz P, Wilson D, Boedecker J, Schulze-Bonhage A, et al. Machine-learning-based diagnostics of EEG pathology. *NeuroImage.* 2020;220:117021.

Gorgoni M, Reda F, D'Atri A, Scarpelli S, Ferrara M, De Gennaro L. The heritability of the human K-complex: a twin study. *Sleep.* 2019;42(6):zsz053.

Hirsch LJ, Fong MWK, Leitinger M, LaRoche SM, Beniczky S, Abend NS, et al. American Clinical Neurophysiology Society's Standardized Critical Care EEG Terminology: 2021 Version. *J Clin Neurophysiol.* 2021;38(1):1--29.

Jiang W-B, Zhao L-M, Lu B-L. Large Brain Model for learning generic representations with tremendous EEG data in BCI (LaBraM). *ICLR.* 2024.

John ER, Ahn H, Prichep L, Trepetin M, Brown D, Kaye H. Developmental equations for the electroencephalogram. *Science.* 1980;210(4475):1255--1258.

John ER, Prichep LS, Fridman J, Easton P. Neurometrics: computer-assisted differential diagnosis of brain dysfunctions. *Science.* 1988;239(4836):162--169.

Kostas D, Aroca-Ouellette S, Rudzicz F. BENDR: using transformers and a contrastive self-supervised learning task to learn from massive amounts of EEG data. *Front Hum Neurosci.* 2021;15:653659.

Landolt HP. Genetic determination of sleep EEG profiles in healthy humans. *Prog Brain Res.* 2011;193:51--61.

López S, Suarez G, Jungreis D, Obeid I, Picone J. Automated identification of abnormal adult EEGs. *IEEE Signal Process Med Biol Symp (SPMB).* 2015:1--5.

Markovic A, Veen D, Hamann C, Adorjan K, Kaess M, Tuura O'Gorman R, et al. Joint heritability of sleep EEG spindle activity and thalamic volume in early adolescence. *J Neurosci.* 2025;45(21):e1138242025.

Mazzotti DR, Guindalini C, de Souza AAL, Sato JR, Santos-Silva R, Bittencourt LRA, et al. Adenosine deaminase polymorphism affects sleep EEG spectral power in a large epidemiological sample. *PLoS One.* 2012;7(8):e44154.

Obeid I, Picone J. The Temple University Hospital EEG data corpus. *Front Neurosci.* 2016;10:196.

Petersén I, Eeg-Olofsson O. The development of the electroencephalogram in normal children from the age of 1 through 15 years: non-paroxysmal activity. *Neuropädiatrie.* 1971;2:247--304.

Rigby RA, Stasinopoulos DM. Generalized additive models for location, scale and shape. *J R Stat Soc Ser C.* 2005;54(3):507--554.

Roehrs T, Roth T. Drug-related sleep stage changes: functional significance and clinical relevance. *Sleep Med Clin.* 2010;5(4):559--570.

Schirrmeister RT, Springenberg JT, Fiederer LDJ, Glasstetter M, Eggensperger K, Tangermann M, et al. Deep learning with convolutional neural networks for EEG decoding and visualization. *Hum Brain Mapp.* 2017;38(11):5391--5420.

Schomer DL, Lopes da Silva FH, editors. *Niedermeyer's Electroencephalography: Basic Principles, Clinical Applications, and Related Fields.* 7th ed. New York: Oxford University Press; 2018.

Tveit J, Aurlien H, Plis S, Calhoun VD, Tatum WO, Schomer DL, et al. Automated interpretation of clinical electroencephalograms using artificial intelligence. *JAMA Neurol.* 2023;80(8):805--812.

van Putten MJAM. The revised brain symmetry index. *Clin Neurophysiol.* 2007;118(11):2362--2367.

van Putten MJAM, Tavy DLJ. Continuous quantitative EEG monitoring in hemispheric stroke patients using the brain symmetry index. *Stroke.* 2004;35(11):2489--2492.

### Supplementary — code and data map

Every figure, table and number in this paper is produced by a named script in the public repository and regenerates from the released derived data; `scripts/certify_reproducibility.py` checks that mapping mechanically. Paths are collected here rather than in the running text.

| Section | Producers and artifacts |
|---|---|
| 2.1 Cohort and data | `scripts/table1_sap.py` |
| 2.2 Reproducible feature extraction | `config/channels_regions.yaml` |
| 2.4 Normative growth curves (GAMLSS) | `scripts/79`, `scripts/115` |
| 2.5 The per-segment deviation field | `data/derived/segment_deviation/` |
| 2.6 Report--recording pairing and label provenance | `scripts/label_rederive_sap.py` |
| 2.7 Detection | `scripts/54`, `scripts/80`, `scripts/53`, `scripts/recompute_vanputten_fullcov.py`, `scripts/vanputten_panel_s7.py` |
| 2.8 Description: reading the deviation field into words | `scripts/56`, `docs/claims_table.md` |
| 3.4b Detection --- external validation on SAI-100 (SCORE-AI and 14 experts) | `results/story/age_ablation.md` |
| 3.7 Description --- type, location, persistence, and sleep stage, validated by contrast | `results/story/s4_description.md`, `docs/claims_table.md` |
| 3.9 Why we do not describe clinical "severity grade" | `results/severity_null_v6.md`, `results/story/severity_sweep.md` |
| 4. Discussion | `results/story/s4_description.md` |
| 5. Limitations | `results/story/slow_peak_frequency.md` |
| Figures and Tables | `docs/cn_submission_plan.md` |
| Main | `results/table1.md`, `scripts/table1_sap.py`, `figures/growth_v2/keystone_growth_grid.png`, `scripts/76`, `figures/growth_v2/topo_rel_delta_by_age_stage.png`, `scripts/77`, `figures/story/sandor100_slowing.png`, `scripts/sandor100_*`, `scripts/53–55, 66`, `figures/story/s4_examples_eeg_focal.png`, `scripts/62`, `figures/story/s4_examples_eeg_generalized.png`, `figures/story/s4_d2.png`, `scripts/57`, `figures/growth_v2/v4a_wake_sleep.png`, `scripts/fig6_sleep_naming.py` |
| Supplementary | `figures/manuscript/`, `scripts/assemble_manuscript_figures.py`, `figures/story/architecture.png`, `scripts/architecture_diagram.py`, `figures/story/s2_segment_deviation.png`, `scripts/44`, `figures/stage_curves/`, `scripts/111`, `figures/story/s4_d1,3,4,6.png`, `scripts/57–58`, `figures/growth_v2/severity_recalibrated.png`, `results/severity_null_v6.md`, `scripts/109`, `figures/figs/vanputten_panel_s7.png`, `scripts/vanputten_panel_s7.py`, `figures/growth_v2/topo_TAR_by_age_stage.png`, `scripts/77`, `figures/story/s9_centile_calibration.png`, `results/story/centile_calibration.md`, `scripts/78`, `results/vanputten_fullcoverage.md`, `results/table5_human_ceiling.md`, `results/story/band_calibration.md`, `scripts/band_calibration.py` |
| Data and code availability | `scripts/reproduce_story.sh`, `docs/REPRODUCE.md` |
