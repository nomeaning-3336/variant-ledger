#!/bin/bash
# Starts or resumes the ledger build in the background, on SubQ (Snap and Savant).
# Progress: ledger/progress.md. Log: ledger/run.log. To stop after the current round: touch ledger/STOP
# (delete it before starting again). Extra arguments go to ingest.py, for example --effort high.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
CORPUS="${CORPUS:-/workspace/advisory-database}"
H1="${H1:-/workspace/hackerone-dataset}"
if [ ! -d "$CORPUS/advisories/github-reviewed" ]; then
  git clone -q --depth 1 --filter=blob:none --sparse https://github.com/github/advisory-database "$CORPUS"
  git -C "$CORPUS" sparse-checkout set advisories/github-reviewed
fi
python3 -c "import yaml, pyarrow" 2>/dev/null || pip install -q pyyaml pyarrow
[ -d "$H1/reports" ] || python3 -I "$HERE/hackerone_dataset.py" --out "$H1"
rm -f "$HERE/../ledger/STOP"
cd "$HERE"
setsid nohup python3 -I -u ingest.py --corpus "$H1/reports,$CORPUS/advisories/github-reviewed" --effort max --workers 9 "$@" \
  >> ../ledger/run.log 2>&1 < /dev/null &
echo "Ledger build started. Progress: $(cd "$HERE/.." && pwd)/ledger/progress.md"
