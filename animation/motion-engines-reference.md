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

## EXTRAS (useful, narrower)
- Swup: page transitions for multi-page sites. MIT. https://swup.js.org/ | https://github.com/swup/swup
- Barba.js: page transitions. https://barba.js.org/
- Theatre.js: visual timeline editor for motion and 3D scenes. Apache-2.0. https://www.theatrejs.com/ | https://github.com/theatre-js/theatre
- use-gesture: drag/pinch/scroll gestures for React. MIT. https://github.com/pmndrs/use-gesture
- Babylon.js: alternative 3D engine. https://www.babylonjs.com/
- AOS: simple animate-on-scroll. https://aos.js.org/
- tw-animate-css (Tailwind animation utilities, replaces tailwindcss-animate): https://github.com/Wombosvideo/tw-animate-css
- Expo GL (OpenGL for Expo): https://docs.expo.dev/versions/latest/sdk/gl-view/
- Web Animations API (native): https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API
- Leva (debug controls for tweaking values): https://github.com/pmndrs/leva

## Notes
- Skipped: Popmotion (returned 403 to my check, and Motion supersedes it), docs.rive.app (did not load; rive.app/docs works instead), swup.js (bad domain; swup.js.org works).
- framer.com/motion now redirects to motion.dev.
- Licenses were read from GitHub's license field. Motion+, Rive plans, Spline and LottieFiles assets have paid tiers; check current prices on their sites before buying.

## Suggested stack
- React web app: Motion + GSAP ScrollTrigger + Lenis, Lottie or Rive for icons/illustrations, R3F for 3D.
- Mobile app (React Native): Reanimated + Gesture Handler, Rive or Lottie for vector animation, Skia for custom effects.
