#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DOT_DIR="$ROOT_DIR/diagrams/source"
OUT_DIR="$ROOT_DIR/diagrams"

command -v dot >/dev/null 2>&1 || {
  echo "Graphviz command 'dot' is required" >&2
  exit 1
}

for src in "$DOT_DIR"/*.dot; do
  name="$(basename "$src" .dot)"
  dot -Tsvg "$src" -o "$OUT_DIR/$name.svg"
  echo "Rendered $name.svg"
done
