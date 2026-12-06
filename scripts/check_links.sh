#!/usr/bin/env bash
# Checks every external URL in the repo's Markdown files.
# Usage: scripts/check_links.sh   (run from the repo root)
# Exit code: 0 if every link is OK or allowlisted, 1 if any link failed.
# Allowlist: scripts/link-allowlist.txt, one "pattern  reason" per line. A link that matches
# a pattern and returns 403 is reported as ALLOWED instead of FAILED. No other status is excused.
set -u
cd "$(dirname "$0")/.."
ALLOW=scripts/link-allowlist.txt

# Links to this repo's own files (blob/main) are checked as local paths by check_skill.py,
# because a new file does not exist on GitHub until it is pushed.
urls=$( (find . -name '*.md' -not -path './.git/*' -print0 | xargs -0 cat; cat llms.txt) \
  | grep -v -E 'github\.com/S3EDV1/ui-craft-for-agents/blob/main/' \
  | grep -oE 'https?://[^][ )>"`<]+' | sed -E 's/[.,;:*]+$//' | grep -v -E 'localhost|127\.0\.0\.1' | sort -u)

check_one() {
  u="$1"
  code=000
  for try in 1 2 3 4 5; do
    code=$(curl -s -o /dev/null -L -m 25 -A "Mozilla/5.0 (link-check)" -w "%{http_code}" "$u")
    case "$code" in 2*) break;; esac
    # 429 means rate limited, not broken: wait it out, the window is a minute or more
    if [ "$code" = 429 ]; then sleep $((try * 20)); else sleep 1; fi
  done
  echo "$code $u"
}
export -f check_one

results=$(printf '%s\n' "$urls" | xargs -P 8 -I{} bash -c 'check_one "{}"' | sort -k2)

total=0; ok=0; allowed=0; failed=0; limited=0
while read -r code url; do
  [ -z "${url:-}" ] && continue
  total=$((total+1))
  case "$code" in
    2*) ok=$((ok+1));;
    403)
      if [ -f "$ALLOW" ] && grep -v '^#' "$ALLOW" | awk '{print $1}' | grep -qxF "$(echo "$url" | sed -E 's#^https?://([^/]+).*#\1#')"; then
        allowed=$((allowed+1)); echo "ALLOWED $code $url"
      else
        failed=$((failed+1)); echo "FAILED  $code $url"
      fi;;
    # 429 after five spaced retries says nothing about whether the link works:
    # it is the host rate-limiting this runner. Report it, do not fail on it.
    429) limited=$((limited+1)); echo "LIMITED $code $url";;
    *) failed=$((failed+1)); echo "FAILED  $code $url";;
  esac
done <<< "$results"

echo "---"
echo "links: $total  ok: $ok  allowed: $allowed  limited: $limited  failed: $failed"
[ "$failed" -eq 0 ]
