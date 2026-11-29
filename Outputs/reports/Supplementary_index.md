# Supplementary materials index

## In the repository

- **Table S1** is included in the [English manuscript](../../Paper/Manuscript_v5.0_fulltext.md).
- **Spatial validation and blocking** include the [W14 block-size sensitivity table](../intermediate/w14_dose_response.csv), the [W16 blocking diagnostic](../intermediate/w16_p1_degeneration.csv), and the [cross-validation ledger](../intermediate/CV_LEDGER_CANONICAL.md).
- **Available reproduction inputs** are in the [fold and dependency directory](../repro_package). The [data registry](../../26SP_data_registry.json) lists source information. Obtain public rasters from the original provider.
- **Figure 7** uses the [conformal calibration summary](../intermediate/review_response_conformal.csv) and the [figure script](../../src/s5_figures_main/build_submission_fig07.py).

## Historical tables to recover or rerun

The checked-in revision lacks the original row-level outputs underlying several archived figures and summary values. The links below identify available scripts or figures that can help locate or reproduce those analyses.

| Analysis | Tables to recover or regenerate | Available material |
|---|---|---|
| Regional and small-window validation | `w19_external_validation.csv`, `w19_window_distribution.csv`, `w19_power_analysis_v2.csv`, `w19_finelevel_check.csv` | [Regional script](../../src/s2_model_validation/w19_external_validation.py) · [Power script](../../src/s2_model_validation/w19e_power_v2_finecheck.py) |
| Management and product comparison | `w22_r2_national_EMM.csv`, `w24_r3_target_agreement.csv`, `w26_r4_province_audit.csv`, `w25_r3_dual_target.csv` | [Management script](../../src/s2_model_validation/w22_r3_partition.py) · [Fig. 16](../figures/main/fig16_coconstruction_bias.pdf) · [Fig. 17](../figures/main/fig17_crossyear_arbitration.pdf) |
| National range, interannual comparison and traceability | `w24_r1_national_variogram.csv`, `w26_r1_pattern_matrix.csv`, `w27_r10_number_audit.csv` | [Fig. 17](../figures/main/fig17_crossyear_arbitration.pdf) · [Audit script](../../src/s2_model_validation/w27_r10_audit.py) |

Use the archived values with the scope stated in the manuscript. Resolve the table gaps before making claims of full public reproducibility.
