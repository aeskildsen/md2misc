#!/usr/bin/env bash
# ruff (check and format) and basedpyright, with the tools of .venv if it
# exists. The argument `correct` also fixes and formats the code. `just lint`
# runs actionlint before this script.
set -euo pipefail
cd "$(dirname "$0")/../.."
python=.venv/bin/python
[ -x "$python" ] || python=python3
if [ "${1:-check}" = correct ]; then
	"$python" -m ruff check --fix .
	"$python" -m ruff format .
fi
"$python" -m ruff check .
"$python" -m ruff format --check .
"$python" -m basedpyright --pythonpath "$("$python" -c 'import sys; print(sys.executable)')"
