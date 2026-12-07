# Twelve All-Sky Gaia DR4 Multi-Frontier Discoveries: Dormant Neutron-Star Binaries, Western eRASS1 X-Ray Companions, Five Weird Islands, and Three Artifact Traps (`AS-026`)

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** `AS-026` | **Live Paper:** https://slopdealer.com/research/papers/as-026/ | **Date:** December 7, 2026

## Plain Summary: What We Found

Opening our Gaia DR4 multi-wavelength search across the entire bright-to-faint sky (`G = 10.0` to `19.5`, `206,105` unique stars spanning all four Galactic quadrants and more than doubling Western-sky `eROSITA eRASS1` X-ray coverage to `419` matches) uncovers **12 visually verified brand-new discoveries** (strictly non-VSX and zero overlap with `AS-020` or `AS-025`), cleanly maps **five coherent all-sky Weird Islands**, and exposes **three Day-4 multi-archive artifact traps** that every Gaia DR4 search needs to guard against:

- **High-latitude dormant neutron-star and bright mass-gap binary candidates:** An isolated G-dwarf high above the Galactic plane (`DR4 3715719801411960320`, `b = +65.5 deg`) orbiting a dark `1.63 M_sun` companion (`P = 1,156 d, e = 0.609, DR3 RUWE = 1.75`), a bright `G = 13.07` lower mass-gap binary (`DR4 3458725210577803648`, `M_{2,min} = 2.34 M_sun`), two bright hot-subdwarf dark binaries (`DR4 6715458517246938496` and `DR4 1755635540865117568`), and a high-velocity giant binary (`DR4 5884501264535940480`).
- **Western-sky `eROSITA eRASS1` X-ray compact binaries:** Hot subdwarf `DR4 5802024079827080448` (`P = 720 d`, `M_{2,min} = 1.15 M_sun`) matched within `1.76"` of a soft X-ray source, plus variable K/M-dwarf orbit `DR4 5307493917522355840`.
- **Extreme warm debris disks, dusty eruptors, and a `548 km/s` white dwarf:** Bright solar/F subgiant `DR4 5541172810216381568` (`G = 12.27`, `65.5 sigma` warm disk `W1 - W4 = +5.98 mag`), triple-signal dusty eruptor `DR4 418323599821722240` (`ZTF dr = 1.44 mag`, `W1 - W4 = +6.57 mag`), synchronized dipper `DR4 163147395052398592`, extreme-XP variable white dwarf `DR4 2824757457519736320`, and retrograde pure-astrometry runaway white dwarf `DR4 6841322701358236416` (`v_tan = 548 km/s`).
- **Three community-wide Day-4 artifact traps:** Forensic vetting of `110` candidates caught and documented low-SNR Gaia DR4 phantom hypervelocity radial velocities (`RV = +574` to `+905 km/s` at `SNR < 2.5`), single-frame cryogenic `AllWISE W3` asteroid/cosmic-ray spikes (`w3nm = 1`), and `CatWISE2020` bright-end (`W1 < 9.8`) PSF saturation inflation.

---

## Key Discoveries & Figures

| Discovery Frontier | Highlight Gaia DR4 IDs | Key Verified Observables |
| :--- | :--- | :--- |
| **Bright `G < 14` Compact Binaries & Disk** | `6715458517246938496`, `3458725210577803648`, `1755635540865117568`, `5541172810216381568` | Bright `G = 12.3-13.8`; dark orbits `M_{2,min} = 1.40-2.34 M_sun`; `65.5 sigma` debris disk (`W1 - W4 = +5.98`) |
| **Isolated Dormant NS & Giant Orbits** | `3715719801411960320`, `5884501264535940480` | `b = +65.5 deg` `0.86 M_sun` G-dwarf + `1.63 M_sun` dark companion (`P = 1,156 d, e = 0.61`); `M_{2,min} = 1.90 M_sun` giant |
| **Western `eRASS1` X-Ray Binaries** | `5802024079827080448`, `5307493917522355840` | `1.76"` eRASS1 X-ray hot-subdwarf binary (`P = 720 d`); `854 d` K/M-dwarf X-ray binary (`DR3 RUWE = 1.50`) |
| **Dusty Eruptors & Coupled Dippers** | `418323599821722240`, `163147395052398592` | `W1 - W4 = +6.57 mag` + `ZTF dr = 1.44 mag` (`S = 4.38`); `W1 - W4 = +4.95` synchronized optical dipper |
| **Extreme-XP & `548 km/s` White Dwarfs** | `2824757457519736320`, `6841322701358236416` | `neuron_uca_dist > 2x ZTF J1901+1458` + `ZTF dr = 0.43 mag`; `14 sigma` pure-astrometry `v_tan = 548.4 km/s` WD |

![AS-026 Five Coherent All-Sky Weird Islands and 12 Discoveries](figures/fig2_weirdzone_v5_five_islands_and_discoveries.png)

![AS-026 Gold 12 Visually Verified Optical Cutout Contact Sheet](figures/gold12_cutout_contact_sheet.png)

---

## Method & Validation

These discoveries were isolated using WeirdZone v5 (`100` core-conditioned GPU networks trained across `146,139` clean bright-to-faint baseline stars, `G = 10.0-19.5`), adding two key statistical upgrades over `AS-025`:
- **Shrunk masked Mahalanobis covariance whitening (`alpha = 0.15`):** Eliminates correlated-feature chi-squared blowup across 17 Gaia XP colors and 8 kinematic components.
- **Nine independently calibrated two-part hurdle survival heads:** Adds spectral (`uca_extreme`, `oa_extreme`) and infrared (`cw_ir_vari`, `aw_dust_excess`) hurdles alongside X-ray, optical variability, and clean astrometric mass function.

On identical blind benchmarks (zero control labels in training):
- **Blind real exotic controls:** Recovers `15/20` at `1%` FPR (`5/5` brand-new controls led by `Gaia-BH5` at `100.00%`), while lifting every bright `G < 14` benchmark (`Gaia-BH1` `1.26 -> 3.17`, `Gaia-BH12` `0.80 -> 2.19`, `ASASSN-21qj` `0.63 -> 1.67`).
- **Verbatim 7-class synthetic stress test (`3,500` injections):** All `6/6` astrophysical classes hit `99.0%-100.0%` at `1%` FPR (`6_MagWD` leaping `26.0% -> 99.0%`), while the `AS-023` artifact trap remains at `0.0%` at `0.1%` FPR.
- **Five coherent Weird Islands (`8,719` clean `p99.5` stars, `0.2%` noise):** Separates optical eruptors (`AR Sco`), dormant dark binaries (`Gaia-BH1/2/3/5/12`), IR-dust/X-ray systems (`ASASSN-21qj`), hypervelocity runaways (`D6-1/2`), and compact white-dwarf anomalies (`Gaia-BH21`).

![AS-026 Architecture, Synthetic Stress Test, and 20-Control Benchmark](figures/fig1_weirdzone_v5_architecture_and_benchmarks.png)

---

## Reproduce & Verify

Run the standalone zero-dependency Python 3 verifier to check every CSV/JSON metric, figure, and SHA-256 checksum in `manifest.json`:

```bash
python verify_as026.py
```

Expected output: `AS-026 VERIFIER RESULT: 16/16 PASS`.

---

## What Comes Next & How to Follow Up

Four of our 12 discoveries are bright (`G = 12.27-13.77`) and immediately accessible to 1-2 m telescopes for radial-velocity and medium-resolution spectroscopy: `DR4 6715458517246938496`, `DR4 3458725210577803648`, `DR4 1755635540865117568`, and extreme warm-disk subgiant `DR4 5541172810216381568`, alongside high-latitude neutron-star candidate `DR4 3715719801411960320` (`G = 15.62`) and `eRASS1` X-ray binary `DR4 5802024079827080448` (`G = 16.31`). As with all astrometric orbits, optical spectra are needed to separate lone compact remnants from faint unresolved inner stellar pairs and to test for magnetic Zeeman splitting on white dwarf `DR4 2824757457519736320`.

The three Day-4 multi-archive artifact traps documented here (`rv_expected_sig_to_noise < 3`, `w3nm < 5`, and `W1 < 9.8` CatWISE saturation) also provide ready-to-use quality filters for any Gaia DR4 survey. For full details and attributions, see the live paper at [slopdealer.com/research/papers/as-026](https://slopdealer.com/research/papers/as-026/) and follow-up million-star study `AS-027`.
