# Design system basics

Write these down before building screens. Keep them in one file (for example DESIGN.md) and reuse them.

## Tokens

- **Color roles**, not just colors: background, surface, border, text, muted text, accent, success, warning, danger. Use few accent colors (one is a good start).
- **Contrast** (WCAG 2.x AA): body text at least 4.5:1 against its background; large text and UI components (icons, input borders) at least 3:1. Check the real pairs, including muted text and text on the accent color.
- **Neutrals:** avoid pure black on pure white for large areas. Slightly tinted neutrals look calmer.
- **Type scale:** choose a ratio and stick to it (for example 1.200 for dense UI, 1.250 for general use, 1.333 for editorial). Limit to two font families.
- **Spacing scale:** a base unit (4 or 8) and multiples. No one-off values.
- **Radius and shadow:** one or two radius values and one or two shadow levels.
- **Motion:** two or three durations and one or two easings.

## Components

List the components you need (button, input, card, list row, tab bar, dialog, toast) and give each its states: default, hover, pressed, focus, disabled, loading, error. Focus must be visible.

## Touch and click targets

- WCAG 2.2 AA minimum target size is 24x24 CSS px.
- Apple recommends at least 44x44 pt. Material recommends at least 48x48 dp. Use the larger values on touch platforms.

## Layout

- Use a clear grid and a consistent page margin per breakpoint.
- Group related things with spacing, not only with boxes and lines.
- One primary action per screen.

## Related references

- [visual-review.md](visual-review.md): check a UI from real screenshots
- [rtl-arabic.md](rtl-arabic.md): Arabic and RTL checklist
- [library-choice.md](library-choice.md): how to choose a library
- [SKILL.md](../SKILL.md): the workflow these references belong to
