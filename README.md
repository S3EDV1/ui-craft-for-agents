# UI Design Toolkit

![Last commit](https://img.shields.io/github/last-commit/S3EDV1/ui-design-toolkit?label=last%20updated)
![Links checked](https://img.shields.io/badge/links%20checked-114-brightgreen)
![Upkeep](https://img.shields.io/badge/upkeep-weekly-blue)
[![standard-readme compliant](https://img.shields.io/badge/readme%20style-standard-brightgreen.svg)](https://github.com/RichardLitt/standard-readme)

Design skills, motion engines, free UI components and example designs for building polished, non-generic UIs.

AI-built interfaces tend to look the same. This repo is a working reference for avoiding that, written to be read by you or by a coding agent before a UI task starts.

- **Design skills.** A plain-language summary of Google Stitch's 13 agent skills, including the taste skill that steers a project away from the generic AI look. Each summary links to the official page.
- **Motion engines.** A shortlist of animation libraries for web, React, vector and mobile, with the license of each and what it is best at.
- **Free components.** Copy-paste animated components, transitions, loaders and animated icons, with license limits called out (for example, which ones forbid reselling the components).
- **Example designs.** Four finished screen sets for iOS, Android, Windows and Mac, each with its own palette and style.
- **Kept honest.** Every source is listed in [SOURCES.md](SOURCES.md), a script re-checks all links, and a weekly review updates the repo and logs it in [CHANGELOG.md](CHANGELOG.md).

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
| [stitch-skills/](stitch-skills/README.md) | Summary of Google Stitch's 13 Agent Skills and its 6 docs pages | You design or build with Stitch and a coding agent |
| [animation/motion-engines-reference.md](animation/motion-engines-reference.md) | Animation and motion engines (Motion, AutoAnimate, Rive, Lottie and more), with licenses | You choose what runs animations in the product |
| [animation/ui-component-collections-reference.md](animation/ui-component-collections-reference.md) | Free copy-paste animated components, transitions, loaders, animated icons | You want ready-made components or effects |
| [SOURCES.md](SOURCES.md) | Every source URL and what it covers | You want to check where something came from |
| [MAINTENANCE.md](MAINTENANCE.md) | How the repo is kept current | You maintain or audit the repo |
| [CHANGELOG.md](CHANGELOG.md) | Dated history of changes | You want to know what changed |
| [scripts/check_links.sh](scripts/check_links.sh) | Link checker | You want to re-verify all URLs |

## Usage

1. Read the [Stitch skills summary](stitch-skills/README.md) and generate a DESIGN.md with the taste skill.
2. Build screen by screen with the build-in-a-loop skill.
3. Add motion: pick an engine from the [motion engines reference](animation/motion-engines-reference.md).
4. Add components from the [component collections reference](animation/ui-component-collections-reference.md).
5. On mobile there are no copy-paste component kits. Use Rive or Lottie.

To re-check every link: `scripts/check_links.sh`

## Example designs

Four approved example designs, one per platform. Each has its own palette, type and components, so none looks like a template.

| Platform | App | Screens |
|---|---|---|
| iOS | Arabic video editor (RTL) | Projects, timeline editor, auto-captions, export |
| Android | Arabic dubbing and translation (RTL) | Home, processing, translation review, result |
| Windows | Orbit VPN | Connected, server list, settings |
| Mac | Timbre voice changer | Live voice, voice library, recordings |

![iOS Arabic video editor](images/examples/ios-arabic-video-editor.png)
*iOS: Arabic video editor. Dark ink with a coral-to-amber gradient.*

![Android dubbing and translation app](images/examples/android-dubbing.png)
*Android: dubbing and translation. Emerald and saffron, Material 3 style.*

![Windows Orbit VPN](images/examples/windows-vpn.png)
*Windows: Orbit VPN. Navy and violet with a cyan glow, Fluent style.*

![Mac Timbre voice changer](images/examples/mac-voice-changer.png)
*Mac: Timbre voice changer. Light lilac with a pink-violet gradient.*

## Maintenance

A weekly check re-verifies every link, looks for new or changed Stitch skills, and looks for notable new animation and component libraries. Method: [MAINTENANCE.md](MAINTENANCE.md). History: [CHANGELOG.md](CHANGELOG.md).

## Contributing

Suggestions are welcome as issues. A library belongs here if it is free for commercial use, actively maintained, and has an official site or repo.

## License

This repo links to third-party projects and summarizes their public docs. Each project keeps its own license, so check it before commercial use. Some libraries (React Bits, Animate UI) forbid reselling the components themselves, and Hover.css is free for personal use only. Stitch is a Google product, and the taste skill is by Leon Lin.
