# Arabic and RTL interfaces

Read before writing layout code for an Arabic or other right-to-left UI.

## Setup

- Set `lang="ar"` (or the right language) and `dir="rtl"` on the root element for web. On native platforms use the platform's RTL support instead of manual mirroring.
- Use CSS logical properties: `margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`, `border-inline-start`. Avoid `left` and `right` for layout.
- Flexbox and grid follow `dir` automatically. Do not reverse order by hand.

## What to mirror

- Mirror: layout order, back and forward arrows, chevrons, progress direction, sliders, swipe directions, list indicators.
- Do not mirror: logos, photos, media play buttons, clocks, checkmarks, and numbers' internal order.
- Icons with a left or right meaning need an RTL variant or a flip. Check each one.

## Text

- Do not add `letter-spacing` to Arabic text. It breaks the joined letters.
- Use a font with good Arabic support, for example Noto Sans Arabic, IBM Plex Sans Arabic, Cairo or Tajawal (check each font's license and that it loads in your project). Arabic often needs a slightly larger size and taller line height than Latin text of the same size.
- Mixed text (Arabic with English names, URLs or numbers): wrap the foreign fragment with `<bdi>` or use `unicode-bidi: isolate` so punctuation does not jump to the wrong side.
- Pick one digit style (Western 0-9 or Arabic-Indic ٠-٩) for the product and use it everywhere, including dates and prices. Format with `Intl.NumberFormat` and `Intl.DateTimeFormat` using the right locale.
- Check percent signs, currency symbols and units next to numbers in screenshots. They are a common place for wrong order.

## Forms and truncation

- Inputs for emails, URLs, codes and phone numbers should usually be `dir="ltr"` even inside an RTL page.
- Truncate with an ellipsis at the end of the reading direction.
- Test validation messages and placeholders in RTL.

## Test list

Screenshot each screen in RTL and look at: layout order, icon direction, mixed Arabic and English strings, numbers and dates, truncated text, a form with an error, safe areas on phones.

## Related references

- [design-system.md](design-system.md): tokens, contrast, scales, states
- [visual-review.md](visual-review.md): check a UI from real screenshots
- [library-choice.md](library-choice.md): how to choose a library
- [SKILL.md](../SKILL.md): the workflow these references belong to
