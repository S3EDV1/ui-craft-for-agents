---
name: ui-design-engineer
description: Builds and reviews user interfaces so they look designed, not generated. Use when asked to create or improve a web or mobile UI, screens, a landing page, a dashboard or an Arabic/RTL interface, or when choosing animation or component libraries for one. Covers design direction, design tokens, library choice, build, visual review and an honest test report.
license: MIT
compatibility: Designed for coding agents that support the open Agent Skills format. Installation and agent behavior have not been verified across all compatible clients. Visual review needs a way to run the app and take screenshots (headless browser or simulator).
metadata:
  repo: https://github.com/S3EDV1/ui-craft-for-agents
  version: "1.1.1"
---

# UI design engineer

Follow these steps in order. Do not skip the review steps. Read a reference file only when its step says so.

## 1. Understand the job

- Write down: who uses it, the main task on each screen, the target platform, the language and direction (LTR or RTL), and the stack already in the project.
- If the project already has a design system or components, use them. Do not add a second one.
- If something that changes the design is missing (audience, brand, platform), ask once. Otherwise state your assumption and continue.

## 2. Choose a design direction

- Pick one direction in a sentence (for example: "calm, dense, dark, one amber accent"). Avoid the generic AI look: purple-blue gradients, three identical cards in a row, Inter everywhere, invented statistics.
- Write design tokens before any screen: colors (with roles), type scale, spacing scale, radius, shadow, motion durations. Read `references/design-system.md`.
- If Google Stitch is available, the `taste-design` skill can generate a DESIGN.md. See `references/stitch-skills.md`.

## 3. Choose libraries

Read `references/library-choice.md`. The short rules:

- Prefer what the project already uses. Prefer plain CSS or the platform's own animation before adding a library.
- Add at most one animation engine and one component source per project unless the user asks for more.
- Check the license of anything you copy. License details are in `references/ui-component-collections.md` and `references/motion-engines.md`. If a license is marked unverified, do not use it in client work without telling the user.

## 4. Build

- Build the real structure first (layout, states), then style, then motion.
- Cover every state: loading, empty, error, success, disabled.
- Use tokens, not one-off values. Respect `prefers-reduced-motion`.
- For Arabic or any RTL interface read `references/rtl-arabic.md` before writing layout code.

## 5. Review your own output

Run the app and look at it. Read `references/visual-review.md` and go through its checklist with real screenshots at the sizes that matter. Fix what fails, then check again. Do not review from code alone.

## 6. Report honestly

End with a short report:

- What you built and the direction chosen.
- Libraries used and their licenses.
- What you checked (screens, sizes, RTL, contrast, states) and how.
- What you did not check or could not run.
- Known problems left open.

Never say a check passed if you did not run it.

## Examples to compare against

`assets/examples/` holds four example designs (`assets/examples/design-1.png` to `assets/examples/design-4.png`). They are illustrative UI designs. Look at them for level of finish. Do not copy them.

## Acceptance prompts

`references/evals.md` lists prompts and pass criteria for testing whether this skill changes an agent's output. Reference data (sources, licenses, compatibility) is in `data/sources.json`.
