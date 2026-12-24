#!/usr/bin/env bash
# Start the local preview at http://127.0.0.1:4000 (Ctrl+C to stop).
set -euo pipefail
cd "$(dirname "$0")/.."
bundle config set --local path vendor/bundle >/dev/null
bundle check >/dev/null 2>&1 || bundle install
exec bundle exec jekyll serve --livereload "$@"
