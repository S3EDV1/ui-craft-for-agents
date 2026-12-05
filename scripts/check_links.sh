#!/usr/bin/env bash
# Usage: scripts/check_links.sh  (run from repo root)
# Prints "<status> <url>" for every external URL in the repo. localhost is skipped.
grep -rhoE 'https?://[^ )>"`]+' . --exclude-dir=.git --exclude-dir=scripts \
 | sed 's/[.,;:]*$//' | grep -v localhost | sort -u | \
 xargs -P 8 -I{} sh -c 'c=$(curl -s -o /dev/null -L -m 25 -A "Mozilla/5.0" -w "%{http_code}" "{}"); echo "$c {}"' | sort
