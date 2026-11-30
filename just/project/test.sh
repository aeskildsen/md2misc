#!/usr/bin/env bash
# All tests, with the Python of .venv if it exists. The SCDoc tests and the
# citation tests are skipped without sclang and pandoc (see docs/development.md).
set -euo pipefail
cd "$(dirname "$0")/../.."
python=.venv/bin/python
[ -x "$python" ] || python=python3
"$python" -m pytest
