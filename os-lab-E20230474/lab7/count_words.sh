#!/usr/bin/env bash
set -u

if [ "$#" -eq 0 ]; then
    printf 'Usage: %s <file>...\n' "$0" >&2
    exit 1
fi

status=0
for file in "$@"; do
    if [[ ! -f "$file" ]]; then
        printf 'Error: %s: not a regular file or missing\n' "$file" >&2
        status=1
        continue
    fi
    if ! raw=$(wc -w -- "$file" 2>/dev/null); then
        printf 'Error: %s: cannot read file\n' "$file" >&2
        status=1
        continue
    fi
    read -r count _ <<< "$raw"
    printf '%s: %s\n' "$file" "$count"
done

exit "$status"
