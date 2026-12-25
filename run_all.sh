#!/usr/bin/env bash
# Rebuild every result from the raw records. PYTHON must have requirements.txt installed.
# Raw data: data/raw (src/00_download_data.sh) or set RAW_DATA=/path/to/raw
set -euo pipefail
cd "$(dirname "$0")"; P="${PYTHON:-python3}"; mkdir -p logs results
$P src/01_pilot.py              > logs/01.txt
$P src/02_tau_checks.py         > logs/02.txt &
$P src/03_agentdojo_checks.py   > logs/03.txt &
wait %1; wait %2
$P src/04_reference_audit.py    > logs/04.txt
$P src/05_analysis.py           > logs/05.txt
$P src/06_seeded_faults.py      > logs/06.txt
$P src/07_figures.py            > logs/07.txt
$P -m pytest -q tests           | tee logs/tests.txt
