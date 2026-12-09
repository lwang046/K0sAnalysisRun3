# Next steps after first \(C(\Delta_{2D})\) — Run2024D

**Status:** 2026-12-01 (Asia/Shanghai)  
**Where we are:** Slim CRAB (Muon0/1 Run2024D + DY Summer24) → AFS v0sel → first \(C(\Delta_{2D})\) with Golden×D **7.914 /fb** and DY **2094.2 pb**. Sideband subtraction + range-norm delivered \(C\); SF ROOT/JSON/correctionlib on AFS. Slides: [first-c-run2024d-slides.html](first-c-run2024d-slides.html).

**Not yet done (relative to plan M6–M10):** RooFit mass-fit gallery, absolute Σw, DY controls sign-off pack, \(\Lambda\) diagnostic, multi-era, full systematics.

---

## Priority order

### 1. Absolute MC weight (unblocks honest σ×L)

**Why:** Current v0sel DY has no pre-filter `hCounter`; fill used `sumw=1` and folded absolute scale into range-norm \(k\). Shape of \(C\) is usable; absolute cross-check is not.

**Do:**
1. Resubmit **DY only** CRAB with Path `genWeightCounter → dimuonPreFilter → displacedV0Ntuple` (code already on `main` via #18). New `requestName`; **do not delete** old EOS.
2. Rebuild AFS v0sel for DY (filelists / v0builder); keep data v0sel.
3. Refill \(C\) with `--mc-sumweights` from `hCounter` (or JSON `sumweights`); confirm \(k\) and absolute yields look sane.

**Exit:** Fill log shows valid full-sample Σw; refill note documents new \(k\) and \(C\) (expect \(C\) shape ~stable).

---

### 2. \(K_S\) mass-fit gallery (plan M6 proper)

**Why:** First \(C\) used histogram sideband mode inside `mcvsdata_fill`, not the AN-style per-bin RooFit/`fitting/` peak fits. That is the answer to “where are the peak fits?” — they were deferred.

**Do:**
1. Run upstream `fitting/fitinvmass*.py` (or Run3 port) per \(\Delta_{2D}\) bin on AFS v0sel data + MC.
2. Produce mass-fit gallery (PNG/PDF): peak + sidebands, fitted mass ~ PDG, sideband \(\chi^2\).
3. Compare per-bin yields vs current sideband-subtracted yields; quantify difference → systematic seed.
4. Optionally re-derive \(C\) from fit yields and overlay on current \(C\).

**Exit:** Gallery + short note “fit vs sideband yield difference”; validation checklist item 2 started.

---

### 3. Validation pack for this era (plan M8 / §6)

On the frozen Run2024D result (after §1 preferred):

| # | Item | Pass bar |
| --- | --- | --- |
| A | DY controls (\(p_T,\eta,m_{\mu\mu},n_{\mathrm{PV}}\)) | Data/MC flat ~10–20% pre-V0 |
| B | Norm stability (±1 cm / 1–3 cm uppers) | Already have a plot; formalize as unc. |
| C | Sideband poly degree / peak window | Envelope → systematic |
| D | Pixel radii markers on \(C\) | Features at 2.9 / 6.8 / 10.9 / 16.0 cm discussed |
| E | PU tertiles (if PU available) | Compatible or inflate PU unc. |

**Exit:** One validation note under `docs/`; v1 SF freeze decision for Run2024D.

---

### 4. \(\Lambda^0\) diagnostic (optional for v1)

Same pipeline, diagnostic only (AN: poor low-\(\Delta_{2D}\) S/B). No claim as main SF until cuts re-optimized.

**Exit:** Runs end-to-end; one comparison slide vs \(K_S\).

---

### 5. More 2024 eras + combine (plan M9)

Extend Muon eras beyond D; same DY or era-matched MC as needed; era-split systematic; then combined 2024 SF. Parallelizable once §1–§3 recipe is stable.

---

### 6. Systematics + consumer export (plan M10)

Envelope from norm, sideband model, fit-vs-count, era, PU → correctionlib ready for LLP analyses. Current `.correctionlib.json` is nominal-only.

---

## Explicit non-goals right now

- Deleting / `eos rm` under `/store/user/lowang` (advise only).
- Replacing range-norm with absolute-only until Σw is real.
- Treating theory **2094.2 pb** as final without XSDB/genXsec stamp (accepted for this pass; verify when convenient).
- Full AN writeup before M8 validation note.

---

## Recommended sequence (next 2–3 work packages)

```text
WP-A  DY GenWeightCounter CRAB → v0sel → refill C     [§1]
WP-B  RooFit KS mass-fit gallery + fit vs sideband    [§2]
WP-C  Validation note (controls + systematics seeds)  [§3]
         └── then eras / Λ / M10 as capacity allows
```

WP-A and WP-B can start in parallel if CRAB queue and AFS CPU allow; WP-C waits on at least current AFS inputs (better after WP-A).

---

## Artifacts to keep current

| Artifact | Location |
| --- | --- |
| First \(C\) ROOT/JSON | AFS `results/C_delta2D_Run2024D.*` |
| Slides | [first-c-run2024d-slides.html](first-c-run2024d-slides.html) |
| Refill recipe / result | `internal/first-c-norm-refill-*.md` |
| Method / milestones | [displaced-track-efficiency-implementation-plan.md](displaced-track-efficiency-implementation-plan.md) |
| Runbook | [lxplus-first-c-runbook.md](lxplus-first-c-runbook.md) |

---

## Decision (2026-12-01 Asia/Shanghai)

**Option 3 chosen:** resubmit **DY only** CRAB with `GenWeightCounter` on Path (new `requestName`; **keep** old EOS — no deletes). Then rebuild DY v0sel and refill \(C\) with real Σw.

**Next:** WP-A (DY resubmit → v0sel → refill) → WP-B (mass-fit gallery) → WP-C.
