# MAINTENANCE

This repo is kept current by a weekly upkeep run (Saturdays, Cairo time). Each run:

1. **Links.** Run `scripts/check_links.sh`. Anything that is not 200 gets checked by hand. Fix a moved URL, or remove a dead one from the files and from SOURCES.md. Known exception: uiverse.io returns 403 to scripts but opens in a browser.
2. **Stitch skills.** Open the pages listed in SOURCES.md under stitch.google.com/docs/skills in a real browser (the site is script-rendered, plain fetch returns nothing). Check the skills index for new pages and compare each page with the summary in `stitch-skills/README.md`. Update the summary in your own words (never paste Google's page text; the repo is public), and update SOURCES.md and README.md.
3. **Libraries.** Search for notable new or changed animation engines and free UI component libraries. Add a library only if it is free for commercial use, actively maintained, and has an official site or repo. Note any license limits next to it. Remove ones that are abandoned or turned paid.
4. **Conventions.** Keep README.md in the Standard Readme section order and CHANGELOG.md in Keep a Changelog style (see SOURCES.md). Update the links-checked badge number in README.md.
4b. **Docs.** Keep README.md, SOURCES.md and the reference files consistent with each other.
5. **Changelog.** Add a dated entry to CHANGELOG.md, even if the entry is "no changes".

Only real changes (new/changed skill, added/removed library, fixed link) are reported to the owner.
