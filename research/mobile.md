# Mobile App Engineering Research Notes

Research date: 2026-12-26.

Method: searched official Apple, Android, Material, React Native, Flutter, Kotlin Multiplatform, W3C, OWASP, and store guidance, plus a book and a distributed-systems paper. Opened and verified the primary pages listed as verified below. All skill text is original synthesis. No copyrighted text was copied. Store policy, OS behavior, and framework APIs change frequently, so version-sensitive rules in the skill instruct the reader to re-check current official guidance.

## Verified primary sources opened

### Apple

- Apple Human Interface Guidelines, Accessibility: https://developer.apple.com/design/human-interface-guidelines/accessibility
  - Contributed: intuitive, perceivable, adaptable framing; larger text and Dynamic Type guidance including enlarging text by at least 200 percent; iOS default and minimum type sizes; WCAG AA contrast values used by Accessibility Inspector; system colors; conveying information with more than color; VoiceOver description; captions and transcripts; haptics with audio cues; default and minimum control sizes including 44 by 44 points default on iOS and iPadOS; spacing around controls; simple gestures and gesture alternatives; Voice Control, Switch Control, Full Keyboard Access; avoiding time-boxed UI; Reduce Motion behavior.
- Apple App Review: https://developer.apple.com/app-store/review/
  - Contributed: review preparation, demo account and review information, app completeness as a common issue, crashes and placeholder content, broken links, privacy policy requirements, clear permission purpose strings, accurate screenshots, substandard UI, web-clipping and copycat concerns, misleading users, and expedited review for critical bug fixes.

### Android and Material

- Android Developers, Accessibility foundations: https://developer.android.com/design/ui/mobile/guides/foundations/accessibility?authuser=4
  - Contributed: scalable pixels for font size, body text floor, 4.5 to 1 text contrast, 3 to 1 non-text contrast, TalkBack semantics and descriptions, decorative items hidden, grouping for screen reader navigation, Voice Access, Switch Access, accessibility actions instead of gesture-only flows, and 48 dp minimum touch targets.
- Android Developers, Build an offline-first app: https://developer.android.com/topic/architecture/data-layer/offline-first
  - Contributed: offline-first definition, local data source as canonical source of truth for reads, network source as actual shared state, repositories combining sources, UI and domain layers not talking directly to network, custom synchronization with Room and WorkManager versus managed services, separate local, network, and external models, reactive reads, and error handling strategies.
- Material Design 3, Accessibility overview: https://m3.material.io/foundations/overview/principles
  - Contributed: accessibility by default, anticipating wide human experience to prevent redesign debt, honoring individual adaptation, learning from users with varied abilities before defining solutions, and treating WCAG minimums as a starting point.

### Cross-platform frameworks

- React Native, Accessibility: https://ReactNative.dev/docs/0.77/accessibility
  - Contributed: VoiceOver and TalkBack integration, accessible grouping, labels, hints, language, live regions, roles, states, values, modal and hidden accessibility elements, and platform differences in implementation. Note: this opened page is versioned 0.77, so the skill instructs checking docs for the installed version.
- Flutter, Accessibility: https://docs.flutter.dev/ui/accessibility
  - Contributed: accessibility checklist before shipping, WCAG and EN 301 549 context, active interactions must do something, TalkBack and VoiceOver testing, contrast, context switching, tappable targets, undoable important actions, color vision deficiency testing, and large scale factor legibility.
- Flutter, Restore state on Android: https://docs.flutter.dev/platform-integration/android/restore-state-android
  - Contributed: OS may kill backgrounded apps, restoration manager providing state as it changes, instance state versus long-lived state, restoration scope and identifiers, navigation restoration, and testing restoration. Found through search results and used for lifecycle synthesis.
- Flutter, Restore state on iOS: https://docs.flutter.dev/platform-integration/ios/restore-state-ios
  - Contributed: same process-death model on iOS and extra Xcode setup for restoration. Found through search results.
- Kotlin Multiplatform, Share code between platforms: https://kotlinlang.org/docs/reference/mpp-share-on-platforms.html
  - Contributed: sharing common business logic, sharing among subsets of platforms through hierarchical source sets, expect and actual declarations for platform APIs, and connecting platform-specific libraries. Supports the skill position that KMP shares logic while keeping native UI and platform expertise.

### Accessibility standard

- W3C, Guidance on Applying WCAG 2.2 to Mobile Applications (WCAG2Mobile): https://www.w3.org/TR/wcag2mobile-22/
  - Contributed: informative, non-normative guidance for applying WCAG 2.2 A and AA to native, mobile web, and hybrid apps; screen or view as the mobile unit corresponding to web page; mobile-relevant criteria including orientation, reflow, pointer gestures, motion actuation, dragging movements, target size minimum, redundant entry, and accessible authentication. The document status and limits are noted: it does not by itself ensure full mobile accessibility.

### Store release

- Google Play Console Help, Release app updates with staged roll-outs: https://support.google.com/googleplay/android-developer/answer/6346149?hl=en-GB
  - Contributed: staged rollouts for updates, random user eligibility, halt and resume behavior, users already updated remaining on the halted version, country targeting, monitoring crashes and feedback during rollout, and updating store listing after full rollout.
- Apple App Store Connect Help, Release a version update in phases: https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases/
  - Contributed through search results: seven-day phased release percentages, manual download availability during phased release, pausing limits, and removing from sale stopping phased release. Verify current percentages and rules before release planning.

### Security

- OWASP Mobile Application Security project material found through search, including MASVS control groups: storage, cryptography, authentication, network, platform, code quality, resilience, and privacy.
  - Search result opened as background: https://owasp.github.io/DevSecOpsGuideline/2-Process/2-4-Test/2-4-3-Mobile-Application-Security-Test/
  - Contributed: using MASVS as verification requirements, MASTG as testing method, testing profiles by risk, and mobile-specific threat surface. The skill names MASVS groups without copying control text. Verify current MASVS and MASTG versions before a formal assessment.

### Books, papers, and projects

- Luke Wroblewski, Mobile First, A Book Apart, 2011. Publisher note found at: https://mobile-first.abookapart.com/00-publishers-note/
  - Contributed at concept level only: mobile constraints force prioritization of content, actions, input, and layout. No book text copied.
- Marc Shapiro, Nuno Preguica, Carlos Baquero, Marek Zawirski, Conflict-free Replicated Data Types, SSS 2011. Author page found at: https://cbaquero.github.io/web/papers/conflict-free-replicated-data-types/
  - Contributed at concept level: strong eventual consistency, state-based and operation-based CRDTs, convergence without coordination, and why collaborative offline data needs designed merge semantics rather than ad hoc last-write-wins. No paper text copied.
- Now in Android sample and Android offline-first guidance.
  - Android Developers Blog announcement found at: https://android-developers.googleblog.com/2022/05/now-in-android-sample-app-alpha.html
  - Contributed at concept level: Compose and Material 3, adaptive layouts, official architecture guidance, unidirectional data flow, Room and DataStore offline-first storage, and WorkManager synchronization with exponential backoff. The skill does not copy sample code.

## Synthesis decisions

- Native versus cross-platform is framed as a total-cost and product-fit decision, not a hierarchy. React Native, Flutter, and Kotlin Multiplatform each get conditions where they fit and costs that must be staffed.
- Offline-first rules combine Android local-source-of-truth guidance with outbox, idempotency, cursor, tombstone, and conflict practices from distributed systems. The skill separates local reads, queued writes, and online-only transactions because vague offline claims cause data loss.
- Accessibility numbers use platform guidance first: 44 by 44 points on iOS, 48 by 48 dp on Android, Dynamic Type and Android font scaling, WCAG AA contrast. WCAG2Mobile is treated as informative mapping, not as a replacement for platform guidance or user testing.
- Anti-AI-slop mobile rules extend the pack design law into mobile copy, onboarding, permission text, pricing, color roles, icon systems, and platform feel. The point is specificity: real content, real actions, honest prices, and design derived from product and platform.
- Store rules are deliberately category-aware. Payments, privacy, account deletion, kids, health, finance, background location, and similar areas require checking current Apple and Google policy for the exact app, region, and business model.
- Forced upgrade is treated as a last resort. Old-version support, tolerant APIs, staged rollout, halt criteria, and server-side mitigation come first because store binaries cannot be recalled instantly.

## Gaps and re-verification list

- Apple Human Interface Guidelines and App Review Guidelines evolve with OS releases. Re-check navigation, control sizes, privacy, payments, account deletion, and accessibility nutrition label rules before submission.
- Google Play policy, target API requirements, data safety, billing, and staged rollout behavior change. Re-check Play Console help and policy center for the app category and regions.
- React Native page opened was versioned. Check accessibility, performance, and new architecture guidance for the installed React Native and Expo versions if applicable.
- Flutter docs reflect a specific Flutter version on the page. Check semantics, restoration, Impeller or rendering behavior, and platform integration for the installed SDK.
- Kotlin Multiplatform and Compose Multiplatform stability and iOS integration details move quickly. Verify library maturity, build tooling, and App Store submission path for the exact versions.
- OWASP MASVS and MASTG versions and testing profiles should be verified before using them as an assessment checklist.
- Legal accessibility and privacy duties vary by jurisdiction and sector. This skill is engineering guidance, not legal advice.
- No live device testing, store submission, payment sandbox, push delivery, or accessibility user testing was performed for this skill. It is guidance synthesized from sources, not a tested sample app.
- Wearables, TV, automotive, spatial computing, and game-specific mobile engineering are out of scope except where phone and tablet decisions touch them.
