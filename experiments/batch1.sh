#!/bin/sh
# Batch 1 of exhaustive scans (all connected graphs, no degree restriction).
cd "$(dirname "$0")/.."
PY=/c/Python310/python
for nd in "10 3" "10 4" "10 5" "10 6" "11 8" "12 10" "12 9" "12 3"; do
  set -- $nd
  $PY experiments/run_exhaustive.py $1 $2 --parts 16 --workers 8 --top 40 > results/exhaustive/last.json && \
  $PY experiments/summarize.py < results/exhaustive/last.json >> results/exhaustive/summary.log
done
echo BATCH1 DONE >> results/exhaustive/summary.log
