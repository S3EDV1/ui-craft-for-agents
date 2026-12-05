# Visual review checklist

Run the app. Take screenshots. Look at them. Do not review from code alone.

## Sizes

- Web: 360, 768 and 1280 px wide at least.
- Mobile app: a small and a large phone, with the keyboard open on forms.
- Desktop app: the minimum window size and a large window.

## Check each screen

1. **Hierarchy:** can you tell in two seconds what the main thing and the main action are?
2. **Spacing:** consistent, taken from the scale. No cramped or floating items.
3. **Alignment:** edges line up. Text baselines line up in rows.
4. **Type:** at most two families, sizes from the scale, line length comfortable, no clipped or overflowing text.
5. **Color and contrast:** measured, not guessed. Check text on images and on the accent color.
6. **States:** loading, empty, error, success, disabled and focus all exist and look intentional.
7. **Targets:** big enough for touch where relevant.
8. **Motion:** short, purposeful, and reduced when the user asks for reduced motion.
9. **Platform fit:** matches the platform's norms (navigation pattern, back behavior, safe areas, system controls).
10. **Content:** realistic text and numbers. No lorem ipsum, no invented statistics presented as real.
11. **RTL (if used):** see `rtl-arabic.md`.

## Fix loop

List each problem with the screen and what is wrong. Fix. Take new screenshots. Check again. Stop when nothing on the list remains or when a problem needs a decision from the user.

## Report

Say which sizes and screens you looked at, which checks you ran with a tool (for example a contrast checker), and what you did not check.

## Related references

- [design-system.md](design-system.md): tokens, contrast, scales, states
- [rtl-arabic.md](rtl-arabic.md): Arabic and RTL checklist
- [evals.md](evals.md): acceptance prompts
- [SKILL.md](../SKILL.md): the workflow these references belong to
