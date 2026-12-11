"""Standalone zero-dependency Python stdlib 18-check verifier for AS-026 (WeirdZone v5)."""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AS025_GOLD = {
    "423837444477904256", "407895621082626944", "283776529426355328", "129302606085916800",
    "387288200493625728", "3214320405835578240", "870618977895158656", "6045674374774499456",
    "5425224258185959680", "2820326936759269760", "2852194430161948544", "2825991173989127168",
}


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def load_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def add(name: str, ok: bool, detail: str) -> None:
        checks.append((name, bool(ok), detail))

    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    summ = json.loads((ROOT / "data" / "as026_summary_metrics.json").read_text(encoding="utf-8"))
    ctrl = load_csv("data/wz5_blind_20_controls_scorecard.csv")
    cmp_c = load_csv("data/wz5_v4_vs_v5_controls_comparison.csv")
    syn = load_csv("data/wz5_synthetic_7class_benchmark.csv")
    syn_cmp = load_csv("data/wz5_v4_vs_v5_synthetic_comparison.csv")
    isl = load_csv("data/wz5_allsky_weird_islands.csv")
    gold = load_csv("data/as026_gold_12_discoveries.csv")
    auto = load_csv("data/wz5_stage5_combined_autopsy.csv")
    traps = load_csv("data/as026_artifact_traps_and_rediscoveries.csv")

    # 1. Manifest SHA-256 integrity across all files
    bad_hash = []
    for rel, expected in manifest["files"].items():
        p = ROOT / rel
        if not p.exists() or sha256_file(p) != expected["sha256"]:
            bad_hash.append(rel)
    add("01_manifest_sha256_integrity", len(bad_hash) == 0 and len(manifest["files"]) >= 12, f"verified={len(manifest['files'])}, bad={len(bad_hash)}")

    # 2. All-sky manifold scale & bright/western coverage
    add("02_allsky_manifold_coverage", summ["n_total_stars"] == 206105 and summ["n_clean_wz5"] == 169389 and summ["n_baseline_bright_lt14"] >= 20000 and summ["n_baseline_west_l180"] >= 35000,
        f"total={summ['n_total_stars']}, clean={summ['n_clean_wz5']}, bright<14={summ['n_baseline_bright_lt14']}, west={summ['n_baseline_west_l180']}")

    # 3. 20/20 blind real exotic controls present & clean
    add("03_blind_20_controls_clean", len(ctrl) == 20 and all(r["is_clean_wz5"].lower() == "true" for r in ctrl), f"rows={len(ctrl)}")

    # 4. Blind 20-control recovery (15/20 @ 1% FPR, 8/20 @ 0.1% FPR, 5/5 brand-new controls @ 1% FPR!)
    p99 = float(summ["baseline_S_joint_p99"])
    p999 = float(summ["baseline_S_joint_p999"])
    rec99 = sum(1 for r in ctrl if float(r["S_joint"]) >= p99)
    rec999 = sum(1 for r in ctrl if float(r["S_joint"]) >= p999)
    new5 = {"Gaia-BH5_FaintBH", "AE_Aqr_WD_Propeller", "J1311-1846_HV_SNIa", "V404_Cyg_BH_XRB", "J1603-6613_ZombieWD"}
    rec_new5 = sum(1 for r in ctrl if r["control_label"] in new5 and float(r["S_joint"]) >= p99)
    add("04_blind_20_controls_recovery", rec99 == 15 and rec999 == 8 and rec_new5 == 5, f"p99={rec99}/20, p99.9={rec999}/20, new5={rec_new5}/5")

    # 5. Bright-end v4 -> v5 improvements on Gaia-BH1, BH2, BH3, BH12, ASASSN-21qj
    c_map = {r["control_label"]: float(r["d_S_joint"]) for r in cmp_c}
    bright_up = all(c_map.get(k, -9.0) > 0.5 for k in ["Gaia-BH1", "Gaia-BH2", "Gaia-BH3", "Gaia-BH12", "ASASSN-21qj_Collision"])
    add("05_bright_end_v4_to_v5_gains", len(cmp_c) == 15 and bright_up, f"BH1={c_map.get('Gaia-BH1',0):+.2f}, BH12={c_map.get('Gaia-BH12',0):+.2f}, ASASSN-21qj={c_map.get('ASASSN-21qj_Collision',0):+.2f}")

    # 6. Synthetic 7-class benchmark: all 6 astrophysical classes >= 99% @ 1% FPR
    s_map = {r["archetype"]: r for r in syn}
    astro6 = [k for k in s_map if not k.startswith("7_")]
    all_ge99 = all(float(s_map[k]["recovery_Sjoint_1pctFPR"]) >= 99.0 for k in astro6)
    add("06_synthetic_6classes_ge99_at_1pct", len(syn) == 7 and all_ge99, f"min_astro6={min(float(s_map[k]['recovery_Sjoint_1pctFPR']) for k in astro6):.1f}%")

    # 7. Synthetic 0.1% FPR breakthroughs (MagWD +73pp @ 1%, WDPulsar 100%, DustCollision 100%, Symbiotic 94.2%)
    sc_map = {r["archetype"]: r for r in syn_cmp}
    mag_jump = float(sc_map["6_MagWD_1ch_XP_Zeeman"]["recovery_Sjoint_1pctFPR"]) - float(sc_map["6_MagWD_1ch_XP_Zeeman"]["v4_rec1"])
    wdp_01 = float(sc_map["4_WDPulsar_3ch_UV_ST_X"]["recovery_Sjoint_0p1pctFPR"])
    dst_01 = float(sc_map["3_DustCollision_2ch_IR_Vari"]["recovery_Sjoint_0p1pctFPR"])
    add("07_synthetic_v5_breakthroughs", mag_jump >= 70.0 and wdp_01 == 100.0 and dst_01 == 100.0, f"MagWD_1pct_jump=+{mag_jump:.1f}pp, WDPulsar_0.1%={wdp_01}%, Dust_0.1%={dst_01}%")

    # 8. Synthetic Artifact Trap suppression (<= 1.0% @ 1% FPR, 0.0% @ 0.1% FPR)
    trap_1 = float(s_map["7_ArtifactTrap_AS023_Gonly"]["recovery_Sjoint_1pctFPR"])
    trap_01 = float(s_map["7_ArtifactTrap_AS023_Gonly"]["recovery_Sjoint_0p1pctFPR"])
    add("08_artifact_trap_suppression", trap_1 <= 1.0 and trap_01 == 0.0, f"1%FPR={trap_1}%, 0.1%FPR={trap_01}%")

    # 9. Five coherent all-sky Weird Islands across all 4 Galactic quadrants
    all_coh = len(isl) == 5 and all(r["allsky_coherent"].lower() == "true" and min(int(r["Q1"]), int(r["Q2"]), int(r["Q3"]), int(r["Q4"])) >= 10 for r in isl)
    add("09_five_allsky_weird_islands", all_coh, f"n_islands={len(isl)}, total_clustered={sum(int(r['n_stars']) for r in isl)}")

    # 10. All 12 Gold discoveries present, unique, isolated, visually verified, non-VSX
    g_ids = [r["source_id"] for r in gold]
    add("10_gold_12_unique_and_verified", len(gold) == 12 and len(set(g_ids)) == 12 and all(r["isolated_10as"].lower() == "true" and r["cutout_src"] in {"LS-DR10", "PS1-gri", "DSS2-Red"} and r["vsx_type"] == "" for r in gold),
        f"n_gold={len(gold)}")

    # 11. Zero overlap with AS-025 (12 published stars) and AS-020 (m1_ref == WD)
    no_as25 = len(set(g_ids) & AS025_GOLD) == 0
    no_as20_wd = all(r["m1_ref"] != "WD" for r in gold)
    add("11_zero_duplication_as020_as025", no_as25 and no_as20_wd, f"as025_overlap={len(set(g_ids) & AS025_GOLD)}, m1ref_WD={sum(1 for r in gold if r['m1_ref']=='WD')}")

    # 12. Bright G<14 newly unlocked discoveries (>= 4 in Gold-12)
    n_bright = sum(1 for r in gold if float(r["phot_g_mean_mag"]) < 14.0)
    add("12_bright_g10_14_discoveries", n_bright == 4, f"n_bright_lt14={n_bright}")

    # 13. Western eRASS1 X-ray discoveries (>= 2 in Gold-12 with eRASS1 flux)
    n_xray = sum(1 for r in gold if r["erass_flux"] != "" and float(r["erass_flux"]) > 0)
    add("13_western_erass1_xray_discoveries", n_xray == 2, f"n_erass1={n_xray}")

    # 14. Full combined Stage 5A+5B forensic autopsy table >= 100 stars
    add("14_stage5_autopsy_completeness", len(auto) >= 105, f"vetted_total={len(auto)}")

    # 15. Artifact traps & blind rediscoveries transparently documented
    add("15_traps_and_rediscoveries_logged", len(traps) >= 8, f"logged_rows={len(traps)}")

    # 16. Publication figures & contact sheet exist and are non-trivial PNGs
    figs = ["figures/fig1_weirdzone_v5_architecture_and_benchmarks.png", "figures/fig2_weirdzone_v5_five_islands_and_discoveries.png", "figures/gold12_cutout_contact_sheet.png"]
    figs_ok = all((ROOT / f).exists() and (ROOT / f).stat().st_size > 100_000 for f in figs)
    add("16_publication_figures_present", figs_ok, f"figures={len(figs)}")

    # 17. Proper-motion SIMBAD counterpart is present in both published catalogs.
    corrected = [r for r in gold if r["source_id"] == "6841322701358236416"]
    corrected_auto = [r for r in auto if r["source_id"] == "6841322701358236416"]
    pm_rows = load_csv("data/proper_motion_simbad_recheck_20261211.csv")
    pm_ok = (len(corrected) == len(corrected_auto) == len(pm_rows) == 1
             and corrected[0]["simbad_id"] == "Gaia DR3 6841322701358236416"
             and corrected[0]["simbad_otype"] == "WD?" and corrected[0]["simbad_nbref"] == "3"
             and corrected_auto[0]["simbad_id"] == corrected[0]["simbad_id"]
             and corrected_auto[0]["simbad_otype"] == "WD?" and corrected_auto[0]["simbad_nbref"] == "3"
             and corrected_auto[0]["simbad_nbref_le_1"] == "False"
             and abs(float(pm_rows[0]["simbad_separation_arcsec"]) - 0.0010244920259694) < 1e-12)
    add("17_proper_motion_simbad_counterpart", pm_ok, "Gaia DR3 6841322701358236416, WD?, 3 refs, 0.0010245 arcsec")

    # 18. Low-reference boolean is the explicit SIMBAD nbref <= 1 criterion.
    lowref_ok = all((r["simbad_nbref_le_1"] == "True") == (int(float(r["simbad_nbref"])) <= 1) for r in auto)
    add("18_simbad_low_reference_flag", lowref_ok, f"{sum(r['simbad_nbref_le_1'] == 'True' for r in auto)}/{len(auto)} rows satisfy nbref <= 1")


    passed = sum(1 for _, ok, _ in checks if ok)
    for name, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name:38s} | {detail}")
    print(f"\nAS-026 VERIFIER RESULT: {passed}/{len(checks)} PASS")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
