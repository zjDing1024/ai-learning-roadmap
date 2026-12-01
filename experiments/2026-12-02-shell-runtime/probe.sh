#!/bin/sh
# Supply the absolute paths to the Bash and GNU grep builds being verified.
set -eu
if [ "$#" -ne 2 ]; then
    printf 'Usage: sh %s /absolute/path/bash /absolute/path/grep\n' "$0" >&2
    exit 2
fi
case "$1" in /*) ;; *) exit 2 ;; esac
case "$2" in /*) ;; *) exit 2 ;; esac
uname -sm
gcc --version | sed -n '1p'
LC_ALL=C "$1" --version | sed -n '1p'
LC_ALL=C "$2" --version | sed -n '1p'
env -i PATH=/usr/bin:/bin LC_ALL=C "$1" --noprofile --norc -c '
set +e
set -o pipefail
"$1" -F red </dev/null | builtin true
printf "enabled: status=%s stages=%s\n" "$?" "${PIPESTATUS[*]}"
! "$1" -F red </dev/null | builtin true
printf "enabled-negated: status=%s stages=%s\n" "$?" "${PIPESTATUS[*]}"
set +o pipefail
"$1" -F red </dev/null | builtin true
printf "disabled: status=%s stages=%s\n" "$?" "${PIPESTATUS[*]}"
! "$1" -F red </dev/null | builtin true
printf "disabled-negated: status=%s stages=%s\n" "$?" "${PIPESTATUS[*]}"
' bash "$2"
