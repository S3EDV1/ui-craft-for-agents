# Library choice rules

Sources and licenses live in `references/motion-engines.md` and `references/ui-component-collections.md`. Versions, peer dependencies and sizes are in the compatibility table in `references/motion-engines.md`. This file only says how to choose.

## Order of preference

1. What the project already uses.
2. Plain CSS (transitions, keyframes, `@starting-style`, View Transitions API where supported) or the platform's built-in animation (SwiftUI, Jetpack Compose, Flutter).
3. One animation engine, chosen by the job below.
4. One copy-paste component source, only if the design needs effects you cannot do cheaply by hand.

## Pick an engine by job

| Job | Start with | Notes |
|---|---|---|
| Component enter/exit, layout and gesture animation in React | Motion | Check the current license and install docs in the reference file. |
| Animate adding, removing or reordering list items with one line | AutoAnimate | Small and simple. |
| Complex timelines or scroll-driven sequences | GSAP | Read its license page first. Free for commercial use is stated in the reference file with a source. |
| Smooth scrolling | Lenis | Optional. It changes native scroll behavior, so test keyboard, anchors and accessibility. |
| Interactive vector animation with state | Rive | Editor plans differ. Check the free plan limits. |
| Playback of designer-made After Effects animation | Lottie / dotLottie | Not interactive. |
| 3D | three.js (React Three Fiber in React) | Heavier. Only when 3D is the point. |
| React Native | Reanimated + Gesture Handler | Skia for custom drawing. |

## Do not combine by default

Motion, GSAP and Lenis can all control animation or scroll. Using them together is a project-specific decision, not a default. If you combine them, say why in the report and test scroll, focus and reduced-motion behavior.

## When not to animate

- The motion does not explain a change of state or guide attention.
- The user has `prefers-reduced-motion` set (reduce or remove motion).
- The screen is dense and used for long work sessions. Keep motion short and rare.

## Before you use a library

- Is the license in the reference file marked verified, with a date? If not, treat it as unverified.
- Does it match the project's framework and version? Compare the project's React (or React Native) version with the peer ranges in the compatibility table in `references/motion-engines.md`. SSR behavior and Tailwind compatibility are not recorded there, so check the project's docs and test it.
- Is the repo active? Check the last release date yourself, do not assume.
- Copying components from a collection is not the same as depending on a package. Read the license for redistribution limits.

## Related references

- [motion-engines.md](motion-engines.md): animation engines, licenses and compatibility table
- [ui-component-collections.md](ui-component-collections.md): free component collections and license limits
- [design-system.md](design-system.md): tokens, contrast, scales, states
- [SKILL.md](../SKILL.md): the workflow these references belong to
