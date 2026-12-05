# Stitch skills: summary

Short original summaries of Google Stitch's Agent Skills docs. The full text lives on Google's site, so read the source page when you need exact steps or options. Last checked: 2026-12-05.

Skills are instructions for a coding agent (Gemini CLI, Claude Code, Cursor, Antigravity). They talk to Stitch through its MCP server. Google ships them as three plugins. The skills repo (https://github.com/google-labs-code/stitch-skills, Apache-2.0) packages **16 skills**: 6 in stitch-design, 5 in stitch-build, 5 in stitch-utilities. Note: the docs reference page (checked 2026-12-05) still lists 13 of them. The three it does not list yet are react-native, react-vite-dashboard and site-md. When the two disagree, the GitHub repo is the source of truth for what exists.

## Pages

<!-- BEGIN generated:stitch-pages -->
| Topic | Source | In short |
|---|---|---|
| Get started | https://stitch.google.com/docs/skills/get-started | Install the plugin suite with the `plugins` CLI for your agent (or pick skills one by one, but many depend on each other), connect the Stitch MCP server, check it by listing projects, then make a first screen. The enhance-prompt skill turns a vague idea into a structured prompt. |
| Code to Design roundtrip | https://stitch.google.com/docs/skills/roundtrip | Take an existing React app into Stitch and back: extract a DESIGN.md from the source, capture each page as static HTML, upload both, edit visually in Stitch, export updated React components. |
| Build in a loop | https://stitch.google.com/docs/skills/build-in-a-loop | The stitch-loop skill builds a whole site page by page. You write a site vision and a design system once. A "baton" file names the next page, and after each page the skill writes the next baton. |
| Walkthrough videos | https://stitch.google.com/docs/skills/walkthrough-videos | The remotion skill turns Stitch screens into a demo video with fade, slide or zoom transitions, text overlays and a progress bar, previewed in Remotion Studio, then rendered to MP4. |
| Taste | https://stitch.google.com/docs/skills/taste | The taste-design skill (community contribution) creates a DESIGN.md that avoids generic AI looks: restrained colors, no pure black, one accent, a musical-ratio type scale, banned overused fonts, spring-style motion. |
| Reference | https://stitch.google.com/docs/skills/reference | The list of all skills, what each does and which MCP tools it uses. |
<!-- END generated:stitch-pages -->

Index of all pages: https://stitch.google.com/docs/skills/

## All skills

<!-- BEGIN generated:stitch-skills -->
| Plugin | Skill | What it does | On the docs page? |
|---|---|---|---|
| stitch-design | code-to-design | Runs the full import pipeline from a codebase into Stitch | yes |
| stitch-design | generate-design | Makes screens from text or images, edits them, creates variants | yes |
| stitch-design | manage-design-system | Uploads a DESIGN.md and applies it as a project design system | yes |
| stitch-design | extract-design-md | Builds a DESIGN.md from frontend source code | yes |
| stitch-design | extract-static-html | Saves a self-contained HTML snapshot of a running app | yes |
| stitch-design | upload-to-stitch | Uploads local assets to Stitch with a script | yes |
| stitch-build | react-components | Converts Stitch screens into React components | yes |
| stitch-build | react-native | Converts Stitch HTML designs to React Native components, or updates existing ones to match the latest designs | no (repo only) |
| stitch-build | react-vite-dashboard | Converts Stitch designs into React + Vite dashboards with TanStack Query and tokens from DESIGN.md | no (repo only) |
| stitch-build | remotion | Makes walkthrough videos from screens | yes |
| stitch-build | shadcn-ui | Builds with shadcn/ui components | yes |
| stitch-utilities | design-md | Extracts design tokens from existing Stitch screens | yes |
| stitch-utilities | enhance-prompt | Rewrites a rough prompt into a generation-ready one | yes |
| stitch-utilities | site-md | Turns a project description into a SITE.md for the build loop | no (repo only) |
| stitch-utilities | stitch-loop | The page-by-page baton build loop | yes |
| stitch-utilities | taste-design | Generates a premium design system from a concept | yes |
<!-- END generated:stitch-skills -->

Install commands change, so read the install section of the repo README. Verified 2026-12-05: `npx skills add google-labs-code/stitch-skills --skill '*'` installs all skills, and `npx plugins add google-labs-code/stitch-skills` installs the three plugins.

Link note: links to stitch.withgoogle.com/docs/skills/... redirect to stitch.google.com/docs/skills/... (checked 2026-12-05), so the stitch.google.com URLs used here are the final ones.

Skills source repo: https://github.com/google-labs-code/stitch-skills . Taste skill by Leon Lin: https://github.com/Leonxlnx/taste-skill

## Related references

- [design-system.md](design-system.md): tokens, contrast, scales, states
- [library-choice.md](library-choice.md): how to choose a library
- [visual-review.md](visual-review.md): check a UI from real screenshots
- [SKILL.md](../SKILL.md): the workflow these references belong to
