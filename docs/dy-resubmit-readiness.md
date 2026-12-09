# DY CRAB resubmit readiness (GenWeightCounter / hCounter)

**Audit date:** 2026-12-01 (Asia/Shanghai)  
**Repo tip:** `lwang046/K0sAnalysisRun3` `main` @ `08d9e73` (#18)  
**Scope:** Will **one** slim DY Summer24 CRAB resubmit with `GenWeightCounter` suffice for absolute Σw, or do remaining gaps force another ntuple resubmit later?  
**Constraints honored:** no CRAB submit, no EOS deletes.

---

## Verdict

**Ready for a single DY resubmit** (no mandatory code PR before submit).

Absolute-norm wiring for pre-filter `hCounter` is already on `main` (#18). Path order, MC-only module placement, v0builder propagation, and `mcvsdata_fill` readers are consistent end-to-end. Existing Sol ntuple schema (#16) already matches the data CRAB used for first \(C\); this resubmit only adds the pre-filter counter hist.

**Not blockers (submit-time ops only):**

| Item | Detail |
| --- | --- |
| Unique `requestName` | `build_mc_dy_config` still hardcodes `DisplacedV0_DY_Summer24` (`crab_common.py`). Prior production used that name → bare `crab submit -c crab_mc_dy.py` will collide. Change `requestName` (and preferably `workArea`) locally, e.g. `DisplacedV0_DY_Summer24_hCounter`. Keep `outputDatasetTag` / job `outputFiles` basename if desired. |
| AFS checkout | Rebuild CMSSW package from `main` ≥ `08d9e73` (`scram b`) before submit. Older AFS tips lack `GenWeightCounter`. |
| Smoke check | Prefer a 1–2 file DY smoke (or one local `cmsRun`) and confirm `genWeightCounter/hCounter` exists **before** full 13k-file submit. |

**No blockers found** that would force a *second* ntuple resubmit solely to get usable full-sample Σw for first-C absolute norm.

---

## Path diagram (MC production)

Source: `ntuplizer/K0sAnalysis/DisplacedV0/python/displacedV0_mc_cfg.py`  
(`enableDimuonPreFilter=True` default, matching prior slim CRAB)

```text
PoolSource (MiniAODSIM)
        │
        ▼
TFileService → DisplacedV0_DY_Summer24.root
        │
process.p = cms.Path(
    genWeightCounter          # EDAnalyzer GenWeightCounter  → genWeightCounter/hCounter
  + dimuonPreFilter           # EDFilter DimuonPreFilter     (2 med μ, pT>30/25, OS, |m−mZ|<10)
  + displacedV0Ntuple         # EDAnalyzer DisplacedV0Ntuple → displacedV0Ntuple/events
)
```

| Module | Symbol / cfg | Role |
| --- | --- | --- |
| `genWeightCounter` | `genWeightCounter_cfi.genWeightCounter` → plugin `GenWeightCounter` | Fills 1-bin `TH1D hCounter` with signed `GenEventInfoProduct::weight()` **before** filter (`Fill(0.5, w)`). Skips real data in `analyze`. |
| `dimuonPreFilter` | `dimuonPreFilter_cfi.dimuonPreFilter` | Path EDFilter; rejected events never reach ntuple **but already entered Σw**. |
| `displacedV0Ntuple` | `displacedV0_cfi.displacedV0Ntuple` with `isData=False` | Sol schema tree; still writes per-event `genWeight` (post-filter rows only). |

**Data Path** (`displacedV0_data_cfg.py`): `dimuonPreFilter + displacedV0Ntuple` only — **no** `GenWeightCounter`. Data submit must not use the MC pset.

---

## Checklist: this resubmit vs offline-only

### Fixed by this DY resubmit (ntuple-level)

- [x] Pre-filter full-sample Σw in every MC output file as `genWeightCounter/hCounter`
- [x] Consistent absolute weight denom for `w = genWeight / Σw × σ × L` after v0builder → fill
- [x] Avoid treating post-filter `ΣgenWeight` / `hCounter_postfilter` as full-sample Σw

### Already OK on `main` (no further ntuple code needed for Σw)

| Stage | Status | Evidence |
| --- | --- | --- |
| CMSSW Path order | OK | `displacedV0_mc_cfg.py` L78–83; smoke twin `test_mc_onefile_cfg.py` |
| Plugin build | OK | `plugins/GenWeightCounter.{h,cc}` in `plugins/*.cc` EDM plugin lib; `SimDataFormats/GeneratorProducts` in package `BuildFile.xml` |
| `hCounter` in TFileService output | OK | Same `TFileService` file as ntuple; CRAB `JobType.outputFiles = [DisplacedV0_DY_Summer24.root]` |
| v0builder preserve / sum | OK | Reads `genWeightCounter/hCounter` then `hCounter`; accumulates across filelist; writes top-level `hCounter` (`v0builder.py` ~708–853). Without pre-filter hist → `hCounter_postfilter` only + warning |
| `mcvsdata_fill` after #18 | OK | Tries `hCounter`, `genWeightCounter/hCounter`, `blackJackAndHookers/hCounter`; CLI `--mc-sumweights` / JSON `sumweights` override |
| CRAB DY DAS | OK | `crab_common.MC_DAS_DY` = frozen DYto2Mu MLL-50 MiniAODv6 `…v2-v6` (not PTLL-100 smoke) |
| storageSite | OK pattern | `CRAB_STORAGE_SITE` env; submit with `T2_CH_CERN` (do not commit a guessed T2) |
| Data safety | OK | Data cfg omits counter; MC-only module |

### Stays offline (do **not** wait on another ntuple resubmit)

| Item | Why offline |
| --- | --- |
| Lumi freeze (Muon 7.703 vs Golden×D 7.914 /fb) | JSON / `--data-lumi` / `--mc-lumi` |
| DY σ freeze (placeholder 2094.2 pb) | `--mc-xsection` / XSDB / genXsec |
| RooFit \(K_S\) mass-fit gallery | `fitting/` on existing v0sel |
| Range-norm \(k\), sideband systematics, SF JSON | analysis / `scripts/make_sf_json.py` |
| Extra 2024 eras | new **data** CRAB later; same DY OK until era-matched MC is required |
| PU reweight profiles | `--nopileup` until PU JSON wired; `Pileup_nTrue` already in tree |
| DeepJet WP tweak | `maxDeepJet` in ntuple; v0builder `--deepjet-loose-wp` |

---

## Exact files / configs to use for submit

On lxplus (CMSSW_15_0_22 / `el9_amd64_gcc12`), after `git checkout main && git pull` @ ≥ `08d9e73`:

```bash
cd $CMSSW_BASE/src
# link if needed: ln -s /path/to/K0sAnalysisRun3/ntuplizer/K0sAnalysis K0sAnalysis
scram b -j8

export CRAB_STORAGE_SITE=T2_CH_CERN   # confirmed writeable site for this user

# REQUIRED: unique requestName vs prior DisplacedV0_DY_Summer24
# Edit crab_common.build_mc_dy_config (or a local copy of crab_mc_dy.py) e.g.:
#   cfg.General.requestName = "DisplacedV0_DY_Summer24_hCounter"
#   cfg.General.workArea    = "crab_DisplacedV0_mc_hCounter"
# Keep: psetName=PSET_MC, MC_DAS_DY, outputDatasetTag, outputFiles basename OK

# Optional smoke first:
# crab submit -c K0sAnalysis/DisplacedV0/test/crab_mc_dy_smoke.py
#   → smoke uses MC_DAS_DY_SMOKE (PTLL-100); only validates Path/hCounter plumbing

crab submit -c K0sAnalysis/DisplacedV0/test/crab_mc_dy.py
```

| Role | Path |
| --- | --- |
| Submit script | `ntuplizer/K0sAnalysis/DisplacedV0/test/crab_mc_dy.py` |
| Builder / DAS / site | `…/test/crab_common.py` → `build_mc_dy_config(smoke=False)`, `MC_DAS_DY` |
| Production pset | `…/python/displacedV0_mc_cfg.py` |
| Counter cfi | `…/python/genWeightCounter_cfi.py` |
| Plugin | `…/plugins/GenWeightCounter.{h,cc}` |
| Dataset freeze | `samples/sim_dy_m50_13p6.txt`, `conditions.md` |

**Do not** point production at `crab_mc_dy_smoke.py` / `MC_DAS_DY_SMOKE` (PTLL-100 phase-space mismatch).  
**Do not** delete prior EOS DY trees.

### Post-CRAB offline chain (same code, no resubmit)

1. Filelist of new DY CRAB roots → `v0building/v0builder.py` (expect top-level `hCounter` in v0sel).  
2. Keep existing data v0sel.  
3. `analysis/mcvsdata_fill.py` — either rely on v0sel `hCounter` or pass `--mc-sumweights` from that hist; set lumi/xsec CLI/JSON.

---

## Residual risks (skeptical)

### Would force another **ntuple** resubmit (later scope — not this WP)

| Risk | Why |
| --- | --- |
| Switch `useESMagneticField=True` | Changes V0 kinematics in ntuple; need **data + MC** together for consistent \(C\). Current first-C data used Uniform 3.8 T — **keep False** for this DY resubmit. |
| `storeKsOnly=False` for \(\Lambda\) | Production default True; Λ diagnostic needs new CRAB (data+MC) or a parallel store. |
| Change Path dimuon cuts / HLT OR (e.g. add Mass8) | Alters selected event set / `passDimuonHLT` definition. |
| Need full `Jet_*` or per-path `HLT_*` leaves | Intentionally slimmed; not recoverable offline. |
| Schema branch adds beyond Sol | Only if analysis requirements grow past current leaves. |

### Operational / soft risks (fixable without new physics CRAB)

| Risk | Mitigation |
| --- | --- |
| `requestName` collision | Unique name/workArea before submit (see above). Optional tiny PR: `request_suffix=` on `build_mc_dy_config` — **not required** to unblock. |
| Incomplete CRAB (failed jobs) | Σw from v0builder = sum of **processed** files’ `hCounter` — consistent with those events; crab resubmit failed jobs, don’t invent Σw from post-filter. |
| Pointing `fitinvmass.py` at **raw** CRAB files | Default looks only at top-level `hCounter`; raw files have `genWeightCounter/hCounter`. Prefer v0sel (or pass path / use fill). |
| GT still `auto:phase1_2024_realistic` | Same as prior DY; pin in `conditions.md` when convenient — not a second-resubmit driver if unchanged vs data/MC pairing. |
| Docs lag | `conditions.md` / `example_input_run2024d.md` still say “slim CRAB has no hCounter” — true for **old** EOS; false after this resubmit. |

### Explicit non-goals of this resubmit

- Data CRAB redo  
- EOS cleanup / deletes  
- Freezing σ or lumi  
- Mass-fit gallery / multi-era / systematics pack  

---

## DY submit worker guidance

**Path:** proceed to submit on lxplus from `main` @ `08d9e73+` with unique `requestName`, `CRAB_STORAGE_SITE=T2_CH_CERN`, pset `displacedV0_mc_cfg.py`, dataset `MC_DAS_DY`.

**Minimal code PR before submit?** **None required** for correctness of GenWeightCounter / hCounter / offline path.

Optional (nice-to-have, can land anytime): one-liner / kwarg so `build_mc_dy_config(request_suffix="_hCounter")` avoids hand-editing — not a physics blocker.

**After CRAB:** DY-only v0sel rebuild → refill \(C\) with real Σw; keep old EOS; data v0sel unchanged.
