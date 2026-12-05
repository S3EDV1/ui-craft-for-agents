# CHANGELOG

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## 2026-12-05 (review fixes)
Fixes after a strict external review. Each claim was checked against its source before changing anything.
- Added the agent skill `skills/ui-design-engineer` (SKILL.md with workflow, library-choice rules, design system, visual review, Arabic/RTL checklist, manual acceptance prompts), following the Agent Skills specification.
- Fixed the Stitch skills list: the official skills repo packages 16 skills (react-native, react-vite-dashboard and site-md were missing here). The docs reference page still lists 13, and the summary now says so.
- Made `scripts/check_links.sh` exit 1 on any failed link, with a reasoned allowlist for hosts that block scripts (uiverse.io). Replaced the hardcoded link-count badge with a GitHub Actions status badge. Added `.github/workflows/link-check.yml` (push, weekly, manual).
- Fixed license wording: React Bits and Animate UI are MIT + Commons Clause Condition (scope read from each LICENSE.md), code vs asset licenses are separated, unverified items are marked. Added licenses and status notes for the EXTRAS tools. Added a LICENSE file (MIT) for the repo's own content.
- Replaced the "Motion + GSAP + Lenis" default stack with per-job starting points and a warning against combining them by default.
- Rebuilt SOURCES.md from the reference files with `scripts/build_sources.py` (one row per tool, no empty descriptions).
- Rewrote MAINTENANCE.md to say what is automated and what is manual. Fixed its numbering.
- Not changed: the claim that stitch.google.com links should be stitch.withgoogle.com. The old domain redirects to stitch.google.com, so the current links are the final ones.

## 2026-12-05 (later)
- Rewrote the README intro and the GitHub description and topics.
- Removed the earlier sample Stitch preview images and the Previews section. Only the 4 approved example designs remain.
- Added 4 example designs (iOS Arabic video editor, Android dubbing, Windows VPN, Mac voice changer) in images/examples/ and a README section.

## 2026-12-05
- Replaced the copied Stitch docs with short original summaries and source links (stitch-skills/README.md). Git history was reset so the copies are not kept.
- Redesigned README to follow the Standard Readme spec (badges, short description, table of contents, tables, previews section). Repo made public.
- Added Stitch design screenshots (images/) to the README Previews section, with the overview cropped to the screens only.
- Added SOURCES.md, MAINTENANCE.md and CHANGELOG.md.
- Added scripts/check_links.sh.
- Re-verified all URLs in the repo: all returned 200 except uiverse.io (403 to scripts, bot protection; opens in a browser and was checked earlier). No dead links found.
