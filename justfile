# Requires just 1.23.0 or later.
import 'just/loader.just'

# List available recipes
default:
    @just --list

# Fast check: all tests (they run in seconds)
check: test
