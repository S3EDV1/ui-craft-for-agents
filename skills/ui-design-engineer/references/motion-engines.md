# Animation and motion libraries: reference
Checked 5 Dec 2026. Every URL below returned HTTP 200 on that date (redirects followed; the final URL is the one listed).
Licenses come from the GitHub license field or the vendor's own page.

## SHORTLIST (the ones that matter)

### Web / React: UI transitions and micro-interactions
- Motion (formerly Framer Motion): best for React component animation, layout animation, gestures, enter/exit. MIT, free. Optional paid Motion+ (one-time payment) adds premium components and tools.
  https://motion.dev | https://github.com/motiondivision/motion | https://motion.dev/plus
- AutoAnimate: one line adds smooth add/remove/reorder animation to lists. MIT, free.
  https://auto-animate.formkit.com
- React Spring: physics (spring) based animation for React. MIT, free.
  https://www.react-spring.dev | https://github.com/pmndrs/react-spring

### Web: scroll, page and timeline animation
- GSAP (+ ScrollTrigger, SplitText, MorphSVG, Flip...): best for complex timelines and scroll-driven animation. Free for commercial use since v3.13 (Apr 2025, Webflow), all plugins included, under GSAP's "no charge" license (not an OSI open-source license).
  https://gsap.com | https://gsap.com/community/standard-license/
- Lenis: smooth scrolling, pairs with GSAP or Motion. MIT, free.
  https://lenis.dev/ | https://github.com/darkroomengineering/lenis
- Anime.js: small, lightweight JS animation engine. MIT, free.
  https://animejs.com | https://github.com/juliangarnier/anime
- View Transition API: native browser page/route transitions, no library. Free.
  https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API

### Vector animation (web and mobile)
- Rive: interactive vector animation with state machines, runs on web, React, iOS, Android, Flutter, React Native. Runtimes are MIT. Editor has a free plan (free exports play a Rive splash screen); paid plans remove it. Best for interactive, stateful animations (buttons, onboarding, characters).
  https://rive.app | https://rive.app/pricing | https://rive.app/runtimes | https://rive.app/docs/getting-started/introduction | https://github.com/rive-app/rive-react | https://github.com/rive-app/rive-react-native
- Lottie (Airbnb lottie-web) and dotLottie: plays After Effects animations exported as JSON, non-interactive. MIT, free. LottieFiles has a library of free and paid animations.
  https://lottie.airbnb.tech/ | https://github.com/airbnb/lottie-web | https://lottiefiles.com | https://github.com/LottieFiles/dotlottie-web

### 3D
- three.js: the standard WebGL/WebGPU 3D library. MIT, free.
  https://threejs.org | https://github.com/mrdoob/three.js
- React Three Fiber (+ drei helpers): three.js in React components. MIT, free.
  https://r3f.docs.pmnd.rs/ | https://github.com/pmndrs/react-three-fiber | https://github.com/pmndrs/drei
- Spline: visual 3D design tool with a React embed. Tool has free and paid plans; the React package is on GitHub.
  https://spline.design | https://github.com/splinetool/react-spline

### Mobile: React Native / Expo
- React Native Reanimated: smooth UI-thread animations, the default choice. MIT, free.
  https://docs.swmansion.com/react-native-reanimated/ | https://github.com/software-mansion/react-native-reanimated
- React Native Gesture Handler: gestures to drive Reanimated. MIT, free.
  https://github.com/software-mansion/react-native-gesture-handler
- React Native Skia: 2D graphics, shaders, custom effects. MIT, free.
  https://shopify.github.io/react-native-skia/
- lottie-react-native: Lottie on mobile. Apache-2.0, free.
  https://github.com/lottie-react-native/lottie-react-native
- Rive for React Native: https://github.com/rive-app/rive-react-native

### Mobile: native / Flutter
- SwiftUI animation (iOS): built in, free. https://developer.apple.com/documentation/swiftui/animation
- Jetpack Compose animation (Android): built in, free. https://developer.android.com/develop/ui/compose/animation/introduction
- Flutter animations: built in, free. https://docs.flutter.dev/ui/animations
- flutter_animate: simple chained effects for Flutter. https://pub.dev/packages/flutter_animate
- Flutter packages: https://pub.dev/packages/rive | https://pub.dev/packages/lottie

## EXTRAS (narrower; license read from GitHub's license field on 2026-12-05)

| Tool | What it is | License | Status note |
|---|---|---|---|
| Swup (https://swup.js.org/ , https://github.com/swup/swup) | Page transitions for multi-page sites | MIT | Not re-checked in this pass |
| Barba.js (https://barba.js.org/ , https://github.com/barbajs/barba) | Page transitions | MIT | Last push on GitHub: 2024-12 |
| Theatre.js (https://www.theatrejs.com/ , https://github.com/theatre-js/theatre) | Visual timeline editor for motion and 3D scenes | Apache-2.0 | Not re-checked in this pass |
| use-gesture (https://github.com/pmndrs/use-gesture) | Drag, pinch and scroll gestures for React | MIT | Last push on GitHub: 2024-07 |
| Babylon.js (https://www.babylonjs.com/) | Alternative 3D engine | Apache-2.0 | Active (pushed 2026-12) |
| AOS (https://aos.js.org/ , https://github.com/michalsnik/aos) | Simple animate-on-scroll | MIT | Last push on GitHub: 2024-03. Low activity. Prefer CSS scroll-driven animation or Motion for new work. |
| tw-animate-css (https://github.com/Wombosvideo/tw-animate-css) | Tailwind animation utilities, replaces tailwindcss-animate | MIT (per the component reference) | Needed by several shadcn-style libraries |
| Expo GL (https://docs.expo.dev/versions/latest/sdk/gl-view/) | OpenGL view for Expo | Part of the Expo repo, MIT | Active (pushed 2026-12) |
| Web Animations API (https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API) | Native browser animation API | Web standard | Check browser support for the features you use |
| Leva (https://github.com/pmndrs/leva) | Debug controls for tweaking values | MIT | Last push on GitHub: 2025-11. A dev tool, not for production UI. |

## Compatibility data

<!-- BEGIN generated:compat -->
| Tool | npm package | Latest version | Published | License (npm field) | React peer | React Native peer | Runtime deps | Min / gzip KB | Size source |
|---|---|---|---|---|---|---|---|---|---|
| Motion | motion | 15.0.3 | 2026-12-15 | MIT | ^18.0.0 or ^19.0.0 | none declared | 1 | 200.6 / 70.1 | [Bundlephobia API](https://bundlephobia.com/package/motion@15.0.3), 2026-12-19 |
| AutoAnimate | @formkit/auto-animate | 0.11.0 | 2026-11-23 | MIT | none declared | none declared | 0 | 10.4 / 4.0 | [Bundlephobia API](https://bundlephobia.com/package/@formkit/auto-animate@0.11.0), 2026-12-05 |
| React Spring | @react-spring/web | 10.1.2 | 2026-06-24 | MIT | ^16.8.0 or ^17.0.0 or ^18.0.0 or ^19.0.0 | none declared | 5 | 50.1 / 19.8 | [Bundlephobia API](https://bundlephobia.com/package/@react-spring/web@10.1.2), 2026-12-05 |
| GSAP | gsap | 3.15.1 | 2026-11-04 | GSAP 'no charge' license | none declared | none declared | 0 | 69.0 / 26.8 | [Bundlephobia API](https://bundlephobia.com/package/gsap@3.15.1), 2026-12-05 |
| Lenis | lenis | 1.3.32 | 2026-12-18 | MIT | >=17.0.0 | none declared | 0 | 24.1 / 6.8 | [Bundlephobia API](https://bundlephobia.com/package/lenis@1.3.32), 2026-12-19 |
| Anime.js | animejs | 5.1.0 | 2026-12-16 | MIT | none declared | none declared | 0 | 127.6 / 44.6 | [Bundlephobia API](https://bundlephobia.com/package/animejs@5.1.0), 2026-12-19 |
| Rive | @rive-app/react-canvas | 4.45.0 | 2026-12-18 | MIT | ^16.8.0 or ^17.0.0 or ^18.0.0 or ^19.0 | none declared | 1 | 377.9 / 94.2 | [Bundlephobia API](https://bundlephobia.com/package/@rive-app/react-canvas@4.45.0), 2026-12-19 |
| Lottie | lottie-web | 5.13.0 | 2025-05-21 | MIT | none declared | none declared | 0 | 298.7 / 75.0 | [Bundlephobia API](https://bundlephobia.com/package/lottie-web@5.13.0), 2026-12-05 |
| three.js | three | 0.187.0 | 2026-10-30 | MIT | none declared | none declared | 0 | 724.9 / 181.3 | [Bundlephobia API](https://bundlephobia.com/package/three@0.187.0), 2026-12-05 |
| React Three Fiber | @react-three/fiber | 9.8.2 | 2026-10-14 | MIT | >=19 <19.4 | >=0.78 | 10 | 178.6 / 56.3 | [Bundlephobia API](https://bundlephobia.com/package/@react-three/fiber@9.8.2), 2026-12-05 |
| Spline | @splinetool/react-spline | 4.2.0 | 2026-11-05 | not stated on npm | any | none declared | 4 | 4.0 / 1.9 | [Bundlephobia API](https://bundlephobia.com/package/@splinetool/react-spline@4.2.0), 2026-12-05 |
| React Native Reanimated | react-native-reanimated | 4.8.1 | 2026-12-04 | MIT | any | 0.87 - 0.89 | 2 | not measured | none |
| React Native Gesture Handler | react-native-gesture-handler | 3.5.1 | 2026-12-01 | MIT | any | any | 2 | not measured | none |
| React Native Skia | @shopify/react-native-skia | 2.14.0 | 2026-10-01 | MIT | >=19.0 | >=0.78 | 6 | not measured | none |
| lottie-react-native | lottie-react-native | 7.5.2 | 2026-12-08 | Apache-2.0 | >=19.2 | >=0.84 | 0 | not measured | none |
| Rive for React Native | rive-react-native | 9.8.6 | 2026-10-15 | MIT | any | any | 0 | not measured | none |
| Swup | swup | 4.10.0 | 2026-09-03 | MIT | none declared | none declared | 2 | 25.9 / 9.0 | [Bundlephobia API](https://bundlephobia.com/package/swup@4.10.0), 2026-12-05 |
| Barba.js | @barba/core | 2.10.3 | 2024-08-12 | MIT | none declared | none declared | 2 | 30.5 / 9.6 | [Bundlephobia API](https://bundlephobia.com/package/@barba/core@2.10.3), 2026-12-05 |
| Theatre.js | @theatre/core | 0.7.2 | 2024-05-19 | Apache-2.0 | none declared | none declared | 1 | 97.7 / 30.7 | [Bundlephobia API](https://bundlephobia.com/package/@theatre/core@0.7.2), 2026-12-05 |
| use-gesture | @use-gesture/react | 10.3.1 | 2024-03-21 | MIT | >= 16.8.0 | none declared | 1 | 27.9 / 8.7 | [Bundlephobia API](https://bundlephobia.com/package/@use-gesture/react@10.3.1), 2026-12-05 |
| Babylon.js | @babylonjs/core | 9.40.0 | 2026-12-14 | Apache-2.0 | none declared | none declared | 0 | 8298.8 / 1853.1 | [Bundlephobia API](https://bundlephobia.com/package/@babylonjs/core@9.40.0), 2026-12-19 |
| AOS | aos | 2.3.4 | 2018-10-03 | MIT | none declared | none declared | 3 | 13.8 / 4.6 | [Bundlephobia API](https://bundlephobia.com/package/aos@2.3.4), 2026-12-05 |
| tw-animate-css | tw-animate-css | 1.5.0 | 2026-12-15 | MIT | none declared | none declared | 0 | 29.9 / 2.2 | [Bundlephobia API](https://bundlephobia.com/package/tw-animate-css@1.5.0), 2026-12-19 |
| Leva | leva | 0.10.1 | 2025-10-31 | MIT | ^18.0.0 or ^19.0.0 | none declared | 11 | 195.9 / 65.1 | [Bundlephobia API](https://bundlephobia.com/package/leva@0.10.1), 2026-12-05 |

Data read on 2026-12-19 from the npm registry (version, publish date, license field, peer and runtime dependencies) and the Bundlephobia API (minified and gzip size of the whole package, default import, so tree-shaking can make real bundles smaller).
Not recorded: SSR support, Tailwind compatibility and other framework-specific behavior. These need a test in your own stack, so check the project docs. A license shown here is the npm field only. The license notes above and the LICENSE file in each repo decide.
Not listed: native and built-in tools (SwiftUI, Jetpack Compose, Flutter, View Transition API, Web Animations API), which have no npm package.
<!-- END generated:compat -->

## Notes
- Skipped: Popmotion (returned 403 to my check, and Motion supersedes it), docs.rive.app (did not load; rive.app/docs works instead), swup.js (bad domain; swup.js.org works).
- framer.com/motion now redirects to motion.dev.
- Licenses were read from GitHub's license field. Motion+, Rive plans, Spline and LottieFiles assets have paid tiers; check current prices on their sites before buying.

## Starting points by job (not defaults for every project)
Pick one engine per job and add another only when the project needs it. Combining Motion, GSAP and Lenis is a project-specific decision, because they can compete for control of animation and scroll. See `references/library-choice.md`.
- React web app: Motion for component animation. Add GSAP only for complex timelines or scroll sequences. Add Lenis only if smooth scrolling is a design requirement and you have tested keyboard and anchor behavior.
- Vector or illustrated animation: Rive (interactive) or Lottie (playback only). 3D: three.js or React Three Fiber, only when 3D is the point.
- Mobile app (React Native): Reanimated + Gesture Handler. Rive or Lottie for vector animation, Skia for custom effects.

## Related references

- [library-choice.md](library-choice.md): how to choose a library
- [ui-component-collections.md](ui-component-collections.md): free component collections and license limits
- [visual-review.md](visual-review.md): check a UI from real screenshots
- [SKILL.md](../SKILL.md): the workflow these references belong to
