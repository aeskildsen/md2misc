# Requires just 1.23.0 or later.

# The recipe `release` below replaces the recipe from just/tailor.just.
set allow-duplicate-recipes

import 'just/loader.just'

# List available recipes
default:
    @just --list

# Fast check: all tests (they run in seconds)
check: test

# Create a local release tag with just release x.y.z
release $VERSION:
    #!/usr/bin/env bash
    set -euo pipefail

    fail() { echo "Error: $*" >&2; exit 1; }

    [[ "${VERSION}" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] \
        || fail "VERSION must be in format x.y.z (e.g., 0.1.0)"

    # The tag must match the source files, so the checkout must be clean.
    [[ -z "$(git status --porcelain)" ]] || fail "Working directory is not clean"

    branch="$(git branch --show-current)"
    [[ "${branch}" == main ]] || fail "Release from main, not from ${branch:-a detached HEAD}"

    # The first line that starts with `version =` is in the [project] table.
    version="$(sed -n 's/^version = "\(.*\)"$/\1/p' pyproject.toml | head -n 1)"
    [[ "${version}" == "${VERSION}" ]] \
        || fail "pyproject.toml has version ${version}, not ${VERSION}"

    grep -qF "## [${VERSION}] - " CHANGELOG.md \
        || fail "CHANGELOG.md has no section for ${VERSION}"

    ! git show-ref --tags --verify --quiet "refs/tags/v${VERSION}" \
        || fail "Tag v${VERSION} already exists"

    git tag -a "v${VERSION}" -m "md2misc ${VERSION}"
    echo "Tag v${VERSION} created on $(git rev-parse --short HEAD)"
    echo ""
    echo "To publish the release:"
    echo "  git push origin v${VERSION}"
