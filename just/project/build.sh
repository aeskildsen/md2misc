#!/usr/bin/env bash
# The wheel and the sdist, in dist/.
set -euo pipefail
cd "$(dirname "$0")/../.."
uv build
