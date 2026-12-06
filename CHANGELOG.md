# CHANGELOG

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## 2026-12-05 (repo review fixes)
- Added a statement that the MIT License covers text, scripts and skill files only and that reuse rights for the images have not been verified (LICENSE, README, llms.txt).
- README: manual install is described as an unverified fallback. Added a note that the evals do not measure whether the skill improves results (README FAQ, evals/README.md). Reworded the lead-in to the example images.
- README sections reordered: What is it, Install, Project facts, How to use, Example UI designs, What's included, References, Compatibility, FAQ, Maintenance.

## [1.1.1] - 2026-12-05, new example designs
- Replaced the four example designs and their README thumbnails with four new designs, all at 1200x896. Added captions and alt text describing what each design shows. Removed the thumbnail crop assets, the cropping step in make_showcase_thumbs.sh, and the README line explaining the crops.
- Revised the four example designs, correcting twelve text issues across the interfaces and reframing the video editor so its windows fill the frame.

## 2026-12-05 (review round 6 fixes)
- README: one line under the example images explains that thumbnails 3 and 4 are crops of one window. SKILL.md `metadata.version` is now 1.1.0 for the v1.1.0 release.
- SOURCES.md no longer cuts license text at 160 characters, so the redistribution limits of React Bits and Animate UI are shown in full.
- `check_skill.py` now rejects dates that are not real calendar dates (for example 2026-99-99).
- Both workflows use `actions/checkout@v7` (Node 24) and `permissions: contents: read`.
- README: the intro and the components row no longer imply guaranteed results or shipped components, and the four example images have alt text that says what each screen shows. `llms.txt` scopes the MIT license to the text, scripts and skill files. `evals/README.md` says all six prompts are in `references/evals.md`. The banner pill says "32 motion resources".
- The uiverse.io 403 exception stays: it still answers 403 to command-line clients (tested 4 times on 2026-12-05).

## 2026-12-05 (dark banner only)
- Only the dark banner is kept, for both GitHub themes. The light SVG, the `<picture>` element and the light branch of `scripts/make_banner.py` were removed.

## 2026-12-05 (new banner, showcase crops)
- New light and dark banner (`assets/banner-*.svg`, built by `scripts/make_banner.py`): project name as outlines of Inter ExtraBold (SIL Open Font License; the font file is not stored here), other text on the system font stack, three fanned cards on the right. Pills: MIT · text & code, 16 Stitch skills (the count in `data/sources.json`), 32 motion resources (the 32 entries in the motion list: 24 npm packages with recorded versions, and 8 other entries that are platform or web APIs or packages without npm data).
- Showcase: designs 3 and 4 are wide three-window strips. Their thumbnails now use one window each (`assets/showcase/design-3-crop.png`, `design-4-crop.png`), so the text is readable. The thumbnails still open the unchanged full-size originals.

## 2026-12-05 (display name)
- The project display name is now "UI Craft for Agents" to match the repo name: README H1 and facts table, `llms.txt`, and the banner alt text. The intro starts with "An open-source UI design skill for AI coding agents". The skill name and folder stay `ui-design-engineer`.

## 2026-12-05 (repo rename)
- The repository was renamed in place from `ui-design-toolkit` to `ui-craft-for-agents` (same owner). GitHub redirects the old URL. README links and badges, `llms.txt`, the install command, every `blob/main` URL, the `repo` field in `SKILL.md` and the URLs in `check_skill.py` and `check_links.sh` now use the new name. The skill folder and skill name are unchanged: `ui-design-engineer`. The install command is the same as before with the new repo name and was re-run after the rename: it copied all 14 skill files to `.claude/skills/ui-design-engineer`.

## 2026-12-05 (review round 5b fixes)
- Wording fixes from the round 5b review: SKILL.md compatibility no longer claims it works in any agent; the README no longer calls the information trustworthy and states what CI does and does not check; the install section says only the Claude Code target was tested and the interactive flow was not; the example images are described as illustrative UI designs; the MIT statement covers the original text, scripts and skill files, and third-party libraries and linked resources keep their own licenses.
- `check_skill.py` also validates the npm version format (x.y.z), the published date and that `runtime_deps` is an integer, in the full data-file check.

## 2026-12-05 (review round 5a fixes)
- Evals: the reduced-motion check now also detects hand-written `requestAnimationFrame` animation loops. New fixtures `js-animation/fail-raf` (no reduced-motion handling, must fail) and `js-animation/pass-raf` (handles it, must pass). The selftest now runs every `fail-*` and `pass-*` fixture folder.
- `check_skill.py` now validates every record type in `data/sources.json`: motion and component records (names unique, URLs, required text), npm records, Stitch pages, skills, community and conventions entries. The check also reports problems in the README and llms.txt `blob/main` link check, which had been placed after the exit point and never ran; it runs now. The new validation found one record with no URL (tw-animate-css), now filled with its repository URL that was already cited in the references.

## 2026-12-05 (SEO and GEO batch)
- GitHub description and topics set. README: real H1, plain intro, descriptive H2 sections, a project facts table, an eight-question FAQ and a tested install command (`npx skills add`, tested into Claude Code only).
- New `llms.txt` with facts, links to all reference files and a scope and limitations list. Internal file links use `blob/main`. Reference files end with a "Related references" list (relative links, so the skill folder stays self-contained).
- `check_skill.py` checks that `blob/main` links in README.md and llms.txt point to existing files; `check_links.sh` skips them and also reads llms.txt.

## 2026-12-05 (showcase grid)
- The README showcase now uses thumbnails of the same size (`assets/showcase/`, built by `scripts/make_showcase_thumbs.sh`), so the 2x2 grid is even. Each thumbnail still opens the unchanged full-size image in `skills/ui-design-engineer/assets/examples/`.

## 2026-12-05 (review round 4)
- Evals: the reduced-motion check now also detects JavaScript animation (`element.animate()`, GSAP, Motion, anime.js, React Spring imports and animation packages in `package.json`), and a new `js-animation` case has pass and fail fixtures. The selftest coverage now covers every name the one-engine check counts (the data file plus the aliases), not only the data file.
- `check_skill.py` validates the structure of `data/sources.json`: every measured size needs a source and a date, and sizes must be sane (0 < gzip <= min).
- Link check: the "last updated" badge now links to CHANGELOG.md, because GitHub answered the commits page with HTTP 429 to the Actions runner and failed the run. `check_links.sh` now retries up to 3 times and waits longer on 429.
- The README claim that mobile has no copy-paste component kits was already removed in the README redesign. No such claim remains.

## 2026-12-05 (README redesign)
- New README: original light and dark SVG banner (`assets/`) served through `<picture>`, one badge row (validation, license, release, sources links, last updated), a quick-nav row, a short overview, a clickable table of the 4 example images, a reference categories table, a short agent usage section and a sources and maintenance section. The old Standard Readme layout and its badge were dropped.
- Split the workflow in two: `validation.yml` (skill, generated files, evals) and `link-check.yml` (links, weekly). Each has its own badge.
- `check_skill.py` now also checks image paths in HTML, that the README "Last review" date matches the data file, and that README anchors have headings.

## 2026-12-05 (review round 3)
- Fixed `references/library-choice.md`: it told the agent to compare a Tailwind version against a table with no Tailwind data. It now points to the React and React Native peer ranges and says SSR and Tailwind compatibility are not recorded.
- The eval runner no longer uses a hardcoded list of animation libraries. It derives them from the data file, and `selftest` now fails if any engine in the data is not counted by the one-engine check (this caught `rive-react-native`). Tools that are not engines (Leva, use-gesture, Gesture Handler, tw-animate-css) are marked `counts_as_engine: false` in the data file.
- Compatibility table: separate React and React Native peer columns, and a per-row size source (Bundlephobia link) with the date it was read.

## 2026-12-05 (review round 2)
Fixes after a second review. Each point was checked against the repo first.
- Made the skill portable. Its references, data and example images now live inside `skills/ui-design-engineer/` (`references/`, `data/`, `assets/examples/`), and nothing in SKILL.md points outside the folder. The old `animation/`, `stitch-skills/` and `images/` folders were moved into it.
- One data file, `skills/ui-design-engineer/data/sources.json`, is now the source for SOURCES.md, the Stitch pages table, the Stitch skills table and the compatibility table. `scripts/build_sources.py` builds them, and `--check` fails if they are stale.
- Added a compatibility table for the motion engines: latest version, publish date, license field, React peer range, runtime dependencies and package size, read from the npm registry and the Bundlephobia API on 2026-12-05. SSR support is not recorded, because it needs a test per framework. Native tools without an npm package are not in the table.
- Added `scripts/check_skill.py`: frontmatter and folder name, every path in the skill resolves inside the skill folder, relative Markdown links exist, the Stitch skill count matches the data file.
- Added `evals/` with five cases, a runner that checks the files an agent produced, and pass and fail fixtures that CI runs to test the checks themselves. These are static checks. They do not run an agent, and no agent results are stored.
- The link workflow now also runs on pull requests, together with the skill and generated-file checks.
- Example designs: the README now shows the four images as a plain showcase. Platform labels and app names were removed from the text and the image files were renamed.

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
- Added 4 example designs and a README section for them.

## 2026-12-05
- Replaced the copied Stitch docs with short original summaries and source links (the Stitch skills summary). Git history was reset so the copies are not kept.
- Redesigned README to follow the Standard Readme spec (badges, short description, table of contents, tables, previews section). Repo made public.
- Added Stitch design screenshots (images/) to the README Previews section, with the overview cropped to the screens only.
- Added SOURCES.md, MAINTENANCE.md and CHANGELOG.md.
- Added scripts/check_links.sh.
- Re-verified all URLs in the repo: all returned 200 except uiverse.io (403 to scripts, bot protection; opens in a browser and was checked earlier). No dead links found.
