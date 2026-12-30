#!/bin/sh
# Sanity checks for the constructions and formulas of PROOF.md (the proof does not depend on them).
# usage: sh run_all.sh [python]   (python with numpy; each program is stopped after 300 seconds and then counts as failed)
cd "$(dirname "$0")" || exit 1
PY=${1:-python3}; mkdir -p logs; r=0
for c in check1 check2 check3; do
  if "$PY" -O -c 'import signal, runpy, sys; signal.alarm(300); runpy.run_path(sys.argv[1], run_name="__main__")' code/$c.py > logs/$c.log 2>&1 \
     && grep -q "^$c OK" logs/$c.log; then tail -1 logs/$c.log; else echo "$c FAILED"; tail -5 logs/$c.log; r=1; fi
done
[ $r = 0 ] && echo "ALL CHECKS PASSED"
exit $r
