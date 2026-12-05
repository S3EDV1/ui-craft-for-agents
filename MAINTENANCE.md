# MAINTENANCE

What is automated and what is manual. Nothing here is claimed unless it exists in the repo.

## Automated (GitHub Actions)

- `.github/workflows/link-check.yml` runs `scripts/check_links.sh` on every push to main, every Saturday at 07:00 UTC, and on demand. It fails the run if any link fails. The workflow badge in README.md shows the latest result.
- `scripts/check_links.sh` reads every URL in the Markdown files and exits 1 if any is not OK. A 403 is excused only for hosts listed with a reason in `scripts/link-allowlist.txt` (today: uiverse.io, which blocks command-line clients). Re-check allowlisted hosts by hand in a browser.

## Manual weekly review

The Saturday review is done by the repo owner's assistant, not by GitHub. Each review:

1. **Links.** Check the latest link-check run, or run `scripts/check_links.sh`. Fix moved URLs and remove dead ones from the reference files.
2. **Stitch skills.** Compare the skills repo (https://github.com/google-labs-code/stitch-skills, the list of skills under `plugins/`) and the docs reference page (needs a real browser, the site is script-rendered) with `stitch-skills/README.md`. Update the summary in your own words. Never paste Google's page text, because this repo is public. If the repo and the docs page disagree, say so in the file.
3. **Libraries.** Look for notable new or changed animation engines and free UI component libraries. Add one only if it is free for commercial use under a license you have read, has an official site or repo, and shows recent activity on GitHub. Record the code license, the asset license if different, and the date verified. If something is not verified, mark it Unverified.
4. **Licenses.** Re-read the LICENSE file of any library whose entry changed. Update the "Notes on licenses" section if conditions changed.
5. **Regenerate.** Run `python3 scripts/build_sources.py` to rebuild SOURCES.md from the reference files.
6. **Changelog.** Add a dated entry to CHANGELOG.md, even if it says "no changes".

## Conventions

- README.md follows the Standard Readme section order. CHANGELOG.md follows Keep a Changelog. Sources are listed in SOURCES.md.
- The number of Stitch skills is stated in `stitch-skills/README.md` only. Other files link there instead of repeating the number.

## What is not automated

- Stitch and library changes are found by hand during the weekly review.
- The acceptance prompts in `skills/ui-design-engineer/references/evals.md` are run by hand.
- The example designs in `images/examples/` have no design specification yet (tokens, type, spacing). They are inspiration images only.
