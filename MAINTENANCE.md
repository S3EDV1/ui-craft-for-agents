# MAINTENANCE

What is automated and what is manual. Nothing here is claimed unless it exists in the repo.

## Automated (GitHub Actions)

Two workflows in `.github/workflows/`: `validation.yml` runs on every push to main, every pull request and on demand. `link-check.yml` runs on the same triggers and every Saturday at 07:00 UTC.

- **Validation (validation.yml):** `python3 scripts/build_sources.py --check` (SOURCES.md and the generated tables match `skills/ui-design-engineer/data/sources.json`), `python3 scripts/check_skill.py` (frontmatter and folder name, every path in the skill resolves inside the skill folder, relative links and image paths exist, Stitch counts match the data file, the README "Last review" date matches the data file, README anchors have headings, `blob/main` links in README.md and llms.txt point to existing files) and `python3 evals/run_evals.py selftest` (the eval checks work on their pass and fail fixtures).
- **Link check (link-check.yml):** `scripts/check_links.sh` reads every URL in the Markdown files and exits 1 if any is not OK. A 403 is excused only for hosts listed with a reason in `scripts/link-allowlist.txt` (today: uiverse.io, which blocks command-line clients). Re-check allowlisted hosts by hand in a browser.

The README badges show the latest result of each workflow.

## Manual weekly review

The Saturday review is done by the repo owner's assistant, not by GitHub. Each review:

1. **Links.** Check the latest link-check run, or run `scripts/check_links.sh`. Fix moved URLs and remove dead ones from the reference files.
2. **Stitch skills.** Compare the skills repo (<https://github.com/google-labs-code/stitch-skills>, the list of skills under `plugins/`) and the docs reference page (needs a real browser, the site is script-rendered) with `skills/ui-design-engineer/data/sources.json` and `references/stitch-skills.md`. Update the data file and the summary in your own words. Never paste Google's page text, because this repo is public. If the repo and the docs page disagree, say so in the file.
3. **Libraries.** Look for notable new or changed animation engines and free UI component libraries. Add one only if it is free for commercial use under a license you have read, has an official site or repo, and shows recent activity on GitHub. Record the code license, the asset license if different, and the date verified. If something is not verified, mark it Unverified.
4. **Licenses.** Re-read the LICENSE file of any library whose entry changed. Update the "Notes on licenses" section if conditions changed.
5. **Regenerate.** Edit `skills/ui-design-engineer/data/sources.json` (Stitch list, library entries, versions), then run `python3 scripts/build_sources.py` to rebuild SOURCES.md and the generated tables. To refresh the compatibility table, re-read each package's latest version, peer dependencies and size from the npm registry and Bundlephobia and update its `npm` entry in the data file.
6. **README and llms.txt.** Keep the facts in `llms.txt` and the README facts table and FAQ in step with the skill. **README date.** Set `checked` in the data file and the "Last review" date in README.md to the review date (CI fails if they differ).
7. **Changelog.** Add a dated entry to CHANGELOG.md, even if it says "no changes".

## Conventions

- CHANGELOG.md follows Keep a Changelog. Sources are listed in SOURCES.md.
- The Stitch skills list lives in the data file. The count sentence in `references/stitch-skills.md` must match it (CI checks this). Other files link there instead of repeating the number.
- The skill folder must stay self-contained: nothing in it may point outside the folder.

## What is not automated

- Stitch and library changes are found by hand during the weekly review, and the compatibility data is refreshed by hand.
- SSR support and framework-specific behavior of the libraries are not recorded.
- Running an agent on the eval prompts is manual. `evals/` checks the files an agent produced with static heuristics. No agent results are stored, and design quality still needs a human review.
