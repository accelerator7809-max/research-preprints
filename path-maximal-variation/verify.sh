#!/usr/bin/env bash
# Stream the finite certificates to an independent checker, retaining no binaries.
set -euo pipefail
cd "$(dirname "$0")"
last=${1:-14}
if [[ ! "$last" =~ ^([3-9]|1[0-8])$ ]] || (( $# > 1 )); then
    printf 'Usage: ./verify.sh [maximum order, 3 to 18]\n' >&2
    exit 2
fi
build=$(mktemp -d)
trap 'rm -f "$build/search" "$build/check" "$build/out.tsv" "$build/expected.tsv"; rmdir "$build"' EXIT
compiler=${CXX:-c++}
for name in search check; do
    "$compiler" -std=c++17 -O3 -Wall -Wextra -pedantic "finite/$name.cpp" -o "$build/$name"
done
"$build/search" "$last" | "$build/check" "$last" | tee "$build/out.tsv"
head -n "$((last-1))" finite/results.tsv > "$build/expected.tsv"
diff -u "$build/expected.tsv" "$build/out.tsv"
printf 'All prefix tests and stored counts agree through n=%s.\n' "$last"
