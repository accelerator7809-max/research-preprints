#!/usr/bin/env bash
# Stream the finite certificates to an independent checker, retaining no binaries.
set -euo pipefail
cd "$(dirname "$0")"
last=${1:-12}
if [[ ! "$last" =~ ^([3-9]|1[0-4])$ ]] || (( $# > 1 )); then
    printf 'Usage: ./verify-line.sh [maximum order, 3 to 14]\n' >&2
    exit 2
fi
build=$(mktemp -d)
trap 'rm -f "$build/search" "$build/check" "$build/out.tsv" "$build/expected.tsv"; rmdir "$build"' EXIT
compiler=${CXX:-c++}
for name in search check; do
    "$compiler" -std=c++17 -O3 -Wall -Wextra -pedantic "integer-line/$name.cpp" -o "$build/$name"
done
"$build/search" "$last" | "$build/check" "$last" | tee "$build/out.tsv"
head -n "$((last-1))" integer-line/results.tsv > "$build/expected.tsv"
diff -u "$build/expected.tsv" "$build/out.tsv"
printf 'All integer-line prefix tests and stored counts agree through n=%s.\n' "$last"
