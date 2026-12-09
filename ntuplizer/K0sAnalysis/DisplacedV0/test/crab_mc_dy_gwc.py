"""CRAB3 — Summer24 inclusive DYto2Mu MLL>50 MiniAODSIM (GenWeightCounter resubmit).

Same DAS / pset as ``crab_mc_dy.py``, but unique requestName / workArea /
outputDatasetTag / outputFiles for the gwc (hCounter) campaign so it does
not collide with the prior ``DisplacedV0_DY_Summer24`` production.

  requestName / tag / output file → DisplacedV0_DY_Summer24_gwc
  workArea                        → crab_DisplacedV0_mc_gwc
  storageSite                     → T2_CH_CERN

Before submit on lxplus:
  1. Confirm DAS string in samples/sim_dy_m50_13p6.txt / conditions.md
  2. Match CMSSW to 150X_ / MiniAODv6 (CMSSW_15_0_22 + el9 on lxplus9)
  3. AFS checkout from main ≥ 08d9e73 (GenWeightCounter on Path)
  4. crab submit -c K0sAnalysis/DisplacedV0/test/crab_mc_dy_gwc.py

Do **not** delete the prior DY EOS trees.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crab_common import build_mc_dy_config  # noqa: E402

TAG = "DisplacedV0_DY_Summer24_gwc"
OUT_FILE = f"{TAG}.root"

config = build_mc_dy_config(smoke=False, storage_site="T2_CH_CERN")
config.General.requestName = TAG
config.General.workArea = "crab_DisplacedV0_mc_gwc"
config.JobType.pyCfgParams = [f"outputFile={OUT_FILE}"]
config.JobType.outputFiles = [OUT_FILE]
config.Data.outputDatasetTag = TAG
