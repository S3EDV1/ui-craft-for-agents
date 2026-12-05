# Ready-made UI animation libraries and effect collections (free tiers)

Compiled 5 Dec 2026. Every URL below was fetched on 5 Dec 2026 and returned HTTP 200
(uiverse.io blocks command-line fetches but loads normally in a browser; it was checked
by reading the live page). Licenses come from the repo LICENSE file, the GitHub license
field, or the vendor's own site/FAQ, whichever exists.

Scope: this list targets resources with a free tier that can be used in commercial work. That is
not the same as "no conditions". Each row says what the license allows and where it does not.
Code license and asset license can differ (icons, animation files, community uploads), so read
the "Notes on licenses" section at the end before you ship anything. Where a license was read
from a source, the source is in the row. Anything not verified is marked Unverified.

---

## 1. React / Tailwind animated component collections (copy-paste)

These are shadcn-style: you copy the component code into your project and own it. Best for
marketing sites, dashboards and app UIs that need motion without hand-writing animation.

| Library | URL | License / commercial use | Best for |
|---|---|---|---|
| Magic UI | https://magicui.design | MIT (https://github.com/magicuidesign/magicui) | The default pick: big set of animated sections, cards, marquees, backgrounds built on Motion. |
| Motion Primitives | https://motion-primitives.com | MIT (https://github.com/ibelick/motion-primitives) | Small, well-built animated primitives (text effects, transitions, carousels) that drop into shadcn projects. |
| React Bits | https://www.reactbits.dev | MIT + Commons Clause Condition (https://github.com/DavidHDev/react-bits, LICENSE.md read 2026-12-05). Free commercial use inside an app, website or product. You may not sell, sublicense or redistribute the components themselves alone, in a bundle or as a port. The same applies to its tools and sounds, and you may not offer the tools as a hosted service. | 100+ showy text and background animations. |
| Aceternity UI | https://ui.aceternity.com | Free components usable in unlimited personal and commercial client projects, no redistribution; 200+ premium blocks need the paid plan | Landing-page effects: beams, spotlights, 3D cards, scroll reveals. Free tier is generous. |
| Animata | https://animata.design | MIT, free personal + commercial (https://github.com/codse/animata) | 167 free components and effects aimed at dashboards, forms and landing pages. |
| Kokonut UI | https://kokonutui.com | MIT (https://github.com/kokonut-labs/kokonutui) | Clean, restrained micro-interactions for product UI. |
| Eldora UI | https://www.eldoraui.site | MIT (https://github.com/karthikmudunuri/eldoraui) | 150+ free animated components and effects, plain React + Tailwind. |
| HextaUI | https://hextaui.com | Components, hooks and utilities MIT and free for personal and commercial work; Pro blocks paid (https://github.com/preetsuthar17/hextaui) | shadcn/ui + Base UI blocks with motion baked in. |
| Animate UI | https://animate-ui.com | MIT + Commons Clause Condition (https://github.com/imskyleen/animate-ui, LICENSE.md read 2026-12-05). Free commercial use as part of an application, website or product. You may not sell or redistribute the components themselves in their original form, alone or in a bundle. | Animated drop-in primitives for Radix UI, Base UI and React Aria. Use when the app already uses those primitives. |
| Cult UI | https://www.cult-ui.com | MIT (https://github.com/nolly-studio/cult-ui); some templates are paid | Distinctive blocks and effects when the design should not look like stock shadcn. |
| Skiper UI | https://skiper-ui.com | Free components mixed with premium ones (free/premium labelled per component) | Unusual interactive components. Check the badge before using. |
| coss ui (formerly Origin UI) | https://coss.com/ui | MIT (https://github.com/cosscom/ui) | Solid base component set with Motion-based primitives; the least flashy option here. |

## 2. Copy-paste transition and effect snippets

| Resource | URL | License / commercial use | Best for |
|---|---|---|---|
| Transitions.dev | https://transitions.dev/transitions/ | 35 of 46 transitions free; 11 behind Pro | Production-ready CSS transitions (modal, panel, tabs, toast, skeleton, toggle). Namespaced CSS, motion tokens, reduced-motion guard included. |
| Uiverse | https://uiverse.io | Repo license MIT (https://github.com/uiverse-io/galaxy, per GitHub's license field). Elements are community-submitted, so check the element page. Unverified per element. | Community CSS elements: buttons, loaders, toggles, cards. Copy as HTML/CSS, Tailwind, React or Figma. Quality varies by author. |
| Animista | https://animista.net | Free generator; you own the CSS it outputs | Build a custom keyframe animation and copy the CSS. Good when nothing off-the-shelf fits. |
| Easings.net | https://easings.net | Free reference | Pick the right easing curve and copy the cubic-bezier value. |
| tailwindcss-motion (Rombo) | https://rombo.co/tailwind/ | MIT (npm tailwindcss-motion) | Adds motion utilities directly in Tailwind classes, e.g. animate-in / slide-in, without a component library. |

## 3. CSS animation libraries (whole-file drop-in)

| Library | URL | License / commercial use | Best for |
|---|---|---|---|
| Animate.css | https://animate.style | Hippocratic License 2.1 (not OSI-standard) | The classic class-based library (fade, bounce, zoom). Free, but the license carries ethical-use conditions, so check it if the client is strict about licenses. |
| Magic Animations | https://minimamente.com/project/magic/ | MIT (https://github.com/miniMAC/magic) | Simple entrance/exit effects as CSS classes. |
| CSShake | https://elrumordelaluz.github.io/csshake/ | MIT (https://github.com/elrumordelaluz/csshake) | Shake/attention effects for errors and validation. |
| AnimXYZ | https://animxyz.com | MIT (https://github.com/ingram-projects/animxyz) | Composable CSS animation through attributes, for plain HTML or Vue/React. |
| tw-animate-css | npm tw-animate-css | MIT | Tailwind v4 replacement for tailwindcss-animate; needed by several shadcn-style libraries. |

## 4. Loaders and spinners

| Library | URL | License / commercial use | Best for |
|---|---|---|---|
| CSS Loaders | https://css-loaders.com | MIT (https://github.com/vineethtrv/css-loader) | 600+ single-element CSS loading animations, copy one line of CSS. |
| uiball Loaders (ldrs) | https://uiball.com/loaders/ | MIT (npm ldrs) | Modern, tasteful loaders as web components or React. Best-looking set here. |
| SpinKit | https://tobiasahlin.com/spinkit/ | MIT (https://github.com/tobiasahlin/spinkit) | The old reliable CSS spinners. |
| Loaders.css | https://connoratherton.com/loaders | MIT (https://github.com/ConnorAtherton/loaders.css) | Pure-CSS loaders with no JS dependency. |

## 5. Animated icon sets

| Set | URL | License / commercial use | Best for |
|---|---|---|---|
| lucide-animated | https://lucide-animated.com | MIT (https://github.com/pqoqubbw/icons) | 350+ animated Lucide icons built with Motion. Matches a Lucide/shadcn icon system exactly. |
| AnimateIcons | https://animateicons.in | MIT (https://github.com/Avijit07x/animateicons) | 1,500 free animated icons for React, Vue, Angular and plain JS. Widest coverage. |
| Its Hover | https://www.itshover.com | Apache-2.0 (https://github.com/itshover/itshover) | 263 animated React icons built with Motion; hover-triggered micro-interactions. |
| useAnimations | https://useanimations.com | MIT (npm react-useanimations, https://github.com/useanimations/react-useanimations) | Animated Lottie icons as React components; also a browsable icon gallery. |
| Lordicon | https://lordicon.com | Asset license, not a code license. Freemium: the free tier requires attribution, paid plans remove it. Read the current terms on the site before use (not re-read in this pass). | 49,000+ animated icons. Free only with credit. |
| LottieFiles | https://lottiefiles.com | Asset license per animation, set by each creator. Some are free, some paid or attribution-required. Unverified overall; check every asset. | Ready-made Lottie animations for web and mobile. |

## 6. Checked and rejected

- **Hover.css** (https://ianlunn.github.io/Hover/): MIT only for personal/open-source use; commercial projects need a paid license. Fails the free requirement.
- **Pastemotion** (pastemotion.dev): returned HTTP 402, paywalled.
- Many 2026 "free animated components" sites that rank in search are thin SEO pages or redirect elsewhere. Only the entries above survived a load check plus a license check.

## 7. Mobile apps

The shadcn-style collections above are web-only (React DOM). For native apps the free route is
LottieFiles or Rive assets plus the runtime the app already uses (lottie-react-native,
lottie-ios/lottie-android, Rive runtimes), and useAnimations for React Native icon animations.
Motion engines for React Native (Reanimated, Skia) were covered separately.

---

### Quick picks

- Fastest good-looking marketing site: Magic UI + Aceternity free components.
- Product UI with tasteful micro-interactions: Motion Primitives + Kokonut UI + lucide-animated icons.
- No framework, plain HTML/CSS: Uiverse + css-loaders.com + Animista.
- One animated icon set to standardize on: lucide-animated (MIT, no conditions).

---

## Notes on licenses

- **MIT + Commons Clause Condition** (React Bits, Animate UI): not an OSI open-source license. You can use the code in a product, including a paid one. You cannot sell or redistribute the components themselves. Read each repo's LICENSE.md, because the exact scope differs between the two (React Bits also covers its tools, sounds and exports).
- **Code license vs asset license:** a package's code license (for example MIT) does not cover icons, animation files or uploads served from a site. Lordicon, LottieFiles and Uiverse are in this group. Check the asset's own terms.
- **Attribution, redistribution, SaaS limits:** if a row does not mention one of these, that means it was not checked, not that it is allowed.
- **Last verified:** 2026-12-05 for the rows that cite a LICENSE file or GitHub's license field. Other rows came from vendor pages on 2026-12-05 and were not re-read in the latest pass.
- This is not legal advice. For client work, read the license text yourself.

## Related references

- [library-choice.md](library-choice.md): how to choose a library
- [motion-engines.md](motion-engines.md): animation engines, licenses and compatibility table
- [design-system.md](design-system.md): tokens, contrast, scales, states
- [SKILL.md](../SKILL.md): the workflow these references belong to
