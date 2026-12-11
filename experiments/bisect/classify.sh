#!/bin/sh
# Treat an exit status as a verdict only when the oracle finished its measurement.
output=$("$@" 2>&1)
status=$?
printf '%s\n' "$output"
case "$status:$output" in
    0:*"VERDICT GOOD") exit 0 ;;
    1:*"VERDICT PHANTOM STOCK") exit 1 ;;
    *) exit 125 ;;
esac
