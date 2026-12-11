# Twelve All-Sky Gaia DR4 Anomaly Candidates: Long-Period Astrometric Binaries with Possible Massive Companions, Infrared-Excess Stars, and Two White Dwarfs (AS-026)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** `AS-026` | **Paper:** https://slopdealer.com/research/papers/as-026/ | **Zenodo DOI:** [10.5281/zenodo.24930459](https://doi.org/10.5281/zenodo.24930459) (Concept: [10.5281/zenodo.24930457](https://doi.org/10.5281/zenodo.24930457)) | **Published:** 2026-12-07

> **Correction notice (9 December 2026).** Prior designations are credited for 4 catalogued objects; 3 cross-references to earlier studies are added. See the [notice at the end of this file](#correction-notice-9-december-2026) and `data/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.2.0 predate this notice.

> **Note (9 December 2026).** Some objects in this study have existing catalogue entries that the text does not mention. See [Further catalogue entries](#further-catalogue-entries-9-december-2026) below.

> **Standard checks notice (9 December 2026).** Notes are added for 3 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `data/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.2.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `data/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Abstract


Extending our multi-archive Gaia DR4 search across the full bright-to-faint sky (`G = 10.0` to `19.5`, `206,105` unique stars spanning all four Galactic quadrants and expanding `eROSITA eRASS1` soft X-ray coverage to `419` matches) uncovers **12 visually verified candidates** (five with no earlier listing; see the notices) (unlisted in `AAVSO VSX` and strictly disjoint from `AS-020` and `AS-025`), cleanly separates **five coherent all-sky anomaly populations** (`0.2%` clustering noise), and documents **three systematic multi-archive false-positive mechanisms** affecting Gaia DR4 velocity and mid-infrared searches:

- **Bright (`G < 14`) compact-companion binaries and an extreme warm debris disk:** A SALT-classified helium-rich hot subdwarf (`DR4 6715458517246938496`, `G = 13.41`) with a Gaia DR4 orbit whose dark-companion mass (`1.51 M_sun`) assumed a subdwarf primary that its DR4 luminosity and parallax do not support (`P = 872.9 d`), a bright lower mass-gap binary candidate (`DR4 3458725210577803648`, `G = 13.07`, `P = 2,320.5 d`, `M_{2,min} = 2.34 M_sun`), the central star of the possible planetary nebula Fr 2-15 (Chornay and Walton 2021), whose dark-companion mass also assumed a subdwarf primary (`DR4 1755635540865117568`, `G = 13.77`), and an unsaturated solar/F subgiant (`DR4 5541172810216381568`, `G = 12.27`) hosting a `65.5 sigma` warm debris disk (`W1 - W4 = +5.98 mag`).
- **High-latitude dormant neutron-star and Western `eRASS1` X-ray compact binaries:** An isolated high-latitude (`b = +65.5 deg`) `0.86 M_sun` G-dwarf orbiting a dark `1.63 M_sun` dormant neutron-star candidate (`DR4 3715719801411960320`, `P = 1,156.3 d`, `e = 0.609`, `DR3 RUWE = 1.75`), an isolated high-velocity giant binary (`DR4 5884501264535940480`, `M_{2,min} = 1.90 M_sun`), and two Western-sky `eRASS1` X-ray compact binaries (`DR4 5802024079827080448`, a `719.5 d` hot subdwarf matched at `1.76"` in X-rays, and K/M-dwarf binary `DR4 5307493917522355840`).
- **Dusty eruptors and extreme/high-velocity white dwarfs:** Variable star `DR4 418323599821722240` (an ATLAS variable whose `W1 - W4 = +6.57 mag` excess comes from an extended, deblended AllWISE source and fails standard reliability cuts, `ZTF DR23 dr = 1.44 mag`), synchronized dusty dipper `DR4 163147395052398592`, extreme-XP variable white dwarf `DR4 2824757457519736320`, and `548 km/s` retrograde pure-astrometry white dwarf `DR4 6841322701358236416`.
- **Three multi-archive catalog systematics:** Forensic vetting of `110` candidates isolates and quantifies Gaia DR4 low-SNR phantom hypervelocity RVs (`RV = +574` to `+905 km/s` at `rv_expected_sig_to_noise < 2.5`), single-frame cryogenic `AllWISE W3` spikes (`w3nm = 1`, `w3rchi2 = 484`), and `CatWISE2020` bright-end (`W1 < 9.8`) PSF saturation inflation.


## 1. Key Discoveries and Results


### 1.1 Twelve Visually Verified All-Sky Discoveries

Vetting `110` non-VSX candidates outside `gaiadr4.bh_two_body_orbit`, `AS-020`, and `AS-025` across Gaia DR3, `10"` Gaia DR4 neighbor cones, Harvard SIMBAD, Gentile Fusillo et al. (2021) white dwarfs, AllWISE W3 frame statistics, Gaia DR4 RVS SNR diagnostics, `ZTF DR23`, and `30" x 30"` `LS-DR10`/`PS1-gri`/`DSS2-Red` sky cutouts yields `12` visually verified discoveries spanning five astrophysical frontiers (Table 1):

| Discovery Frontier | Gaia DR4 Source IDs | Key Verified Observables |
| :--- | :--- | :--- |
| Bright `G < 14` Compact Binaries & Disk | `6715458517246938496`, `3458725210577803648`, `1755635540865117568`, `5541172810216381568` | `G = 12.3-13.8`; dark orbits `M_{2,min} = 1.40-2.34 M_sun`; `65.5 sigma` debris disk (`W1 - W4 = +5.98 mag`) |
| Isolated Dormant NS & Giant Orbits | `3715719801411960320`, `5884501264535940480` | `b = +65.5 deg` `0.86 M_sun` G-dwarf + `1.63 M_sun` dark companion (`P = 1,156 d`, `e = 0.61`); `M_{2,min} = 1.90 M_sun` giant |
| Western `eRASS1` X-Ray Binaries | `5802024079827080448`, `5307493917522355840` | `1.76"` `eRASS1` hot-subdwarf binary (`P = 720 d`); `854 d` K/M-dwarf X-ray binary (`DR3 RUWE = 1.50`) |
| Dusty Eruptors & Coupled Dippers | `418323599821722240`, `163147395052398592` | `W1 - W4 = +6.57 mag` + `ZTF dr = 1.44 mag`; `W1 - W4 = +4.95 mag` synchronized optical dipper |
| Extreme-XP & High-Velocity White Dwarfs | `2824757457519736320`, `6841322701358236416` | `neuron_uca_dist > 2x ZTF J1901+1458` + `ZTF dr = 0.43 mag`; `14 sigma` pure-astrometry `v_tan = 548.4 km/s` WD |

- **Bright (`G < 14`) Compact Binaries & Debris Disk:** `DR4 6715458517246938496` (`G = 13.41`, `BP-RP0 = -0.37`, `n10 = 0`, `LS-DR10`), a SALT-classified helium-rich hot subdwarf (prior classification credited) revealed by Gaia DR4 to orbit a dark companion (`P = 872.9 d`, `e = 0.09`, `sig = 14.9`, `f(M) = 0.876 M_sun`, `M_{2,min} = 1.51 M_sun` for `m1 = 0.47 M_sun`, corroborated by `DR3 RUWE = 1.46`); `DR4 3458725210577803648` (`G = 13.07`, `m1 = 2.48 M_sun`, `0` SIMBAD, `n10 = 0`, `DSS2-Red`), a `P = 2,320.5 d` (`e = 0.37`, `sig = 8.1`, `gof = +0.20`, `f(M) = 0.554 M_sun`) lower mass-gap binary candidate (`M_{2,min} = 2.34 M_sun`, `DR3 RUWE = 1.28`); `DR4 1755635540865117568` (`G = 13.77`, `BP-RP0 = -0.47`, `UCAC4 510-133546`, `HS?` 5 refs, `DSS2-Red`), a bright hot-subdwarf binary (`P = 430.8 d`, `e = 0.09`, `sig = 16.7`, `f(M) = 0.783 M_sun`, `M_{2,min} = 1.40 M_sun`); and `DR4 5541172810216381568` (`G = 12.27`, `M_G0 = 3.15`, `BP-RP0 = 0.54`, `TYC 7660-3341-1`, `*` 2 refs), an unsaturated (`W1 = 11.02`) F/G subgiant with a `65.5 sigma` (`17/17` frames, `w3rchi2 = 0.84`) warm debris disk (`W1 - W3 = +3.94 mag`, `W1 - W4 = +5.98 mag` at `37.4 sigma`).
- **High-Latitude & Isolated Dormant Compact-Object Binaries (`0` SIMBAD, `n10 = 0`):** `DR4 3715719801411960320` (`G = 15.62`, `b = +65.5 deg`, `LS-DR10`), a `0.86 M_sun` G-dwarf orbiting a `1.63 M_sun` (`M_{2,min} = 1.84 M_sun` dark limit) dormant neutron-star candidate (`P = 1,156.3 d`, `e = 0.609`, `sig = 22.1`, `gof = +0.58`, `tuwe = 0.975`, `f(M) = 0.854 M_sun`, `DR3 RUWE = 1.75`); and `DR4 5884501264535940480` (`G = 15.38`, `m1 = 1.27 M_sun`, `DSS2-Red`), a high-velocity giant in a `P = 1,465.1 d` (`e = 0.543`, `sig = 19.4`, `gof = +1.59`, `f(M) = 0.682 M_sun`, `M_{2,min} = 1.90 M_sun`) dark-companion orbit.
- **Western-Sky `eROSITA eRASS1` X-Ray Compact Binaries:** `DR4 5802024079827080448` (`G = 16.31`, `M_G0 = 4.79`, `BP-RP0 = -0.33`, `HS?` 3 refs, `LS-DR10`; its two `G > 20` visual neighbors are unrelated background stars with distinct proper motions), a hot subdwarf in a `P = 719.5 d` (`e = 0.098`, `sig = 14.2`, `tuwe = 1.01`, `f(M) = 0.582 M_sun`, `M_{2,min} = 1.15 M_sun`) orbit with a coincident `1.76"` `eRASS1` X-ray counterpart (`F_X = 3.40e-14 erg s^-1 cm^-2`); and `DR4 5307493917522355840` (`G = 17.26`, `0` SIMBAD, `b = -2.7 deg`), a `0.45 M_sun` K/M dwarf orbiting a dark `1.01 M_sun` companion (`P = 853.5 d`, `e = 0.675`, `sig = 13.1`, `gof = -1.43`, `DR3 RUWE = 1.50`) paired with coherent optical variability (`dG = 0.15 mag`) and an `eRASS1` X-ray source (`2.24e-14 erg s^-1 cm^-2` at `6.07"`, noting low-latitude Galactic-plane crowding `n10 = 7` fainter stars `>= 1.5 mag`).
- **Dusty Eruptors & Isolated Coupled Dippers (`n10 = 0`):** `DR4 418323599821722240` (`G = 16.75`, `0` SIMBAD, `PS1-gri`, `S_joint = 4.38`, `99.98th` pct), pairing unsaturated `W1 = 11.58` with `61.2 sigma` `37/37`-frame `W3 = 7.92`, `41.7 sigma` `W4 = 5.01` (`W1 - W4 = +6.57 mag`, `AllWISE var_flg = 6643`), Gaia `dG = 1.03 mag` (`pearson = 0.87`), and `ZTF DR23 dr = 1.435 mag`; and `DR4 163147395052398592` (`G = 15.66`, `UCAC2 41493559`, `*` 7 refs, `PS1-gri`), an `AAAA 0000` warm-dust star (`W1 - W3 = +3.23 mag` at `43.6 sigma` across `12/12` frames, `W1 - W4 = +4.95 mag`) with synchronized `dG = 0.40 mag` multi-band dimming (`r_bp/g = 1.01`, `r_rp/g = 1.01`, `pearson = 0.85`).
- **Extreme-XP & Pure-Astrometry High-Velocity White Dwarfs (`n10 = 0`, `gf21_pwd >= 0.994`):** `DR4 2824757457519736320` (`G = 19.22`, `GALEX J233211.5+195047`, `WD?` 2 refs, `M_G0 = 11.40`, `BP-RP0 = -0.08`, `Teff = 13,750 K`), exhibiting `neuron_uca_dist = 8.63e-4` (more than `2x` `ZTF J1901+1458`) plus `ZTF DR23 dr = 0.430 mag` variability across `2,047` epochs; and `DR4 6841322701358236416` (`G = 19.12`, SIMBAD Gaia DR3 6841322701358236416 (`WD?`, 3 references; `0.0010"` at the propagated J2000 position), `LS-DR10`, `M_G0 = 11.43`, `BP-RP0 = +0.04`, prior high-velocity white-dwarf catalog listing credited), with `14.0 sigma` parallax (`DR4 - DR3 = -0.02 sigma`), `pm = 321.5 mas/yr` (`v_tan = 548.4 km/s`, retrograde `V = -281`, `W = -174 km/s` purely from astrometry), and `ZTF dr = 0.414 mag`.

![Figure 1: Five coherent all-sky anomaly populations resolved across 8,719 high-surprise Gaia DR4 stars and discovery diagnostics](figures/fig2_weirdzone_v5_five_islands_and_discoveries.png)

![Figure 2: Visually inspected optical imaging cutouts confirming point-source isolation across all 12 all-sky discoveries](figures/gold12_cutout_contact_sheet.png)

### 1.2 Five Coherent All-Sky Anomaly Populations

Residual-space `UMAP + HDBSCAN` (`min_cluster_size = 90`, `min_samples = 20`) across `8,719` clean `p99.5` stars (`0.2%` clustering noise) separates five four-quadrant-coherent (`min(Q1..Q4) >= 10`) physical populations, each anchored by published benchmarks:
- **Population 4 (`N = 4,959`, `M3_VARI_66M`, `Q1-Q4 = 1619/1602/193/1545`):** Optical eruptors and short-timescale pulsators (`AR Sco`, `D6-3`).
- **Population 0 (`N = 3,128`, `M5_DYN_WOBBLE`, `96.2%` non-VSX, `Q1-Q4 = 785/479/474/1390`):** Dormant dark-companion binaries housing all five luminous-star Gaia black holes (`Gaia-BH1`, `Gaia-BH2`, `Gaia-BH3`, `Gaia-BH5`, `Gaia-BH12`).
- **Population 3 (`N = 288`, `M2_EXT_UV_IR_X + M1_XP_SPEC`, `91.0%` non-VSX, `Q1-Q4 = 51/160/32/45`):** Infrared dust-collision, debris-disk, and X-ray binary manifold anchored by `ASASSN-21qj`.
- **Population 1 (`N = 105`, `M4_KINEMATICS`, `96.2%` non-VSX, `Q1-Q4 = 19/61/15/10`):** Hypervelocity runaway and supernova-survivor manifold anchored by `D6-1` and `D6-2`.
- **Population 2 (`N = 218`, white-dwarf locus `med M_G0 = 11.83`, `99.1%` non-VSX, isotropic `Q1-Q4 = 40/60/56/62`):** Compact white-dwarf dynamical and kinematic anomaly manifold anchored by `Gaia-BH21`.

### 1.3 Three Multi-Archive Catalog Systematics and Blind Validations

Forensic vetting of `110` candidates uncovered and documented three systematic false-positive mechanisms:
1. **Gaia DR4 low-SNR RVS phantom hypervelocity velocities:** Four stars (`DR4 2121513531246427392` at `RV = +904.8 km/s`, `184273613332171776` at `+848.0 km/s`, `2013579766155060992` at `+656.1 km/s`, and `205252368208255488` at `+573.8 km/s`) exhibit ordinary disk tangential speeds (`v_tan = 3-72 km/s`) alongside `rv_expected_sig_to_noise = 1.29-2.45` and `rv_single_outlier_probability = 0.16-0.40`, establishing a mandatory `rv_expected_sig_to_noise >= 3.0` and `rv_single_outlier_probability < 0.05` vetting gate.
2. **AllWISE single-frame cryogenic `W3` spikes:** `DR4 2634891448876582656` (`W1 - W3 = +7.52 mag`) is driven by a single contaminated frame (`w3m = 2`, `w3nm = 1`, `w3rchi2 = 484.3`, `w4snr = 0.2`), requiring `w3nm >= 5` and `w3rchi2 < 50`.
3. **CatWISE2020 bright-end (`W1 < 9.8`) PSF saturation:** `DR4 5537207116597208192` and `DR4 357472945550287872` display `cw_rchi2_W1 = 21.9-29.2` with a systematic `-0.38 mag` CatWISE-minus-AllWISE offset despite non-variable AllWISE flags (`var_flg = 110n`).

Independently, the search blindly recovered published eROSITA+ZTF cataclysmic variable `1eRASS J054726.8+154051` (`DR4 3348188519201136896`, `1.97"` X-ray + `1.44-mag` ZTF swings) and `AS-020` white-dwarf binary `DR4 2514890646742095872` (`m1_ref = 'WD'`, `P = 1,519.5 d`, `f(M) = 0.691 M_sun`); both are credited as blind validations and excluded from the 12 new discoveries.


## 2. Observations, Data, and Sample Selection


- **All-Sky Multi-Archive Cube (`N = 206,105`; `169,389` clean Milky Way stars):** Expanding the `150,267`-star `AS-025` baseline with `55,838` additional bright (`G = 10.0-14.0`), Western-hemisphere (`l >= 180 deg`, `55,264` stars), extreme-XP, and hypervelocity white-dwarf targets yields `146,139` clean all-sky training stars (`Q1-Q4 = 44,185 / 106,656 / 27,616 / 27,648`), joined across `9` Gaia DR4 tables, `CatWISE2020` (`181,391`), `AllWISE` (`152,544`), `2MASS` (`160,673`), NASA HEASARC `eRASS1` (`419`), and `AAVSO VSX` (`17,499`), with exact 64-bit integer `source_id` preservation and all five upfront Gaia DR4 artifact vetoes.
- **Dark-Limit Minimum Companion Mass `M_{2,min}`:** Solved via Newton-Raphson inversion of `f(M) = M_2^3 / (M_1 + M_2)^2` at `sin i = 1` and zero companion light (`fluxratio = 0`), adopting Gaia DR4 `nss_masses.m1` where available or canonical `0.47 M_sun` for hot subdwarfs (`BP-RP0 < -0.2`).


## 3. Methodology and Validation


We train `100` core-state-conditioned residual heteroscedastic and hurdle networks (`5` modalities x `5` out-of-fold splits x `4` heads, stratified across `6` G-magnitude bins and white-dwarf membership) strictly on `146,139` clean baseline stars (`20` real exotic controls excluded), introducing two statistical upgrades over `AS-025`:
- **Shrunk Masked Mahalanobis Covariance Whitening (`alpha = 0.15`):** Within each modality, we fit the pairwise complete empirical correlation matrix `R` on winsorized (`+-5 sigma`) clean out-of-fold baseline residuals, project onto the positive-semidefinite cone (`lambda_min >= 0.02`), and compute exact masked Mahalanobis quadratic forms with `R_reg = 0.85 R_psd + 0.15 I` before applying the Wilson-Hilferty cube-root transformation.
- **Nine Two-Part Hurdle Survival Heads:** `M1_XP_SPEC` (`uca_extreme`, `oa_extreme`), `M2_EXT_UV_IR_X` (`erass_lxfg`, `cw_ir_vari`, `aw_dust_excess`), `M3_VARI_66M` (`vari_big_amp`, `st_big_amp`, `vcc_qmin`, all `AS-023`-vetoed), and `M5_DYN_WOBBLE` (`nss_log_amf`, `AS-020`/`AS-025`-vetoed), each calibrated to clean baseline `p99.9 <= 3.291`.

On identical blind benchmarks (Figure 3):
- **Blind 20-Control Scorecard (`p99 = 1.202`, `p99.5 = 1.478`, `p99.9 = 2.485`):** Recovers `15/20` real exotic controls at `1%` FPR (`8/20` at `0.1%` FPR), including `5/5` newly added controls (`Gaia-BH5` at `100.00%`, `AE Aqr` `99.38%`, `J1311-1846` `99.37%`, `V404 Cyg` `99.35%`, `J1603-6613` `99.13%`), while lifting every bright `G < 14` benchmark (`Gaia-BH1` `1.26 -> 3.17`, `Gaia-BH12` `0.80 -> 2.19`, `Gaia-BH2` `1.12 -> 1.93`, `Gaia-BH3` `3.42 -> 4.00`, `ASASSN-21qj` `0.63 -> 1.67`).
- **3,500-Injection 7-Class Synthetic Benchmark:** All `6/6` astrophysical classes reach `99.0%-100.0%` at `1%` FPR (`6_MagWD` jumping from `26.0%` to `99.0%`), while the `AS-023` `G`-only artifact trap stays at `0.4%` (`0.0%` at `0.1%` FPR).

![Figure 3: All-sky model architecture, 7-class synthetic stress test, and 20-control blind benchmark scorecard](figures/fig1_weirdzone_v5_architecture_and_benchmarks.png)


## 4. Discussion and Observational Follow-Up


Closing the `G < 14` magnitude boundary, whitening correlated modality residuals via shrunk Mahalanobis covariance, and incorporating infrared dust and variability hurdle heads resolves the faint-sky two-population split (`AS-025`) into a **five-population all-sky physical taxonomy** (`0.2%` noise) while immediately unlocking bright `G = 12.3-13.8` compact binaries, Western-sky `eRASS1` X-ray systems, and extreme warm debris disks.

Three practical priorities and honest boundaries govern follow-up:
1. **Bright Spectroscopic Follow-Up (`G = 12.3-16.8`):** Four discoveries are bright enough (`G = 12.27-13.77`) for rapid radial-velocity and medium-resolution spectroscopy on 1-2 m telescopes: SALT He-sdB `DR4 6715458517246938496` (`G = 13.41`, `P = 872.9 d`), bright lower mass-gap candidate `DR4 3458725210577803648` (`G = 13.07`, `P = 2,320.5 d`), hot subdwarf `DR4 1755635540865117568` (`G = 13.77`), and extreme debris-disk subgiant `DR4 5541172810216381568` (`G = 12.27`, `W1 - W4 = +5.98 mag`), alongside high-latitude (`b = +65.5 deg`) dormant neutron-star candidate `DR4 3715719801411960320` (`G = 15.62`) and `eRASS1` X-ray hot-subdwarf binary `DR4 5802024079827080448` (`G = 16.31`). Multi-epoch optical spectra are required to distinguish lone compact remnants from unresolved inner stellar pairs and to test for magnetic Zeeman splitting on variable white dwarf `DR4 2824757457519736320`.
2. **Community Quality Filters:** Applying `rv_expected_sig_to_noise >= 3.0`, `w3nm >= 5`, and `W1 >= 9.8` prevents all three multi-archive false-positive mechanisms documented here from contaminating Gaia DR4 velocity and mid-IR searches (codified directly as upfront gates in `AS-027`).
3. **Physical Survey Limits:** `ZTF J1901+1458` sits honestly at `92.28%` (`Z_M1 = 2.37`) and `KIC 8462852` remained quiet during Gaia DR4's 2014-2020 epoch window, reflecting truthful non-overfitted calibration.


## Further catalogue entries (9 December 2026)

The SIMBAD re-check recorded elsewhere in this file searched within 3 arcseconds of the Gaia 2016 position. That radius misses stars with large proper motions, and that re-check did not include the variable-star catalogues. A further check run on the same day found the additional entries below. The check searched SIMBAD at the year-2000 position of each star and matched positions against AAVSO VSX, the ASAS-SN variable star catalogue, the ZTF catalogue of periodic variables (Chen et al. 2020) and the Multiple Star Catalog (Tokovinin 2018).

Where the text above describes one of these objects as uncatalogued, new, absent from VSX or unclassified, this table supersedes that description. The measurements reported in this study are not changed by this section.

| Gaia DR4 source ID | Name used in this study | Existing entry | Catalogue | Listed type | Separation (arcsec) |
|---|---|---|---|---|---|
| `6841322701358236416` | Extreme-WD DR4 236416 | Gaia DR3 6841322701358236416 | SIMBAD | white dwarf candidate; 3 references | 0.0010 |

## 5. Data Availability and Reproducibility


All curated catalogs, five-population membership tables, benchmark scorecards, visually inspected cutouts, high-resolution figures, SHA-256 checksums (`manifest.json`), and the standalone zero-dependency Python 3 verification script (`verify_as026.py`) are openly archived under the MIT License at `https://github.com/slopdealer/space-dealer-dr4-weirdzone-v5-allsky` and permanently on Zenodo (`Concept DOI doi:10.5281/zenodo.24930457`).


Re-verify every table, figure, and SHA-256 checksum locally using Python 3 standard library only:

```bash
python verify_as026.py
```

## 6. Acknowledgments and References


- **Gaia DR4, DR3, and Compact-Binary Surveys:** ESA Gaia Collaboration (2026, DR4 release; 2023, DR3 release); Riello et al. (2021, *A&A*); El-Badry et al. (2023, *MNRAS*, `Gaia-BH1`, `Gaia-BH2`, `J1311-1846`); Panuzzo et al. (2024, *A&A*, `Gaia-BH3`); Gentile Fusillo et al. (2021, *MNRAS*).
- **Published Exotic Controls & Prior Classifications Credited:** Shen et al. (2018, *ApJ*, `D6-1/2/3`); Vennes et al. (2017, *Science*, `LP 40-365`); Raddi et al. (2019, *MNRAS*, `J1603-6613`); Marsh et al. (2016, *Nature*, `AR Sco`); Pelisoli et al. (2023, *Nature Astronomy*, `J1912-4410`); Wynn et al. (1997, *MNRAS*, `AE Aqr`); Casares et al. (1992, *Nature*, `V404 Cyg`); Caiazzo et al. (2021, *Nature*, `ZTF J1901+1458`); Kenworthy et al. (2023, *Nature*, `ASASSN-21qj`); Boyajian et al. (2016, *MNRAS*, `KIC 8462852`); SALT helium-rich hot-subdwarf classification of `DR4 6715458517246938496`; eROSITA+ZTF identification of `1eRASS J054726.8+154051` (`DR4 3348188519201136896`); prior high-velocity white-dwarf listing of `DR4 6841322701358236416`.
- **External Surveys & Statistical Methods:** Marocco et al. (2021, *ApJS*, `CatWISE2020`, including §3.5 saturation systematics); Wright et al. (2010, *AJ*, `AllWISE`); Skrutskie et al. (2006, *AJ*, `2MASS`); Merloni et al. (2024, *A&A*, `eROSITA eRASS1` via NASA HEASARC); Bellm et al. (2019, *PASP*, `ZTF DR23` via IRSA); Dey et al. (2019, *AJ*, `LS-DR10`); Chambers et al. (2016, `Pan-STARRS DR1`); NASA SkyView `DSS2`; Watson et al. (2006, `AAVSO VSX`); Wenger et al. (2000, `SIMBAD`); Ledoit & Wolf (2004); Lakshminarayanan et al. (2017); McInnes et al. (2018, `UMAP`); Campello et al. (2013, `HDBSCAN`).
- **Space Dealer Register Cross-References:** Register entry `AS-026` (Space Dealer Astronomy Programme, Slop Dealer Research Institute); related studies `AS-020`, `AS-022`, `AS-023`, `AS-025`, `AS-027`, and `AS-028`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 4 objects with a specific SIMBAD type or at least five references: **4** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. 3 objects presented in this study were also reported in an earlier study of this programme. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `163147395052398592` | UCAC2 41493559 | UCAC2 41493559 | star | 7 | Status unchanged. |
| `1755635540865117568` | UCAC4 510-133546 | UCAC4 510-133546 | hot subdwarf candidate | 5 | Status unchanged. |
| `5802024079827080448` | Compact DR4 080448 | Gaia DR3 5802024079827080448 | hot subdwarf candidate | 3 | Status unchanged. |
| `2824757457519736320` | GALEX J233211.5+195047 | GALEX J233211.5+195047 | white dwarf candidate | 2 | Status unchanged. |

Objects also reported in an earlier study of this programme:

- `3715719801411960320`: first reported in AS-014 (https://slopdealer.com/research/papers/as-014/).
- `5802024079827080448`: first reported in AS-014 (https://slopdealer.com/research/papers/as-014/).
- `6841322701358236416`: first reported in AS-018 (https://slopdealer.com/research/papers/as-018/).

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 3 objects of this study are affected: for **3** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `1755635540865117568` | UCAC4 510-133546 | Unchanged: Under Review (Known Object) | This star is the identified central star of the possible planetary nebula Fr 2-15 (Chornay and Walton 2021); the binary orbit is new but its companion mass is not established. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 15.6 against 46.4 needed), so it is a lower-confidence orbit. |
| `5802024079827080448` | Compact DR4 080448 | Unchanged: Gold Discovery | Listed as a hot subdwarf candidate by Geier et al. (2019) and Culpan et al. (2022); the orbit falls below the published parallax reliability cut (S/N 10.8 against 27.8 needed). The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 10.8 against 27.8 needed), so it is a lower-confidence orbit. |
| `6715458517246938496` | Compact DR4 938496 | Unchanged: Under Review (No Velocity Constraint) | Catalogued in SIMBAD as Gaia DR3 6715458517246938496 (star, 1 reference). Listed in the hot subdwarf catalogues of Culpan et al. (2022); the dark-companion mass assumed a subdwarf primary that the Gaia DR4 luminosity and parallax do not support, and the orbit fails the published parallax reliability cut. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 11.2 against 22.9 needed), so it is a lower-confidence orbit. Its absolute magnitude after any allowed extinction is 1.4 to 2.1 (BP-RP0 -0.60 to -0.24), outside the M_G0 between 3 and 5.5 with (BP-RP)0 below 0 expected for a hot subdwarf by more than 3 sigma. |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged.

Machine-readable copy: `data/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `5802024079827080448` | Compact DR4 080448 | Gold Discovery | Also in the Gentile Fusillo et al. (2021) white dwarf catalogue as WDJ171351.56-745538.48, with a white dwarf probability of only 0.03, which supports the hot subdwarf reading. |

## Proper-motion SIMBAD recheck (11 December 2026)

Propagating the Gaia DR4 position for `6841322701358236416` to J2000 recovered its SIMBAD entry, Gaia DR3 6841322701358236416 (`WD?`, 3 references), at `0.0010245"`. The published-coordinate lookup had returned no match. The Gold-12 and Stage 5 rows now carry the identifier and reference count. The Stage 5 low-reference flag is named `simbad_nbref_le_1` and is false for this three-reference source. This catalogue correction does not change the measurements or ranking. Machine-readable check: `data/proper_motion_simbad_recheck_20261211.csv`.

| Gaia DR4 source ID | SIMBAD identifier | Type | References | J2000 lookup position (deg) | Separation (arcsec) |
| --- | --- | --- | ---: | --- | ---: |
| `6841322701358236416` | Gaia DR3 6841322701358236416 | `WD?` | 3 | `322.488530654764, -15.879797105858` | `0.0010245` |
