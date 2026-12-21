#!/usr/bin/env sh
# free signals: https://194-242-56-10.sslip.io/m/gh
# Run the desk from the command line: scripts/run-desk.sh MSFT --own --engines quant,vets,edge
cd "$(dirname "$0")/../desk" && PYTHONUTF8=1 exec .venv/bin/python -m desk "$@"
