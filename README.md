# UI Design Toolkit

![Last commit](https://img.shields.io/github/last-commit/S3EDV1/ui-design-toolkit?label=last%20updated)
[![Checks](https://github.com/S3EDV1/ui-design-toolkit/actions/workflows/link-check.yml/badge.svg)](https://github.com/S3EDV1/ui-design-toolkit/actions/workflows/link-check.yml)
![License](https://img.shields.io/github/license/S3EDV1/ui-design-toolkit)
[![standard-readme compliant](https://img.shields.io/badge/readme%20style-standard-brightgreen.svg)](https://github.com/RichardLitt/standard-readme)

Design skills, motion engines, free UI components and example designs for building polished, non-generic UIs.

AI-built interfaces tend to look the same. This repo is a working reference for avoiding that, written to be read by you or by a coding agent before a UI task starts.

- **Design skills.** A plain-language summary of Google Stitch's agent skills (the full list is in the summary), including the taste skill that steers a project away from the generic AI look. Each summary links to the official page.
- **Motion engines.** A shortlist of animation libraries for web, React, vector and mobile, with the license of each and what it is best at.
- **Free components.** Copy-paste animated components, transitions, loaders and animated icons, with license limits called out (for example, which ones forbid reselling the components).
- **Example designs.** Four example designs that show what can be built with this repo.
- **An agent skill.** [skills/ui-design-engineer](skills/ui-design-engineer/SKILL.md) is a skill in the Agent Skills format. It gives a coding agent a workflow (direction, tokens, library choice, build, visual review, honest report). The skill folder is self-contained: its references, data and example images are inside it.
- **Checked sources.** Every source is listed in [SOURCES.md](SOURCES.md), links are checked automatically by GitHub Actions, and library and Stitch changes are reviewed by hand each week and logged in [CHANGELOG.md](CHANGELOG.md).

Layout follows the Standard Readme spec and the changelog follows Keep a Changelog.

## Table of Contents

- [Background](#background)
- [Contents](#contents)
- [Usage](#usage)
- [Example designs](#example-designs)
- [Maintenance](#maintenance)
- [Contributing](#contributing)
- [License](#license)

## Background

AI-built interfaces tend to look alike. This repo collects what is needed to avoid that in one place: Google Stitch's agent skills (including a taste skill for a non-generic look), motion engines, and free component libraries. Sources and credits are in [SOURCES.md](SOURCES.md).

## Contents

| Path | What it is | Use it when |
|---|---|---|
| [skills/ui-design-engineer/](skills/ui-design-engineer/SKILL.md) | Agent skill: workflow, library-choice rules, design system, visual review, Arabic/RTL checklist, acceptance prompts | You give a coding agent a UI task |
| [skills/ui-design-engineer/references/stitch-skills.md](skills/ui-design-engineer/references/stitch-skills.md) | Summary of Google Stitch's agent skills and its docs pages | You design or build with Stitch and a coding agent |
| [skills/ui-design-engineer/references/motion-engines.md](skills/ui-design-engineer/references/motion-engines.md) | Animation and motion engines (Motion, AutoAnimate, Rive, Lottie and more), with licenses and a compatibility table | You choose what runs animations in the product |
| [skills/ui-design-engineer/references/ui-component-collections.md](skills/ui-design-engineer/references/ui-component-collections.md) | Free copy-paste animated components, transitions, loaders, animated icons | You want ready-made components or effects |
| [skills/ui-design-engineer/data/sources.json](skills/ui-design-engineer/data/sources.json) | The data file that SOURCES.md and the generated tables are built from | You update sources, versions or the Stitch list |
| [evals/](evals/README.md) | Repeatable checks for what an agent produced, with test fixtures | You want to test whether the skill changes an agent's output |
| [SOURCES.md](SOURCES.md) | Every source URL and what it covers | You want to check where something came from |
| [MAINTENANCE.md](MAINTENANCE.md) | How the repo is kept current | You maintain or audit the repo |
| [CHANGELOG.md](CHANGELOG.md) | Dated history of changes | You want to know what changed |
| [scripts/](scripts/) | Link checker (`check_links.sh`), SOURCES and table generator (`build_sources.py`), skill validator (`check_skill.py`) | You want to re-verify URLs, rebuild SOURCES.md or validate the skill |
| [LICENSE](LICENSE) | MIT license for this repo's own text, scripts and images | You want to reuse the repo's own content |

## Usage

**For coding agents:** point your agent at [skills/ui-design-engineer](skills/ui-design-engineer/SKILL.md). It is a standard `SKILL.md` folder and every file it refers to is inside it, so copying that one folder to where your agent loads skills from is enough (the location depends on the agent). CI checks that all paths in the skill resolve inside the folder.

**For people:**

1. Read the [Stitch skills summary](skills/ui-design-engineer/references/stitch-skills.md) and generate a DESIGN.md with the taste skill.
2. Build screen by screen with the build-in-a-loop skill.
3. Add motion: pick an engine from the [motion engines reference](skills/ui-design-engineer/references/motion-engines.md).
4. Add components from the [component collections reference](skills/ui-design-engineer/references/ui-component-collections.md).
5. On mobile there are no copy-paste component kits. Use Rive or Lottie.

To re-check every link: `scripts/check_links.sh` (exit code 1 if any link fails).

## Example designs

Four example designs that show what can be built with this repo.

![Example design 1](skills/ui-design-engineer/assets/examples/design-1.png)

![Example design 2](skills/ui-design-engineer/assets/examples/design-2.png)

![Example design 3](skills/ui-design-engineer/assets/examples/design-3.png)

![Example design 4](skills/ui-design-engineer/assets/examples/design-4.png)

## Maintenance

Links, the skill layout, the generated files and the eval fixtures are checked automatically by GitHub Actions on every push and pull request, and the links also weekly. Stitch skills and library changes are reviewed by hand each week. What is automated and what is not: [MAINTENANCE.md](MAINTENANCE.md). History: [CHANGELOG.md](CHANGELOG.md).

## Contributing

Suggestions are welcome as issues. A library belongs here if it is free for commercial use, actively maintained, and has an official site or repo.

## License

The original text, scripts, skill files and example images in this repo are under the [MIT License](LICENSE). The third-party libraries and sites this repo links to keep their own licenses, which are not covered by it. Code licenses and asset licenses can differ, and some libraries restrict redistribution. See the notes in [ui-component-collections.md](skills/ui-design-engineer/references/ui-component-collections.md) and check each project's license before commercial use. Stitch is a Google product, and the taste skill is by Leon Lin.
