#!/usr/bin/env bash
# Compatibility entry point for the original OpenCode contribution.
set -euo pipefail
exec python3 "$(dirname "$0")/sync_clients.py" "$@"
