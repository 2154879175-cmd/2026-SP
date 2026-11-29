# The Trap of Model-Derived Yield Targets: A Controlled Diagnostic of Target Construction, Validation Design, and Co-Construction Bias in County-Scale Yield Mapping

**Manuscript v5.0.2** | 2026-11-28 | Computers and Electronics in Agriculture



---

## Abstract

Gridded crop yield maps often use modeled targets because field measurements are sparse. We compared four such targets across 234 grid cells in Pinggu, Beijing: process-model yields, a spatial interpolation, a Bayesian blend and a satellite retrieval. Cross-validation against the interpolated target gave R² = 0.98. Leave-one-out interpolation of its source values gave R² = 0.20 to 0.27. In a domain 5.6 variogram ranges wide, checkerboard partitions left nearest training neighbours 2.3 to 2.4 km away. Partitions that cut the main environmental gradient exposed score gaps up to 0.54. The regional comparison recovered R² = 0.690 against simulated yields in 7,784 cells. In the 43-cell experiment, the tuned model failed to detect a planted signal with population R² = 0.5. Two published products correlated at r = 0.017 on a common grid, although environmental models achieved R² near 0.65 against each. Provincial survey ranks agreed more closely with the satellite product (Spearman ρ = 0.893) than with the process-model panel (ρ = −0.036). These comparisons motivate six checks for yield-mapping studies, including target provenance, spatial separation and agreement against a stated reference.

**Keywords:** yield mapping; spatial cross-validation; circular validation; co-construction bias; model-derived targets; detectability; audit protocol

---

## 1. Introduction

Maps of crop yield are the operational currency of food-security monitoring, crop-insurance design, and climate-impact assessment [1–3]. Because combine-measured yields are almost never available at the grid scales these applications demand, the standard workflow trains machine-learning models of yield against *model-derived targets*: process-based crop-model outputs [4], satellite retrievals [5], or interpolations of sparse ground points. The community has grown adept at reporting high cross-validated skill for such models; it has been far less diligent in asking what, exactly, that skill measures.

An interpolated target can reward a model for reproducing patterns created during target construction [6,7]. Random folds can also put test cells close to training cells. Spatial folds are useful for testing transfer [8], while estimating map accuracy for a defined population is a separate problem [9]. Work on genomic prediction has called for better benchmark design and environmental representation [10,11]. We test detectability directly by planting signals of known strength in the Pinggu feature matrix.

We compare four yield targets in Pinggu and check how their provenance affects the interpretation of model scores. The regional experiment compares predictions with process-model output across 7,784 North China Plain cells. The product comparison assesses agreement on common cells and against provincial statistics.

We combine the target provenance audit, spatial split checks and planted-signal experiments in a six-step protocol. The protocol also asks whether products agree before their model scores are interpreted.

---

## 2. Study Area, Targets, and the Provenance Audit

### 2.1 Study area and environmental matrix

Pinggu district (116.90–117.26 °E, 40.00–40.24 °N) spans a mountain-to-plain transition on the northern North China Plain, with elevations from 15 to 898 m across only ~26 km. We discretised the district into 234 grids on a 0.0417° lattice (≈3.6 × 4.6 km, anisotropic) and attached 24 modelling variables from WorldClim 2.1 [12] (19 bioclimatic plus monthly temperature and precipitation aggregates), SoilGrids 2.0 topsoil properties [13], and SRTM terrain derivatives. An empirical variogram of the yield-trap targets gives a spatial range of 4.62 km; the district spans only ~5.6 such ranges–a fact that becomes central in Section 5.

### 2.2 The four local targets and their provenance

The audit that anchors this paper established that **no grid-scale field-measured yield is publicly available for the study area**, and that all four obtainable targets are model products. Target **A** (43 grids; 7.21 ± 0.23 t/ha) is the baseline-period output of the process-model optimisation of Xiao et al. [4], extracted from their published 1-km raster (Figshare [15]); its label as "observed" in early project documents was a provenance error, corrected here. Its magnitude–38% above the Beijing statistical mean of 5.24 t/ha–matches potential-yield semantics. Target **B** is a Ridge interpolation of A across all 234 grids (training-fit R² = 0.99). Target **C** blends B with a district-level prior of 6.0 t/ha. Target **D** is the ChinaWheatYield30m satellite retrieval for 2021 [5] (22 grids at a ≥4-valid-pixel threshold; 5.82 ± 0.21 t/ha on the common extraction window), +10% above the statistical mean.

### 2.3 External data for generalisation and arbitration

The historical Xiao et al. panel [4,15] supplies 7,784 North China Plain cells. Its future scenarios and six management-reference columns support separate tests of climate transfer and management information within the process-model product. ChinaWheatYield30m is published at 30 m [5,16]. The grid comparisons use aggregated values. The 2021 National Bureau of Statistics summer-grain bulletin [14] provides the provincial survey reference.

---

## 3. Methods

### 3.1 Factorial design

All experiments follow one controlled design: {feature set} × {validation scheme} × {model} × {target}, with feature sets spanning environment-only (E, 24–71 columns depending on line), management-only (M, six columns), and their union (E+M). Every cell reports pooled out-of-fold R² over 3–5 random seeds (mean ± SD, minimum reported), with fold-mean statistics as a secondary, explicitly labelled convention. Hyperparameters are fixed at the XGBoost configuration transferred from an independent 250-m pipeline (428 trees, depth 5, learning rate 0.168; provenance in e6_tuned_params.json); a nested re-tuning sensitivity check on the diagnostic data reproduces all qualitative conclusions (random 0.401 / checker 0.373 / lat-block 0.196).

### 3.2 Validation-design family and dose–response

Five schemes span the interpolation–extrapolation spectrum: random 5-fold; checkerboard blocking at 0.5×–4× the variogram range (dose–response); latitude quartile blocks; leave-one-block-out (K-means, k=8); and environment-space K-means blocks. For each scheme we compute the **optimism gap** (random minus scheme pooled R², positive = scheme more honest) and the **mean nearest-neighbour distance between blocks**–the mechanism probe that distinguishes genuine blocking from silent degeneration into random splits. Variogram ranges are estimated from the *target field itself* (Pinggu range 4.62 km; national History-yield range ≈462 km), a distinction that proves decisive.

### 3.3 Representation diagnostics and power analysis

Principal-component screening quantifies the effective dimensionality of the "environmental fingerprint" and its elevation-axis content. Detection power is measured by planting synthetic signals of known population R² (0.05–0.5) into the real 43-grid feature space, using two signal shapes: adversarial random directions and the **regionally learned response** (the national E-model's prediction on the Pinggu grids, correlation ~0.7 with April temperature and precipitation–physically well-formed). Detection is declared at out-of-fold R² > 0.10. A weakly regularised comparator (100 trees, depth 2) tests the model-complexity-matching principle.

### 3.4 Uncertainty quantification

The QRF quantiles at 0.10 and 0.90 define a central 80% interval. In a separate experiment, a 1,000-tree random forest fitted to the blended target used the mean and standard deviation of tree predictions to construct nominal 90% intervals. We calibrated these intervals with split conformal prediction, using 70 cells for training, 70 for calibration and 94 for testing.

### 3.5 Inter-target agreement and statistical arbitration

Wherever two independently constructed targets overlap, we report grid-level Pearson and Spearman correlations; where an official statistical anchor exists, we assign lattice cells to provinces by nearest-provincial-centroid Voronoi and compare provincial means by Spearman rank correlation against the survey. The alarm pattern motivating protocol step (vi) is **low inter-target correlation combined with high per-target environmental R²**.

### 3.6 Reproducibility

The repository contains five fold-assignment files and the available analysis scripts and outputs. The supplementary index identifies archived results whose source tables are unavailable in the checked-in snapshot.

---

## 4. Results I: The Target-Construction Trap

Against target A–the process-model baseline whose provenance is documented–the environmental models show no skill under any scheme (all pooled R² ≤ 0.20; random CV −0.05 ± 0.02 with tuned trees). Against target B, the Ridge interpolation of A, the same models report pooled R² = 0.98. The gap is the trap, and it is bounded: leave-one-out inverse-distance interpolation of B's own 43 source values attains only R² = 0.20–0.27, so any environmental model "predicting" B at 0.98 must be reproducing the interpolation rule itself. Two magnitude checks triangulate semantics: A sits +38% above the Beijing statistical mean (potential-yield semantics), while the satellite target D sits +10% above it (actual-yield semantics); the ~28-point gap is itself a management-gap signature (Section 7). The blended target C inherits smoothness rather than signal–its correlation with D on common grids is −0.01, the district prior having flattened what spatial structure remained.

## 5. Results II: The Validation-Design Trap

The five-scheme spectrum on target C reads: random 0.400 ± 0.015; checkerboard (1× range) 0.367; latitude blocks 0.113 pooled (fold-level −0.205–the two statistics disagree exactly as small-block variance theory predicts); LOBO 0.124; environment-space blocks −0.136. The dose–response experiment explains why the checkerboard family never joins this ranking: from 0.5× to 4× the variogram range, the optimism gap decays from +0.113 to −0.006 **while the mean nearest-neighbour distance between blocks never leaves 2.3–2.4 km**–blocks large enough to span the domain silently degenerate into random splits. In a domain only ~5.6 ranges wide, checkerboard blocking is structurally a placebo; the honest schemes are those that cut the dominant gradient (latitude +0.288, LOBO +0.276, environment-space +0.54).

The national lattice reproduces the mechanism with the sign structure intact and adds a scale correction: with the range estimated from the national yield field itself (≈462 km), the North China Plain spans only ~2 of its own ranges, and checkerboard gaps never exceed +0.07 at any sub-range block size while latitude blocking costs +0.32–gradient cutting, not block size, generates informative gaps in both domains, and block sizes must be expressed in **target-field** range units (protocol step ii).

## 6. Results III: Representation and Detectability

### 6.1 One axis wearing twenty-four hats

The "24-variable environmental fingerprint" is, to first order, a single elevation axis: PC1 explains 66.3% of variance and correlates with elevation at r = −0.94; the top SHAP variables (bio9, December mean temperature, bio11) are winter-temperature expressions of the same mountain–plain gradient, physically coherent with overwintering stress but rank-unstable within the collinear block. PC1–PC5 jointly explain only R² = 0.24 of target A–collinearity cannot rescue the null. Winter-wheat-appropriate thermal features (Tbase = 0 °C seasonal GDD, vernalisation days, deep-freeze days, grain-fill heat) add +0.006 on target C and exactly zero on A (bit-identical out-of-fold predictions; the four features receive zero split gain)–correcting the physiology of the covariates does not change the county-scale verdict.

### 6.2 The null is a detectability outcome, not a verdict on environmental control

The same framework achieved R² = 0.690 ± 0.006 on 7,784 regional cells with simulated yields, 0.689 with the 25 shared predictors and 0.450 on the finer grid. Across 60 Pinggu-sized windows, the median R² was 0.163 (IQR 0.027 to 0.272). Sixty percent of the windows scored below 0.2. In the 43-cell planted-signal experiment, the tuned tree ensemble did not detect a signal with population R² = 0.5 under the pooled criterion. At population R² = 0.3, the weakly regularised comparator detected the signal in 40% of fold-level evaluations and 3% of pooled evaluations. These results describe sensitivity under the tested sampling geometry, targets and estimators.

## 7. Results IV: Management Information and Climate Transfer

### 7.1 Management dominates where it can be seen

On the national lattice, six management-reference columns out-predict twenty-five environmental ones: M-only R² = 0.913, E-only 0.690, E+M 0.948 (random CV; checkerboard 0.897/0.625/0.932). SHAP attributes 0.95 of the M-model importance to the rotation-maize N rate–coherent with an annual-rotation target. Because the management surface and the panel yields share a process-model lineage, this number is a within-family consistency bound rather than independent field evidence (the same-source caveat that governs all Xiao-panel results); Section 8 compares their agreement with provincial statistics. At Pinggu, tuned trees collapse all feature sets to constants (Section 6.2), but the weakly regularised comparator recovers management signal on the 43-grid target A (0.218 ± 0.054 across three seeds, all positive) while environment stays null (−0.17) and E+M is diluted by noise columns (0.05)–management information is detectable at county scale where environment is not, with the strict semantics caveat that target A itself is a process-model product.

### 7.2 Climate transfer: pattern retained, level lost

A model trained on the History period and applied unchanged to the scenario periods loses pooled R² from 0.96 (in-sample era) through 0.40 (2030s) to −0.95 (2060s), but spatial-pattern skill–Pearson correlation with the period's yield field–declines only from 0.961 through 0.888 to 0.861, with deeper losses under SSP5-8.5 (0.089) than SSP2-4.5. The negative pooled values are mean-shift artifacts: the static-covariate model preserves the *relative* map while remaining blind to the −1.4 t/ha climate-driven level change. Mapping transfers; impact assessment does not.

## 8. Results V: Co-Construction Bias and Statistical Arbitration

The satellite and process-model products correlated at r = 0.017 across 5,652 common cells. Environmental models scored R² = 0.651 and 0.658 against the two targets. The products encode different quantities: the satellite product estimates winter wheat yield, while the optimised panel represents simulated rotation yields. Provincial survey ranks correlated with the satellite product at ρ = 0.893 (p = 0.007) and with the process-model panel at ρ = −0.036. The unmatched crop scope and spatial supports limit what can be inferred about individual grid cells or the mechanism behind the high scores. Satellite product agreement also changed across years. The 2016 and 2021 maps correlated at r = 0.881 on common cells, while the reported pairs involving 2020 ranged from −0.61 to −0.07.

## 9. Uncertainty and Decision Value

For the blended yield target, empirical coverage on the 94 test cells increased from 77.7% to 86.2% after split-conformal calibration. Mean interval width increased from 0.623 to 0.789 t/ha (Fig. 7). This test measures coverage against the blended target under a random split. Field-level coverage and suitability for operational decisions remain untested.

## 10. Discussion

Target construction can create predictable spatial structure. A validation split controls whether the test measures performance near training cells or under a change in region or environment. Checking the target and the split before fitting helps place the score in context.

The 43-cell planted-signal experiment indicates limited power for the tested models. The larger regional experiment shows that the same modelling framework can reproduce variation in the simulated target over a broader gradient.

We found no grid-level harvest measurements for the Pinggu comparison. The provincial bulletin reports summer grain, which includes winter wheat and other crops. The satellite product uses meteorological inputs and its paper also reports comparisons with provincial and municipal statistics [5]. The extent of overlap with the provincial figures used here is unresolved. The management and climate tests share inputs or outputs from the same process-model family. Four satellite years and the small conformal calibration sample (n = 70) limit temporal and uncertainty claims. Further work should examine performance using matched, independent yield observations.

## 11. Conclusions

We propose six checks before interpreting machine-learning scores for gridded yield targets: document target provenance and training fit, estimate spatial range from the target, inspect the dominant environmental gradients, assess prediction intervals against the intended decision, test power at the available sample size, and compare targets with a stated statistical reference where available. The Pinggu and North China Plain experiments illustrate how these checks change the interpretation of scores for model-derived yields.

---

## Figure Captions

**Fig 1** Study area and target provenance. (a) 234-grid environmental matrix coloured by elevation (the PC1 axis), with process-model baseline grids (43) outlined and satellite-retrieval grids (22) marked; (b) distributions of the four model-derived targets against the Beijing statistical anchor; (c) provenance flow from published products to targets A-D, with the ground-truth gap declaration.

**Fig 2** Feature-audit dashboard. Distributions, missingness, and pairwise-correlation structure of the 24 modelling variables across the 234 grids; variance-inflation factors with the screening threshold; Boruta classification (confirmed/tentative/rejected) over 50 iterations with five shadow attributes. The audit that later isolated an SRTM extraction defect in an early data build (18 grids with missing terrain values, concentrated in the warm south-west) is documented in the repository history.

**Fig 3** SHAP importance, top 30 variables. XGBoost Shapley values computed on training folds; points coloured by variable domain (climate, soil, topography); check-marks denote Boruta-confirmed variables. The leading variables (bio9, December mean temperature, bio11) are winter-temperature expressions of the single elevation axis identified in Fig 9 and are rank-unstable within that collinear block.

**Fig 4** Validation-design spectrum and dose-response. (a) five-scheme spectrum; (b) optimism gap versus block size in target-field range units; (c) the degeneration mechanism: between-block nearest-neighbour distance pinned at 2.3-2.4 km for all checkerboard sizes.

**Fig 5** Target-source sensitivity. Pooled cross-validated R2 of the same environmental models against all four targets: A (process-model baseline, n = 43, R2 near zero under every scheme), B (interpolation of A, R2 = 0.98 versus a leave-one-out interpolation bound of 0.20-0.27), C (Bayesian blend, intermediate), and D (satellite retrieval, n = 22, fold-level and pooled statistics diverging exactly as small-block variance predicts).

**Fig 6** Independent-source validation. Cross-validation of environmental models against the satellite-retrieval target D under random and checkerboard schemes; checkerboard fold-level R2 is negative for all models while pooled statistics remain ambiguous at n = 22.

**Fig 7** Split-conformal calibration against the blended yield target. Empirical coverage (a) and mean interval width (b) are evaluated on the same 94 test cells before and after calibration. The dashed line marks the nominal 90% coverage.

**Fig 8** Block-size defence and degeneration mechanism. (a) Empirical variograms of yield and cross-validation residuals (range about 4.6 km); (b) optimism gap versus block size in target-field range units for both domains; (c) the mechanism probe: between-block nearest-neighbour distance remains 2.3-2.4 km for every checkerboard size in the county domain, identifying silent degeneration into random splits.

**Fig 9** Principal-component diagnostics. Loadings of the 24 variables on PC1 versus elevation (r = -0.94) and per-axis R2 of targets on PC1-PC5, establishing the one-axis structure of the environmental fingerprint.

**Fig 10** Learning curves of the 250-m hybrid pipeline. Out-of-fold skill versus training-set size for the environmental baseline and the hybrid environmental-residual model.

**Fig 11** Blocking sensitivity of the 250-m hybrid. Pooled R2 under latitude, longitude, and K-means blocking: hybrid gains vanish when spatial continuity is cut, identifying the gain as interpolation enhancement rather than extrapolation skill.

**Fig 12** Predicted and satellite-derived yields at 250 m. The panels show random five-fold out-of-fold predictions for the environmental baseline (R² = 0.326) and the residual-interpolation model (R² = 0.769). The dashed line marks equality.

**Fig 13** Extrapolation-gradient spectrum. Pooled R2 of baseline and hybrid models across six validation schemes ordered by decreasing spatial connectivity (random, latitude blocks, longitude blocks, K-means, leave-one-block-out, environment-space blocks): monotone decay to -0.83 quantifies the interpolation-versus-extrapolation boundary.

**Fig 14** Detectability synthesis. (a) national variance partitioning E/M/E+M; (b) Pinggu n=43 under matched versus over-regularised models; (c) climate transfer (pattern skill vs pooled R2); (d) two-domain optimism gaps (checkerboard family vs gradient cutting).

**Fig 15** Target-semantics diagnostics. (a) Scenario-response fingerprint: perturbing the management reference surface around its published optimum yields diminishing returns to maize N and a penalty to surplus irrigation, a shape compatible with optimised-reference semantics (and, as the collinearity analysis shows, not uniquely diagnostic of it); (b) inter-target agreement at county scale: the interpolated process-model surface B versus the satellite retrieval D on their 22 common grids (Pearson r = 0.46), with the blend target C showing no spatial structure against D (r = -0.01).

**Fig 16** Co-construction bias. (a) two published products disagree (r=0.017, 5,652 cells); (b) the same environmental model "explains" both at R2 near 0.65.

**Fig 17** Intermittent inter-annual agreement (pairwise pattern matrix) and provincial statistical arbitration (NBS survey vs products).

---

## Table S1. Six-step pre-mapping audit protocol, self-assessment of this study

| Step | Check | This study |
|---|---|---|
| i | Target provenance declared; training fit disclosed | All four targets audited; B's training R2=0.99 disclosed; "observed" mislabel corrected |
| ii | Variogram from target field; domain in own range units; block family justified | Pinggu 4.62 km/5.6x; national 462 km/~2x; checkerboard shown inert in both |
| iii | PC1/elevation screened before multi-variable importance | PC1=66%, r=-0.94; SHAP read as elevation proxies |
| iv | Interval width vs decision requirement | Decision-suitability matrix (insurance x / screening ok) |
| v | Sampling-geometry signal ceiling benchmarked before null interpretation | Window sweep + planted-signal power analysis |
| vi | Inter-target agreement audited; statistics arbitrate | r=0.017 alarm; NBS rho=0.893 (RS) vs -0.036 (panel) |

## References

[1] Lobell, D.B.; Roberts, M.J.; Schlenker, W.; Braun, N.; Little, B.B.; Rejesus, R.M.; Hammer, G.L. Greater sensitivity to drought accompanies maize yield increase in the U.S. Midwest. Science 344(6183), 516–519 (2014). https://doi.org/10.1126/science.1251423
[2] Ray, D.K.; Gerber, J.S.; MacDonald, G.K.; West, P.C. Climate variation explains a third of global crop yield variability. Nature Communications 6, 5989 (2015). https://doi.org/10.1038/ncomms6989
[3] van Klompenburg, T.; Kassahun, A.; Catal, C. Crop yield prediction using machine learning: A systematic literature review. Computers and Electronics in Agriculture 177, 105709 (2020). https://doi.org/10.1016/j.compag.2020.105709
[4] Xiao, L.; Wang, G.; Wang, E.; Liu, S.; Chang, J.; Zhang, P.; Zhou, H.; Wei, Y.; Zhang, H.; Zhu, Y.; Shi, Z.; Luo, Z. Spatiotemporal co-optimization of agricultural management practices towards climate-smart crop production. Nature Food 5(1), 59–71 (2024). https://doi.org/10.1038/s43016-023-00891-x
[5] Zhao, Y.; Han, S.; Zheng, J.; Xue, H.; Li, Z.; Meng, Y.; Li, X.; Yang, X.; Li, Z.; Cai, S.; Yang, G. ChinaWheatYield30m: a 30 m annual winter wheat yield dataset from 2016 to 2021 in China. Earth System Science Data 15(9), 4047–4063 (2023). https://doi.org/10.5194/essd-15-4047-2023
[6] Ploton, P.; Mortier, F.; Réjou-Méchain, M.; et al. Spatial validation reveals poor predictive performance of large-scale ecological mapping models. Nature Communications 11, 4540 (2020). https://doi.org/10.1038/s41467-020-18321-y
[7] Meyer, H.; Pebesma, E. Machine learning-based global maps of ecological variables and the challenge of assessing them. Nature Communications 13, 2208 (2022). https://doi.org/10.1038/s41467-022-29838-9
[8] Roberts, D.R.; Bahn, V.; Ciuti, S.; et al. Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. Ecography 40(8), 913–929 (2017). https://doi.org/10.1111/ecog.02881
[9] Wadoux, A.M.J.-C.; Heuvelink, G.B.M.; de Bruin, S.; Brus, D.J. Spatial cross-validation is not the right way to evaluate map accuracy. Ecological Modelling 457, 109692 (2021). https://doi.org/10.1016/j.ecolmodel.2021.109692
[10] Yan, M.; Wang, W.; Zhang, Y.; Guo, H.; Xue, Z.; Wang, X.; Yan, J. Standardizing Benchmarks for Plant Genomic Prediction. Agronomy 16(12), 1131 (2026). https://doi.org/10.3390/agronomy16121131
[11] Yan, J.; Wang, X. Rethinking genomic selection under environmental uncertainty: toward learnable and dynamic environmental representations. Frontiers in Plant Science 17, 1754446 (2026). https://doi.org/10.3389/fpls.2025.1754446
[12] Fick, S.E.; Hijmans, R.J. WorldClim 2: new 1-km spatial resolution climate surfaces for global land areas. International Journal of Climatology 37(12), 4302–4315 (2017). https://doi.org/10.1002/joc.5086
[13] Poggio, L.; de Sousa, L.M.; Batjes, N.H.; et al. SoilGrids 2.0: producing soil information for the globe with quantified spatial uncertainty. SOIL 7(1), 217–240 (2021). https://doi.org/10.5194/soil-7-217-2021
[14] National Bureau of Statistics of China. Announcement on the 2021 summer grain output data (14 July 2021). https://www.stats.gov.cn/sj/zxfb/202302/t20230203_1901149.html
[15] Xiao, L. Data for Spatiotemporal co-optimization of agricultural management practices [dataset]. Figshare (2024). https://doi.org/10.6084/m9.figshare.24471919
[16] Zhao, Y.; Han, S.; Zheng, J.; et al. ChinaWheatYield30m: A 30-m annual winter wheat yield dataset from 2016 to 2021 in China [dataset]. Zenodo (2022). https://doi.org/10.5281/zenodo.7360753

## Declarations

**Funding.** Pending author confirmation.

**Ethics.** This study used public agricultural and environmental data and involved no human or animal subjects.



**Data availability.** The process-model data [15], satellite product [16] and national statistics [14] are available from their original providers. The repository contains a data registry, code and the available supplementary tables. The supplementary index lists the tables included in this revision and records which analyses require additional inputs or source tables.

**Conflicts of interest.** Pending author confirmation.

**Author contributions.** Yucheng Peng contributed to study design, software, data curation, analysis and the initial draft. The full contributor list and supervision roles are pending author confirmation.

## Declaration of generative AI and AI-assisted technologies in the writing process

Codex and Humanizer assisted with wording in this revision. The authors will review the edited text and confirm this declaration before journal submission.
