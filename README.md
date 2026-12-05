<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" alt="UI Design Toolkit: skills, motion engines and free components for UIs that look designed." width="900">
  </picture>
</p>

# UI Design Toolkit for AI Coding Agents

An open-source Agent Skill that gives AI coding agents a design workflow, library-choice rules and review steps for building UIs that do not look generated.
It comes with reference files for React and Tailwind component collections, animation and motion libraries, Arabic and RTL interfaces, and Google Stitch's agent skills.

<p align="center">
  <a href="https://github.com/S3EDV1/ui-design-toolkit/actions/workflows/validation.yml"><img alt="Validation" src="https://img.shields.io/github/actions/workflow/status/S3EDV1/ui-design-toolkit/validation.yml?branch=main&label=validation"></a>
  <a href="https://github.com/S3EDV1/ui-design-toolkit/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/github/license/S3EDV1/ui-design-toolkit"></a>
  <a href="https://github.com/S3EDV1/ui-design-toolkit/releases"><img alt="Release" src="https://img.shields.io/github/v/release/S3EDV1/ui-design-toolkit?label=release"></a>
  <a href="https://github.com/S3EDV1/ui-design-toolkit/actions/workflows/link-check.yml"><img alt="Sources status" src="https://img.shields.io/github/actions/workflow/status/S3EDV1/ui-design-toolkit/link-check.yml?branch=main&label=sources%20links"></a>
  <a href="https://github.com/S3EDV1/ui-design-toolkit/blob/main/CHANGELOG.md"><img alt="Last updated" src="https://img.shields.io/github/last-commit/S3EDV1/ui-design-toolkit?label=last%20updated"></a>
</p>

<p align="center">
  <a href="#what-is-it">What is it</a> ·
  <a href="#install">Install</a> ·
  <a href="#example-ui-designs">Examples</a> ·
  <a href="#react-component-collections">Components</a> ·
  <a href="#animation-and-motion-libraries">Motion</a> ·
  <a href="#arabic-and-rtl">Arabic and RTL</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#compatibility-licenses-and-sources">Sources</a>
</p>

## What is it

AI-built interfaces tend to look the same. This repo is a reference for avoiding that, written to be read by a person or a coding agent before a UI task starts.

An agent uses it by loading the skill [`ui-design-engineer`](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/SKILL.md). The skill gives it a workflow (direction, tokens, library choice, build, visual review, honest report) and points to the reference files only when a step needs them. The information is trustworthy because every source is listed in [SOURCES.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/SOURCES.md), the tables are built from one data file, and CI checks the layout, the generated files and every link.

- A self-contained skill: copy one folder and everything it refers to comes with it.
- Licenses are read from each project and noted with their conditions, including code vs asset differences.
- Versions, peer dependencies and sizes come from the npm registry and Bundlephobia, with the date they were read.
- What is not known is said so: SSR support is not recorded, and unverified items are marked unverified.

**What this is not.** It is not a component package you install with npm, not an MCP server, and not a hosted design builder.

### Project facts

| | |
|---|---|
| Name | UI Design Toolkit |
| Type | Agent Skill (Agent Skills format) with reference files and a data file |
| Skill name | `ui-design-engineer` |
| Format | `SKILL.md` plus `references/`, `data/` and `assets/` in one folder |
| Audience | AI coding agents, and the developers who use them |
| License | MIT for the original text, scripts, skill files and example images. Third-party libraries keep their own licenses. |
| Last reviewed | 2026-12-05 |

### Contents

| Category | What is included | Link |
|---|---|---|
| Agent skill | The workflow, library-choice rules and acceptance prompts | [SKILL.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/SKILL.md) |
| Components | Free copy-paste animated components, transitions, loaders, animated icons, with license limits | [ui-component-collections.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/references/ui-component-collections.md) |
| Motion | Animation engines by job, with licenses and a compatibility table | [motion-engines.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/references/motion-engines.md) |
| Design references | Design system basics, visual review checklist, summary of Google Stitch's agent skills | [design-system.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/references/design-system.md), [stitch-skills.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/references/stitch-skills.md) |
| Arabic and RTL | A checklist for right-to-left interfaces | [rtl-arabic.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/references/rtl-arabic.md) |
| Sources and data | Every source URL, and the data file the tables are built from | [SOURCES.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/SOURCES.md), [sources.json](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/data/sources.json) |
| Checks | Link checker, skill validator, eval runner and fixtures | [MAINTENANCE.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/MAINTENANCE.md), [evals/README.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/evals/README.md) |
| For AI assistants | A plain summary of the repo with links | [llms.txt](https://github.com/S3EDV1/ui-design-toolkit/blob/main/llms.txt) |

---

## Install

For coding agents that support the open Agent Skills format, one command copies the skill into your project:

```bash
npx skills add S3EDV1/ui-design-toolkit --skill ui-design-engineer
```

It asks which agents to link the skill to. To skip the prompts, name the agent: `npx skills add S3EDV1/ui-design-toolkit --skill ui-design-engineer -a claude-code -y --copy`. Tested on 2026-12-05 with the `skills` CLI: it cloned this repo, found the one skill, and copied the full folder (SKILL.md, references, data and example images) to `.claude/skills/ui-design-engineer`. Only the Claude Code target was tested.

To install by hand, copy `skills/ui-design-engineer/` to where your agent loads skills from. The location depends on the agent. The folder is self-contained, and CI checks that every path in it resolves inside it.

How an agent should use it:

- **Which reference when.** Starting a UI task: open the skill and follow its steps in order. Choosing a library: `references/library-choice.md`. Arabic or RTL: `references/rtl-arabic.md`. Checking your own output: `references/visual-review.md`.
- **Choosing between libraries.** Use what the project already has, then plain CSS or the platform's own animation, then one engine chosen by the job. Do not combine Motion, GSAP and Lenis by default.
- **Checking compatibility.** Compare the project's React or React Native version with the peer ranges in the motion table. SSR support and Tailwind compatibility are not recorded, so read the project's docs and test it.
- **Never invent sources.** If a library, license or version is not in the references or `data/sources.json`, say it is unverified. Do not fill the gap from memory.

## Example UI designs

Four example designs that show what can be built with this repo. Click an image to open it full size.

The four example designs were created in Google Stitch on the author's own account, using this repository's references as the main source. They are showcase visuals, not shipped products.

<table>
  <tr>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-1.png"><img src="assets/showcase/design-1-thumb.jpg" alt="Example design 1: dark interface with a warm coral to amber accent" width="440"></a><br>
      <sub>Dark, warm coral to amber accent</sub>
    </td>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-2.png"><img src="assets/showcase/design-2-thumb.jpg" alt="Example design 2: light green and amber interface" width="440"></a><br>
      <sub>Light and dark greens with amber</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-3.png"><img src="assets/showcase/design-3-thumb.jpg" alt="Example design 3: deep navy interface with a violet accent" width="440"></a><br>
      <sub>Deep navy with a violet accent</sub>
    </td>
    <td align="center" width="50%">
      <a href="skills/ui-design-engineer/assets/examples/design-4.png"><img src="assets/showcase/design-4-thumb.jpg" alt="Example design 4: soft lilac interface with a pink to violet gradient" width="440"></a><br>
      <sub>Soft lilac, pink to violet gradient</sub>
    </td>
  </tr>
</table>

## React component collections

Copy-paste collections for React and Tailwind, plus CSS effects, loaders and animated icons. Each entry says what its license allows. Code and asset licenses can differ, so read the notes before shipping. Details: [ui-component-collections.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/references/ui-component-collections.md).

## Animation and motion libraries

Engines for React, scroll and timeline work, vector animation, 3D and React Native, each with a start-with-this-job guide. The compatibility table lists version, peer ranges, dependencies and package size. Details: [motion-engines.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/references/motion-engines.md).

## Arabic and RTL

A checklist for right-to-left interfaces: direction, logical CSS properties, mixed Arabic and English text, mirrored icons, numbers and review in RTL. It is a checklist, not a localization library. Details: [rtl-arabic.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/references/rtl-arabic.md).

## Google Stitch references

Short original summaries of Google Stitch's agent skills and docs pages, each linked to the official page, including the taste skill that steers a project away from the generic AI look. Details: [stitch-skills.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/references/stitch-skills.md).

## Compatibility, licenses and sources

Every source URL is in [SOURCES.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/SOURCES.md), built from [sources.json](https://github.com/S3EDV1/ui-design-toolkit/blob/main/skills/ui-design-engineer/data/sources.json). License notes and their conditions are in the component and motion reference files. A license shown in a table is the npm field only: the LICENSE file in each project decides.

---

## FAQ

**What is it?**
An Agent Skill plus reference files that tell an AI coding agent how to design and review a UI: a workflow, rules for choosing libraries, and checklists. It is guidance, not code you run.

**How do I install it?**
Run `npx skills add S3EDV1/ui-design-toolkit --skill ui-design-engineer`, or copy the folder `skills/ui-design-engineer/` by hand. See [Install](#install).

**Which agents does it work with?**
It works with agents that load the open Agent Skills format (a folder with a SKILL.md). This repo has only tested the install into Claude Code. It has not tested how well any specific agent follows the skill.

**Does it include React components?**
No. It does not ship component code. It points to free React and Tailwind collections, says what each license allows, and tells the agent how to choose.

**Does it cover Arabic and RTL?**
Yes, as a checklist and a review step. It is not a translation or localization tool.

**Does it cover React Native?**
Partly. The motion references list React Native animation libraries (Reanimated, Gesture Handler, Skia and others) with their peer ranges, and the Stitch summary includes the react-native skill. There is no list of React Native component kits.

**Is everything MIT?**
No. The original text, scripts, skill files and example images are MIT. The third-party libraries and sites it links to keep their own licenses, and some add conditions. React Bits and Animate UI, for example, are MIT with a Commons Clause condition.

**Does it guarantee good designs?**
No. It gives an agent a process and checks. The evals are static checks on files an agent produced, they do not run an agent, and no agent results are stored here.

---

## Maintenance

Last review: 2026-12-05. Links are checked on every push, pull request and each Saturday. Stitch and library changes are reviewed by hand each week. What is automated and what is not: [MAINTENANCE.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/MAINTENANCE.md). History: [CHANGELOG.md](https://github.com/S3EDV1/ui-design-toolkit/blob/main/CHANGELOG.md).

**License.** The original text, scripts, skill files and example images are under the [MIT License](https://github.com/S3EDV1/ui-design-toolkit/blob/main/LICENSE). The third-party libraries and sites this repo links to keep their own licenses. Stitch is a Google product, and the taste skill is by Leon Lin.

**Contributing.** Suggestions are welcome as issues. A library belongs here if it is free for commercial use, actively maintained, and has an official site or repo.

<details>
<summary>Repo layout</summary>

```
assets/                     banner images (light and dark) and showcase thumbnails
skills/ui-design-engineer/  the agent skill: SKILL.md, references/, data/, assets/examples/
evals/                      eval cases, runner and fixtures
scripts/                    link checker, SOURCES builder, skill validator
llms.txt  SOURCES.md  MAINTENANCE.md  CHANGELOG.md  LICENSE
```

</details>
