<div align="center">

<img src="assets/banner.svg" alt="ui-craft-for-agents: An agent skill for interfaces that look designed: craft rules, a scoring rubric and a review checklist." width="100%" />

# ui-craft-for-agents

**An agent skill for interfaces that look designed: craft rules, a scoring rubric and a review checklist.**

[![License](https://img.shields.io/github/license/S3EDV1/ui-craft-for-agents?style=for-the-badge&label=license)](LICENSE)
[![Validation](https://img.shields.io/github/actions/workflow/status/S3EDV1/ui-craft-for-agents/validation.yml?style=for-the-badge&label=validation)](../../actions/workflows/validation.yml)
[![Link check](https://img.shields.io/github/actions/workflow/status/S3EDV1/ui-craft-for-agents/link-check.yml?style=for-the-badge&label=links)](../../actions/workflows/link-check.yml)
[![Last commit](https://img.shields.io/github/last-commit/S3EDV1/ui-craft-for-agents?style=for-the-badge)](../../commits)

![Version](https://img.shields.io/badge/version-1.1.1-4f8cff?style=for-the-badge)](CHANGELOG.md)

[Overview](#-overview) • [Quick start](#-quick-start) • [Usage](#-usage) • [Structure](#-project-structure) • [Contributing](#-contributing)

</div>

An open-source design skill for AI coding agents. It guides interface planning, design-token decisions, library selection, implementation, and screenshot-based review to help agents produce more intentional, less generic UIs.
It comes with reference files for React and Tailwind component collections, animation and motion libraries, Arabic and RTL interfaces, and Google Stitch's agent skills.

<p align="center">
  <a href="https://github.com/S3EDV1/ui-craft-for-agents/actions/workflows/validation.yml"><img alt="Validation" src="https://img.shields.io/github/actions/workflow/status/S3EDV1/ui-craft-for-agents/validation.yml?branch=main&label=validation"></a>
  <a href="https://github.com/S3EDV1/ui-craft-for-agents/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/github/license/S3EDV1/ui-craft-for-agents"></a>
  <a href="https://github.com/S3EDV1/ui-craft-for-agents/releases"><img alt="Release" src="https://img.shields.io/github/v/release/S3EDV1/ui-craft-for-agents?label=release"></a>
  <a href="https://github.com/S3EDV1/ui-craft-for-agents/actions/workflows/link-check.yml"><img alt="Sources status" src="https://img.shields.io/github/actions/workflow/status/S3EDV1/ui-craft-for-agents/link-check.yml?branch=main&label=sources%20links"></a>
  <a href="https://github.com/S3EDV1/ui-craft-for-agents/blob/main/CHANGELOG.md"><img alt="Last updated" src="https://img.shields.io/github/last-commit/S3EDV1/ui-craft-for-agents?label=last%20updated"></a>
</p>

<p align="center">
  <a href="#what-is-it">What is it</a> ·
  <a href="#install">Install</a> ·
  <a href="#how-to-use">How to use</a> ·
  <a href="#example-ui-designs">Examples</a> ·
  <a href="#react-component-collections">Components</a> ·
  <a href="#animation-and-motion-libraries">Motion</a> ·
  <a href="#arabic-and-rtl">Arabic and RTL</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#compatibility-licenses-and-sources">Sources</a>
</p>

> [!NOTE]
> Every link in this repository is checked by CI; a dead link fails the build.

## 🧭 How it works

```mermaid
flowchart LR
  A[request] --> B[skill rules]
  B --> C[review checklist]
  C --> D[score]
```

## ✨ Overview
AI-built interfaces tend to look the same. This repo is a reference for avoiding that, written to be read by a person or a coding agent before a UI task starts.

An agent uses it by loading the skill [`ui-design-engineer`](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/SKILL.md). The skill gives it a workflow (direction, tokens, library choice, build, visual review, honest report) and points to the reference files only when a step needs them. Sources are listed in [SOURCES.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/SOURCES.md). Reference tables are generated from one data file, and CI checks file structure, generated content consistency, and links. Source accuracy and library changes still require periodic manual verification.

- A self-contained skill: copy one folder and everything it refers to comes with it.
- Licenses are read from each project and noted with their conditions, including code vs asset differences.
- Versions, peer dependencies and sizes come from the npm registry and Bundlephobia, with the date they were read.
- What is not known is said so: SSR support is not recorded, and unverified items are marked unverified.

**What this is not.** It is not a component package you install with npm, not an MCP server, and not a hosted design builder.

## Install

For an interactive install, run:

```bash
npx skills add S3EDV1/ui-craft-for-agents --skill ui-design-engineer
```

The interactive flow has not been tested. To skip the prompts and target Claude Code, use:

```bash
npx skills add S3EDV1/ui-craft-for-agents --skill ui-design-engineer -a claude-code -y --copy
```

Tested on 2026-12-05 with the skills CLI for the Claude Code target only: the repo was cloned, the skill was discovered, and the full skill folder was copied to `.claude/skills/ui-design-engineer`. Other agent targets have not been tested.

For other agents, manual installation is provided as a general fallback, not as a verified installation path. Copy the skill folder to the location supported by your agent, then confirm that the agent can discover and read SKILL.md and its referenced files.

## Project facts

| | |
|---|---|
| Name | UI Craft for Agents |
| Type | Agent Skill (Agent Skills format) with reference files and a data file |
| Skill name | `ui-design-engineer` |
| Format | `SKILL.md` plus `references/`, `data/` and `assets/` in one folder |
| Audience | AI coding agents, and the developers who use them |
| License | MIT for the original text, scripts and skill files. Third-party libraries and linked resources keep their own licenses. |
| Last reviewed | 2026-12-05 |

## Usage

- **Which reference when.** Starting a UI task: open the skill and follow its steps in order. Choosing a library: `references/library-choice.md`. Arabic or RTL: `references/rtl-arabic.md`. Checking your own output: `references/visual-review.md`.
- **Choosing between libraries.** Use what the project already has, then plain CSS or the platform's own animation, then one engine chosen by the job. Do not combine Motion, GSAP and Lenis by default.
- **Checking compatibility.** Compare the project's React or React Native version with the peer ranges in the motion table. SSR support and Tailwind compatibility are not recorded, so read the project's docs and test it.
- **Never invent sources.** If a library, license or version is not in the references or `data/sources.json`, say it is unverified. Do not fill the gap from memory.

## Project structure

```text
ui-craft-for-agents/
├── .editorconfig
├── .github/
├── .gitignore
├── .pre-commit-config.yaml
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── MAINTENANCE.md
├── NOTICE.md
├── README.md
├── SECURITY.md
├── SOURCES.md
├── assets/
├── evals/
├── llms.txt
├── scripts/
├── skills/
```

## Example UI designs

Four illustrative interface designs included as visual references. They demonstrate example layouts and interface states, not verified outputs produced by the skill. Click an image to view the full-size version.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-1.png"><img src="assets/showcase/design-1-thumb.jpg" alt="Arabic video editor with a scene properties panel, a vertical video preview, a three-track timeline, a media library and export settings." width="440"></a><br>
      <sub>Video editor with a scene timeline, media library and export settings</sub>
    </td>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-2.png"><img src="assets/showcase/design-2-thumb.jpg" alt="Three screens showing a translation project's progress steps, source captions beside English translations in a review table, and export settings." width="440"></a><br>
      <sub>Translation review with source captions beside English translations</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-3.png"><img src="assets/showcase/design-3-thumb.jpg" alt="Three screens showing a server location list, secure connection status with speed and session information, and privacy controls." width="440"></a><br>
      <sub>Connection status, server list and privacy controls</sub>
    </td>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-4.png"><img src="assets/showcase/design-4-thumb.jpg" alt="Audio editor showing original and cleaned waveforms on a timeline, a voice profile with tone and pitch controls, and export and recording options." width="440"></a><br>
      <sub>Audio editor with original and cleaned waveforms, voice profile and export</sub>
    </td>
  </tr>
</table>

## What's included

| Category | What is included | Link |
|---|---|---|
| Agent skill | The workflow, library-choice rules and acceptance prompts | [SKILL.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/SKILL.md) |
| Component references | Links to third-party copy-paste animated component collections, transitions, loaders and icon sets, with license limits | [ui-component-collections.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/references/ui-component-collections.md) |
| Motion | Animation engines by job, with licenses and a compatibility table | [motion-engines.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/references/motion-engines.md) |
| Design references | Design system basics, visual review checklist, summary of Google Stitch's agent skills | [design-system.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/references/design-system.md), [stitch-skills.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/references/stitch-skills.md) |
| Arabic and RTL | A checklist for right-to-left interfaces | [rtl-arabic.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/references/rtl-arabic.md) |
| Sources and data | Every source URL, and the data file the tables are built from | [SOURCES.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/SOURCES.md), [sources.json](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/data/sources.json) |
| Checks | Link checker, skill validator, eval runner and fixtures | [MAINTENANCE.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/MAINTENANCE.md), [evals/README.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/evals/README.md) |
| For AI assistants | A plain summary of the repo with links | [llms.txt](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/llms.txt) |

## References

### React component collections

Copy-paste collections for React and Tailwind, plus CSS effects, loaders and animated icons. Each entry says what its license allows. Code and asset licenses can differ, so read the notes before shipping. Details: [ui-component-collections.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/references/ui-component-collections.md).

### Animation and motion libraries

Engines for React, scroll and timeline work, vector animation, 3D and React Native, each with a start-with-this-job guide. The compatibility table lists version, peer ranges, dependencies and package size. Details: [motion-engines.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/references/motion-engines.md).

### Arabic and RTL

A checklist for right-to-left interfaces: direction, logical CSS properties, mixed Arabic and English text, mirrored icons, numbers and review in RTL. It is a checklist, not a localization library. Details: [rtl-arabic.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/references/rtl-arabic.md).

### Google Stitch references

Short original summaries of Google Stitch's agent skills and docs pages, each linked to the official page, including the taste skill that steers a project away from the generic AI look. Details: [stitch-skills.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/references/stitch-skills.md).

## Compatibility, licenses and sources

Every source URL is in [SOURCES.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/SOURCES.md), built from [sources.json](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/skills/ui-design-engineer/data/sources.json). License notes and their conditions are in the component and motion reference files. A license shown in a table is the npm field only: the LICENSE file in each project decides.

---

## FAQ

**What is it?**
An Agent Skill plus reference files that tell an AI coding agent how to design and review a UI: a workflow, rules for choosing libraries, and checklists. It is guidance, not code you run.

**How do I install it?**
Run `npx skills add S3EDV1/ui-craft-for-agents --skill ui-design-engineer`, or copy the folder `skills/ui-design-engineer/` by hand. See [Install](#install).

**Which agents does it work with?**
It works with agents that load the open Agent Skills format (a folder with a SKILL.md). This repo has only tested the install into Claude Code. It has not tested how well any specific agent follows the skill.

**Does it include React components?**
No. It does not ship component code. It points to free React and Tailwind collections, says what each license allows, and tells the agent how to choose.

**Does it cover Arabic and RTL?**
Yes, as a checklist and a review step. It is not a translation or localization tool.

**Does it cover React Native?**
Partly. The motion references list React Native animation libraries (Reanimated, Gesture Handler, Skia and others) with their peer ranges, and the Stitch summary includes the react-native skill. There is no list of React Native component kits.

**Is everything MIT?**
No. The original text, scripts and skill files are MIT. Third-party libraries and linked resources keep their own licenses, and some add conditions. React Bits and Animate UI, for example, are MIT with a Commons Clause condition.

**Does it guarantee good designs?**
No. It gives an agent a process and checks. The evals are static checks on files an agent produced, they do not run an agent, and no agent results are stored here. These checks verify whether generated files meet selected structural and implementation criteria. They do not measure whether using the skill produces better results than working without it.

---

## Maintenance

Last review: 2026-12-05. Links are checked on every push, pull request and each Saturday. Stitch and library changes are reviewed by hand each week. What is automated and what is not: [MAINTENANCE.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/MAINTENANCE.md). History: [CHANGELOG.md](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/CHANGELOG.md).

**License.** The original text, scripts and skill files are under the [MIT License](https://github.com/S3EDV1/ui-craft-for-agents/blob/main/LICENSE). The third-party libraries and sites this repo links to keep their own licenses. Stitch is a Google product, and the taste skill is by Leon Lin. The MIT License applies to the original text, scripts, and skill files only. It does not grant reuse rights for images or other visual assets. Reuse rights for these assets have not been verified.

**Contributing.** Suggestions are welcome as issues. A library belongs here if it is free for commercial use, actively maintained, and has an official site or repo.

<details>
<summary>Repo layout</summary>

```
assets/                     banner image and showcase thumbnails
skills/ui-design-engineer/  the agent skill: SKILL.md, references/, data/, assets/examples/
evals/                      eval cases, runner and fixtures
scripts/                    link checker, SOURCES builder, skill validator
llms.txt  SOURCES.md  MAINTENANCE.md  CHANGELOG.md  LICENSE  NOTICE.md
```

</details>

## 🗺 Roadmap

Nothing scheduled; the `[Unreleased]` section of [CHANGELOG.md](CHANGELOG.md) is where the next change lands.

## 🤝 Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). One pull request, one idea. Security reports go through [SECURITY.md](SECURITY.md), never a public issue.

## 📄 License

MIT, see [LICENSE](LICENSE).

## 🧭 Maintenance

Maintained by [@S3EDV1](https://github.com/S3EDV1). Issues are triaged weekly.
