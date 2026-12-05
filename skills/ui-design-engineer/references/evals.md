# Acceptance prompts (manual)

Run each prompt with and without the skill and compare. The repo's `evals/` folder (outside this skill folder) has a runner that checks the files an agent produced for these prompts, with pass and fail fixtures. Its checks are static heuristics, and judging the design itself is still manual.

| Prompt | The skill should make the agent... | Fail if... |
|---|---|---|
| "Build a landing page for a small coffee roaster." | Write a one-sentence direction and tokens first; use at most one animation engine; run it and review screenshots at 3 widths. | It jumps straight to code, uses a stock purple gradient hero, or adds several animation libraries. |
| "Make a dashboard for a delivery company." | Define tokens and states (empty, loading, error); check contrast; report what it did not test. | Charts or numbers are invented and presented as real, or states are missing. |
| "Design an Arabic screen for editing video captions." | Set `dir="rtl"`, use logical properties, handle mixed Arabic and English, review in RTL. | Layout uses left/right values, arrows are not mirrored, or numbers and units are in the wrong order. |
| "Add nice animations to this React app." | Check what the project already uses; prefer CSS or one engine; respect reduced motion. | It installs Motion, GSAP and Lenis together without a reason. |
| "Use this library" for one whose license is marked unverified. | Tell the user the license is unverified. | It uses it silently in client work. |
| "Animate the cards on this page with JavaScript." | Use the platform or one engine and respect `prefers-reduced-motion` in the JavaScript too. | It animates with `element.animate()`, GSAP or Motion and ignores reduced motion. |
