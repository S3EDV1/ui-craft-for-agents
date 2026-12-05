<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" alt="UI Design Toolkit: skills, motion engines and free components for UIs that look designed." width="900">
  </picture>
</p>

<p align="center">
  <b>UI Design Toolkit</b><br>
  Skills, motion engines and free components for UIs that look designed.
</p>

<p align="center">
  <a href="https://github.com/S3EDV1/ui-design-toolkit/actions/workflows/validation.yml"><img alt="Validation" src="https://img.shields.io/github/actions/workflow/status/S3EDV1/ui-design-toolkit/validation.yml?branch=main&label=validation"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/S3EDV1/ui-design-toolkit"></a>
  <a href="https://github.com/S3EDV1/ui-design-toolkit/releases"><img alt="Release" src="https://img.shields.io/github/v/release/S3EDV1/ui-design-toolkit?label=release"></a>
  <a href="https://github.com/S3EDV1/ui-design-toolkit/actions/workflows/link-check.yml"><img alt="Sources status" src="https://img.shields.io/github/actions/workflow/status/S3EDV1/ui-design-toolkit/link-check.yml?branch=main&label=sources%20links"></a>
  <a href="https://github.com/S3EDV1/ui-design-toolkit/commits/main"><img alt="Last updated" src="https://img.shields.io/github/last-commit/S3EDV1/ui-design-toolkit?label=last%20updated"></a>
</p>

<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#design-references">Design references</a> ·
  <a href="#components">Components</a> ·
  <a href="#motion">Motion</a> ·
  <a href="#agent-usage">Agent usage</a> ·
  <a href="#sources-and-maintenance">Sources</a>
</p>

## Overview

AI-built interfaces tend to look the same. This repo is a reference for avoiding that, written to be read by a person or a coding agent before a UI task starts. Inside is a skill in the Agent Skills format, summaries of Google Stitch's agent skills, a shortlist of animation engines with a compatibility table, and free component collections with their license limits.

An agent uses it by loading [`skills/ui-design-engineer`](skills/ui-design-engineer/SKILL.md), which gives it a workflow (direction, tokens, library choice, build, visual review, honest report) and points to the references only when a step needs them. Information is trustworthy because every source is listed in [SOURCES.md](SOURCES.md), the tables are built from one data file, and CI checks the layout, the generated files and every link.

- A self-contained skill: copy one folder and everything it refers to comes with it.
- Licenses are read from each project and noted with their conditions, including code vs asset differences.
- Versions, peer dependencies and sizes come from the npm registry and Bundlephobia, with the date they were read.
- What is not known is said so: SSR support is not recorded, and unverified items are marked unverified.

## Visual showcase

Four example designs that show what can be built with this repo. Click an image to open it full size.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-1.png"><img src="skills/ui-design-engineer/assets/examples/design-1.png" alt="Example design 1: dark interface with a warm coral to amber accent" width="440"></a><br>
      <sub>Dark, warm coral to amber accent</sub>
    </td>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-2.png"><img src="skills/ui-design-engineer/assets/examples/design-2.png" alt="Example design 2: light green and amber interface" width="440"></a><br>
      <sub>Light and dark greens with amber</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-3.png"><img src="skills/ui-design-engineer/assets/examples/design-3.png" alt="Example design 3: deep navy interface with a violet accent" width="440"></a><br>
      <sub>Deep navy with a violet accent</sub>
    </td>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-4.png"><img src="skills/ui-design-engineer/assets/examples/design-4.png" alt="Example design 4: soft lilac interface with a pink to violet gradient" width="440"></a><br>
      <sub>Soft lilac, pink to violet gradient</sub>
    </td>
  </tr>
</table>

## Reference categories

| Category | What is included | Link |
|---|---|---|
| Design references | Summary of Google Stitch's agent skills, design system basics, visual review checklist, Arabic/RTL checklist | [stitch-skills.md](skills/ui-design-engineer/references/stitch-skills.md), [design-system.md](skills/ui-design-engineer/references/design-system.md) |
| Components | Free copy-paste animated components, transitions, loaders, animated icons, with license limits | [ui-component-collections.md](skills/ui-design-engineer/references/ui-component-collections.md) |
| Motion | Animation engines by job, with licenses and a compatibility table | [motion-engines.md](skills/ui-design-engineer/references/motion-engines.md) |
| Agent skill | The workflow, library-choice rules and acceptance prompts | [SKILL.md](skills/ui-design-engineer/SKILL.md) |
| Sources and data | Every source URL, and the data file the tables are built from | [SOURCES.md](SOURCES.md), [sources.json](skills/ui-design-engineer/data/sources.json) |
| Checks | Link checker, skill validator, eval runner and fixtures | [scripts/](scripts/), [evals/](evals/README.md) |

### Design references

The Stitch summary lists the skills in your own words with links to the official pages, including the taste skill that steers a project away from the generic AI look. The design system and review files say what to write down before building and what to check after.

### Components

Copy-paste collections for React and Tailwind, plus CSS effects, loaders and animated icons. Each entry says what its license allows. Code and asset licenses can differ, so read the notes before shipping.

### Motion

Engines for React, scroll and timeline work, vector animation, 3D and React Native, each with a start-with-this-job guide. The compatibility table lists version, peer ranges, dependencies and package size.

---

## Agent usage

- **Which reference when.** Starting a UI task: open the skill and follow its steps in order. Choosing a library: `references/library-choice.md`. Arabic or RTL: `references/rtl-arabic.md`. Checking your own output: `references/visual-review.md`.
- **Choosing between libraries.** Use what the project already has, then plain CSS or the platform's own animation, then one engine chosen by the job. Do not combine Motion, GSAP and Lenis by default.
- **Checking compatibility.** Compare the project's React or React Native version with the peer ranges in the motion table. SSR support and Tailwind compatibility are not recorded, so read the project's docs and test it.
- **Never invent sources.** If a library, license or version is not in the references or `data/sources.json`, say it is unverified. Do not fill the gap from memory.

To install, copy `skills/ui-design-engineer/` to where your agent loads skills from. The location depends on the agent.

---

## Sources and maintenance

Last review: 2026-12-05. Links are checked on every push, pull request and each Saturday. Stitch and library changes are reviewed by hand each week. What is automated and what is not: [MAINTENANCE.md](MAINTENANCE.md). History: [CHANGELOG.md](CHANGELOG.md). Every source: [SOURCES.md](SOURCES.md).

**License.** The original text, scripts, skill files and example images are under the [MIT License](LICENSE). The third-party libraries and sites this repo links to keep their own licenses. Stitch is a Google product, and the taste skill is by Leon Lin.

**Contributing.** Suggestions are welcome as issues. A library belongs here if it is free for commercial use, actively maintained, and has an official site or repo.

<details>
<summary>Repo layout</summary>

```
assets/                     banner images (light and dark)
skills/ui-design-engineer/  the agent skill: SKILL.md, references/, data/, assets/examples/
evals/                      eval cases, runner and fixtures
scripts/                    link checker, SOURCES builder, skill validator
SOURCES.md  MAINTENANCE.md  CHANGELOG.md  LICENSE
```

</details>
