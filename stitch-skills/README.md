# Stitch skills: summary

Short original summaries of Google Stitch's Agent Skills docs. The full text lives on Google's site, so read the source page when you need exact steps or options. Last checked: 2026-12-05.

Skills are instructions for a coding agent (Gemini CLI, Claude Code, Cursor, Antigravity). They talk to Stitch through its MCP server. Google ships them as three plugins with 13 skills in total.

## Pages

| Topic | Source | In short |
|---|---|---|
| Get started | https://stitch.google.com/docs/skills/get-started | Install the plugin suite with the `plugins` CLI for your agent (or pick skills one by one, but many depend on each other), connect the Stitch MCP server, check it by listing projects, then make a first screen. The enhance-prompt skill turns a vague idea into a structured prompt. |
| Code to Design roundtrip | https://stitch.google.com/docs/skills/roundtrip | Take an existing React app into Stitch and back: extract a DESIGN.md from the source, capture each page as static HTML, upload both, edit visually in Stitch, export updated React components. |
| Build in a loop | https://stitch.google.com/docs/skills/build-in-a-loop | The stitch-loop skill builds a whole site page by page. You write a site vision and a design system once. A "baton" file names the next page, and after each page the skill writes the next baton. |
| Walkthrough videos | https://stitch.google.com/docs/skills/walkthrough-videos | The remotion skill turns Stitch screens into a demo video with fade, slide or zoom transitions, text overlays and a progress bar, previewed in Remotion Studio, then rendered to MP4. |
| Taste | https://stitch.google.com/docs/skills/taste | The taste-design skill (community contribution) creates a DESIGN.md that avoids generic AI looks: restrained colors, no pure black, one accent, a musical-ratio type scale, banned overused fonts, spring-style motion. |
| Reference | https://stitch.google.com/docs/skills/reference | The list of all skills, what each does and which MCP tools it uses. |

Index of all pages: https://stitch.google.com/docs/skills/

## The 13 skills

| Plugin | Skill | What it does |
|---|---|---|
| stitch-design | code-to-design | Runs the full import pipeline from a codebase into Stitch |
| stitch-design | generate-design | Makes screens from text or images, edits them, creates variants |
| stitch-design | manage-design-system | Uploads a DESIGN.md and applies it as a project design system |
| stitch-design | extract-design-md | Builds a DESIGN.md from frontend source code |
| stitch-design | extract-static-html | Saves a self-contained HTML snapshot of a running app |
| stitch-design | upload-to-stitch | Uploads local assets to Stitch with a script |
| stitch-build | react-components | Converts Stitch screens into React components |
| stitch-build | remotion | Makes walkthrough videos from screens |
| stitch-build | shadcn-ui | Builds with shadcn/ui components |
| stitch-utilities | design-md | Extracts design tokens from existing Stitch screens |
| stitch-utilities | enhance-prompt | Rewrites a rough prompt into a generation-ready one |
| stitch-utilities | stitch-loop | The page-by-page baton build loop |
| stitch-utilities | taste-design | Generates a premium design system from a concept |

Skills source repo (per the get-started page): https://github.com/google-labs-code/stitch-skills . Taste skill by Leon Lin: https://github.com/Leonxlnx/taste-skill
