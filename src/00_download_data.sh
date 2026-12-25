#!/usr/bin/env bash
# Fetch the three public repositories at the exact commits used in the study.
# Usage: bash src/00_download_data.sh [target_dir]   (default: data/raw, about 2.5 GB)
set -euo pipefail
cd "$(dirname "$0")/.."
T="${1:-data/raw}"; mkdir -p "$T"
fetch() {  # name url commit
  [ -d "$T/$1/.git" ] || git init -q "$T/$1"
  git -C "$T/$1" remote get-url origin >/dev/null 2>&1 || git -C "$T/$1" remote add origin "$2"
  git -C "$T/$1" fetch -q --depth 1 origin "$3"
  git -C "$T/$1" checkout -q "$3"
  echo "$1 $(git -C "$T/$1" rev-parse HEAD)"
}
fetch tau2-bench https://github.com/sierra-research/tau2-bench 9daa383b5fe51615248e320759c86a9e100ba5fa
fetch tau-bench  https://github.com/sierra-research/tau-bench  59a200c6d575d595120f1cb70fea53cef0632f6b
fetch agentdojo  https://github.com/ethz-spylab/agentdojo      089ed468cf3ed0322acc66b0211f26d9d90dbf60
