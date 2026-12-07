# AS-026: WeirdZone v5 All-Sky Gaia DR4 Mahalanobis and Multi-Hurdle Anomaly Engine

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)
**Date:** 2026-12-07
**Study ID:** AS-026

## Overview

WeirdZone v5 expands our Gaia DR4 multi-wavelength anomaly detection manifold across the full sky (`206,105` unique stars, `169,389` clean Milky Way stars spanning `G = 10.0` to `19.5` across all four Galactic quadrants, including `55,264` Western-hemisphere eRASS1 stars and `146,139` clean baseline training stars).

Three architectural upgrades resolve every boundary identified in WeirdZone v4 (`AS-025`):

1. **Unified All-Sky Bright-to-Faint Baseline (`G = 10.0-19.5`):** Eliminates the `G < 14` out-of-domain cliff, driving blind recovery gains on `Gaia-BH1` (`S_joint 1.26 -> 3.17`, `99.95th` pct), `Gaia-BH12` (`0.80 -> 2.19`), `Gaia-BH2` (`1.12 -> 1.93`), `Gaia-BH3` (`3.42 -> 4.00`), and `ASASSN-21qj` (`0.63 -> 1.67`), while recovering `5/5` brand-new blind controls (`Gaia-BH5`, `AE Aqr`, `J1311-1846`, `V404 Cyg`, `J1603-6613`) for `15/20` overall at `1%` FPR.
2. **Shrunk Masked Mahalanobis Covariance Whitening (`alpha = 0.15`):** Removes correlated-feature chi-squared inflation across 17 Gaia XP colors and 8 kinematic components.
3. **Nine Independent Two-Part Hurdle Survival Heads:** Adds `uca_extreme` and `oa_extreme` (`M1_XP_SPEC`) plus `cw_ir_vari` and `aw_dust_excess` (`M2_EXT_UV_IR_X`) alongside `erass_lxfg`, `vari_big_amp`, `st_big_amp`, `vcc_qmin`, and `nss_log_amf`. On the identical 7-class synthetic benchmark (`3,500` injections), all 6 astrophysical archetypes reach `99.0%-100.0%` recovery at `1%` FPR (`6_MagWD` jumps `26.0% -> 99.0%`; `4_WDPulsar` jumps `40.6% -> 100.0%` at `0.1%` FPR; `3_DustCollision` jumps `82.4% -> 100.0%`) while the `AS-023` artifact trap stays at `0.4%` (`0.0%` at `0.1%` FPR).

Residual-space UMAP+HDBSCAN (`8,719` clean `p99.5` stars, `0.2%` noise) separates **5 coherent all-sky Weird Islands** anchored by published exotics (`AR Sco`/`D6-3`, `Gaia-BH1/2/3/5/12`, `ASASSN-21qj`, `D6-1/2`, and `Gaia-BH21`). Multi-archive forensic vetting across `110` brand-new non-VSX candidates isolates **12 visually verified brand-new discoveries** (strictly zero overlap with `AS-020` and `AS-025`) and documents three additional Day-4 multi-archive artifact traps (`rv_expected_sig_to_noise < 2.5` phantom DR4 RVS velocities, `w3nm = 1` AllWISE W3 single-frame spikes, and `W1 < 9.8` CatWISE PSF saturation inflation).

## Verification

Run the standalone zero-dependency Python 3 verifier:

```bash
python verify_as026.py
```

Expected output: `AS-026 VERIFIER RESULT: 16/16 PASS`.
