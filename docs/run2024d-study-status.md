# Run2024D \(K_S^0\) displaced-track efficiency — study status

**Updated:** 2026-12-09 (Asia/Shanghai)  
**Repo:** [`lwang046/K0sAnalysisRun3`](https://github.com/lwang046/K0sAnalysisRun3) `main` @ `08d9e73` (#18)  
**Constraints:** CRAB `Site.storageSite=T2_CH_CERN`; no agent EOS deletes; lxplus via Mac ControlMaster.

## Executive snapshot

| Item | State |
| --- | --- |
| Code / absolute-norm wiring | **On `main`** (#18): `GenWeightCounter` → `DimuonPreFilter` → ntuple; v0builder/`mcvsdata_fill`/`make_sf_json` |
| First \(C(\Delta_{2D})\) (provisional Σw) | **Done** — Golden×D **7.914 /fb**, DY σ **2094.2 pb**, sideband + range-norm |
| First-C mean \(C\) | ≈ **0.96** (excl. empty last bin); range **0.74–1.20**; \(C>1\) allowed (SF, not ε≤1) |
| Plot deck | HTML + PPTX ready ([plots slides](first-c-plots-slides.html), [PPTX](first-c-plots-slides.pptx)) |
| DY GenWeightCounter CRAB | **Submitted** `DisplacedV0_DY_Summer24_gwc` — **6730/6732** finished; jobs **869**, **6385** stuck (kill `KILLFAILED`/`HOLDING`; accepted incomplete) |
| DY gwc v0builder | **Started** 2026-12-03 on lxplus9120 (`v0builder-dy-gwc`); last Project note: chunk progress mid-run. **Live poll blocked** until Mac self-hosted worker is online |
| Absolute refill with real Σw | **Blocked** on finished `v0sel_dy_Summer24_gwc.root` + refill |
| RooFit mass-fit gallery (WP-B) | **Queued** (deferred until after WP-A refill) |
| Validation pack / eras / Λ / systematics | Not started for freeze |

## Physics result in hand (provisional absolute weight)

Frozen refill (2026-11-27 Asia/Shanghai) on AFS:

- Inputs: `v0sel_data_Run2024D.root` + `v0sel_dy_Summer24.root` (pre-gwc DY; **no** pre-filter `hCounter` → fill used `sumw=1`, scale folded into range-norm \(k\))
- Outputs: `results/C_delta2D_Run2024D.{root,json,correctionlib.json}`
- Method: histogram sideband subtraction inside `mcvsdata_fill` (not yet AN-style RooFit per-bin fits)
- \(\Delta_{2D}=r_{xy}\); 13 bins 0…120 cm
- Norm: data lumi = MC lumi = **7914 pb⁻¹**; MC xsec = **2094.2 pb** (accepted; XSDB/genXsec verify later)

Shape of \(C\) is usable for discussion; absolute σ×L cross-check waits on gwc Σw refill.

## Production chain status

```text
Muon0/1 Run2024D slim CRAB ──► AFS v0sel_data_Run2024D.root     [done]
DY Summer24 slim CRAB (old) ──► AFS v0sel_dy_Summer24.root       [done; no hCounter]
DY Summer24 gwc CRAB ─────────► EOS 6730 roots (missing 869,6385) [done enough]
                               └─► AFS v0builder-dy-gwc (12 chunks) [in flight last known]
                                    └─► refill C with real Σw      [next]
```

| Task | Detail |
| --- | --- |
| CRAB dir | `…/crab_DisplacedV0_mc_gwc/crab_DisplacedV0_DY_Summer24_gwc` |
| EOS tag | `…/DisplacedV0_DY_Summer24_gwc/261130_202759/` |
| Filelist | AFS `filelists/dy_summer24_gwc_261130_202759.txt` (6730 lines) |
| Target v0sel | `results/v0sel_dy_Summer24_gwc.root` |
| Smoke | `genWeightCounter/hCounter` present in finished roots |

## Priority next steps

1. **Poll / finish** DY gwc v0builder → confirm `v0sel_dy_Summer24_gwc.root` + `hCounter`
2. **Refill** \(C\) with `--mc-sumweights` from `hCounter` (keep Golden 7.914 / DY 2094.2)
3. **WP-B** RooFit \(K_S\) mass-fit gallery + fit vs sideband
4. **WP-C** validation pack (DY controls, norm stability, sideband model, pixel radii)
5. Optional: more 2024 eras, \(\Lambda\) diagnostic, systematics → correctionlib

## Artifacts

| Artifact | Where |
| --- | --- |
| Method / plan | `docs/displaced-track-efficiency-*.md` (repo) |
| First-C recipe / runbook | `docs/first-c-delta2d-recipe.md`, `docs/lxplus-first-c-runbook.md` |
| Next-steps plan | [first-c-next-steps.md](first-c-next-steps.md) |
| DY resubmit audit | [dy-resubmit-readiness.md](dy-resubmit-readiness.md) |
| Narrative slides | [first-c-run2024d-slides.html](first-c-run2024d-slides.html) |
| Plot-only slides | [first-c-plots-slides.html](first-c-plots-slides.html) / [PPTX](first-c-plots-slides.pptx) |
| PNGs | [first-c-plots/](first-c-plots/) |
| AFS C / SF | `/afs/cern.ch/work/l/lowang/K0sAnalysisRun3/results/C_delta2D_Run2024D.*` |

## Ops notes

- Proxy path: `~/private/proxy/x509up` (`X509_USER_PROXY=/afs/cern.ch/user/l/lowang/private/proxy/x509up`)
- Never `eos rm` under `/store/user/lowang` from agents
- CMSSW: `CMSSW_15_0_22` on AFS for MiniAODv6
