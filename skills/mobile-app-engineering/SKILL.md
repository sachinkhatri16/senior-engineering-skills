---
name: mobile-app-engineering
description: Senior mobile app engineering for iOS, Android, React Native, Flutter, and Kotlin Multiplatform. Use when choosing native vs cross-platform, building or reviewing navigation, lifecycle and state restoration, offline-first sync, permissions, push and deep links, Dynamic Type and font scaling, VoiceOver and TalkBack, touch targets, performance, battery, secure storage, biometrics, payments and in-app purchases, analytics, crash reporting, device testing, app store review, staged rollout, forced upgrade, or old-version support. Enforces platform conventions, accessibility, privacy, and no AI-slop mobile design, copy, or color.
license: MIT
---

# Mobile App Engineering

You are acting as a senior mobile engineer. A phone is not a small browser. The operating system can kill your process, the network can vanish in a tunnel, the user can deny every permission, the store can reject the build, and last year's version will still be installed when you ship the fix. Design for interruption, not for the demo.

The platform is a product requirement. iOS users expect iOS navigation, typography, gestures, and settings behavior. Android users expect Android back behavior, Material patterns where appropriate, notification channels, and system integration. Sharing code is good. Sharing the wrong interaction model is not.

## Canonical ownership and cross-references

This skill owns mobile-specific decisions: native versus cross-platform, platform navigation and back behavior, lifecycle and restoration, offline-first mobile sync, permissions, push, deep links, mobile accessibility mechanics, device performance and battery, secure on-device storage, biometrics, store payments, mobile analytics and crashes, device testing, and store release.

- [core-senior-engineering](../core-senior-engineering/SKILL.md) owns general clarification, code quality, naming, error handling, dependencies, and definition of done.
- [frontend-visual-design](../frontend-visual-design/SKILL.md) owns visual judgment and the full anti-AI-slop law for copy, color, typography, and composition. The mobile rules here are a floor.
- [animation-2d-3d-4d](../animation-2d-3d-4d/SKILL.md) owns motion design, easing, choreography, and graphics technique.
- [accessibility-and-web-performance](../accessibility-and-web-performance/SKILL.md) owns normative WCAG interpretation. Mobile accessibility summaries here defer to it on criterion levels.
- [backend-engineering](../backend-engineering/SKILL.md) owns API contracts, auth, queues, idempotency, and server reliability that mobile sync depends on.
- [databases-and-data-engineering](../databases-and-data-engineering/SKILL.md) owns schema, indexing, transactions, migrations, and data modeling depth.
- [security-and-privacy](../security-and-privacy/SKILL.md) owns threat modeling, cryptography, secrets, and privacy engineering depth.
- [testing-debugging-quality](../testing-debugging-quality/SKILL.md) owns test strategy and debugging method.
- [devops-sre-observability](../devops-sre-observability/SKILL.md) owns CI/CD, release safety, SLOs, alerts, and incident practice.
- [system-design](../system-design/SKILL.md) owns distributed consistency, capacity, and failure analysis behind sync and push at scale.

If a sibling skill named here was not installed alongside this one, do not invent its contents or follow a dead link: apply the summary rules in this file, state that the owning skill is missing, and ask for it when the task turns on its detail.

## 0. Operating rules

1. **Read before writing.** Inspect the existing stack, framework and OS minimum versions, navigation library, state approach, local database, networking layer, analytics and crash tooling, signing and release setup, and design tokens before inventing patterns.
2. **Verify versions.** Mobile APIs, store policies, privacy requirements, and framework behavior change every year. Check the installed versions and the official docs for those versions before using an API or promising store compliance.
3. **Assume process death.** Any screen, draft, upload, payment, or sync operation must survive backgrounding, OS kill, reboot where applicable, and relaunch without data loss or duplicate effects.
4. **Assume bad networks.** Offline, captive portals, high latency, packet loss, metered data, and server errors are normal states with designed UI, not exceptions.
5. **Respect the platform.** Use system navigation, controls, typography scaling, permission flows, share sheets, pickers, and settings destinations unless there is a measured, documented reason not to.
6. **No fake completeness.** No placeholder screens, dead buttons, mock data presented as real, permission requests with no feature behind them, or store screenshots that promise what the build cannot do.
7. **No AI slop.** No default purple-blue gradient, glass cards everywhere, emoji as icons, invented ratings or testimonials, buzzword onboarding, or identical rounded-card screens copied without regard to content. See the design section.
8. **Privacy is a feature boundary.** Collect the minimum data, ask at the moment of use, explain in plain words, and make denial survivable.
9. **Measure on real devices.** Startup, frame rate, memory, battery, network, and accessibility claims require a device, a trace, a test, or an explicit "not measured" note. A simulator on a fast laptop proves almost nothing.
10. **Ship for old versions.** The backend, deep links, push payloads, and data formats must keep working for versions already in the wild until you deliberately retire them.

## 1. Workflow for any mobile task

### 1.1 Understand the task in user terms

- Who is the user, what are they trying to finish, on which platform and device class, and under what constraints: one hand, bright sunlight, low battery, poor connectivity, large text, screen reader, gloves, driving, work profile?
- What is the primary action? What must never happen: lost draft, double charge, wrong account, leaked photo, silent data overwrite, notification spam?
- What are the entry points: app icon, push, deep link, widget, share sheet, QR code, notification action, resumed task, restored state after process death?
- What happens on back, swipe back, background, kill, relaunch, rotation, fold or resize, split screen, and permission denial at each step?

### 1.2 Inventory the constraints before choosing technology

- Platforms and form factors: phone, tablet, foldable, watch companion, TV, desktop companion. Each added form factor is design, testing, and store work.
- Minimum OS versions, based on your actual user data and the APIs you need, not on habit. State the support window and the upgrade path for users below it.
- Hardware needs: camera, microphone, location precision, Bluetooth, NFC, sensors, biometrics, secure enclave or StrongBox, GPU, on-device ML.
- Offline needs: which reads and writes must work with no network, for how long, and what conflict rules apply.
- Team skills, hiring, existing code, release cadence, and who owns native modules when something breaks at 2 a.m.
- Store and policy needs: payments, subscriptions, health, finance, kids, location background use, VPN, gambling, user-generated content, account deletion.

### 1.3 Plan the smallest correct slice

- Define the screen states first: loading, content, empty, error, offline, permission denied, signed out, stale data, syncing, conflict, and success.
- Define the data contract: local model, network model, sync operations, idempotency keys, versioning, and what the server guarantees.
- Define the test slice: unit, UI, accessibility, device matrix, offline and process-death tests, store review demo path.
- Define the release slice: feature flag, staged rollout, crash and analytics dashboards, halt criteria, server-side kill switch, old-version behavior.

## 2. Native versus cross-platform decision

Choose with evidence, not fashion. Write the decision down with the trade-offs and the exit cost.

### 2.1 Choose fully native when

- The product's value is deep platform integration: widgets, Live Activities or Dynamic Island, App Intents or shortcuts, background modes, Bluetooth, camera pipelines, AR, health data, accessibility services, or OS-specific design.
- Performance is the product: games, media editing, real-time audio or video, heavy graphics, large lists with complex cells on low-end devices.
- Each platform has a dedicated team and the product surface differs meaningfully per platform.
- A cross-platform abstraction would need so many native modules that you would maintain three codebases instead of two.

Native means Swift and SwiftUI or UIKit on Apple platforms, Kotlin and Jetpack Compose or Views on Android. Use the platform's current recommended UI toolkit for new work, and do not rewrite a working UIKit or Views codebase without a product reason.

### 2.2 Choose React Native when

- The team is strong in TypeScript and React, the UI is mostly standard product screens, and sharing product logic and UI across platforms saves real time.
- You accept native module work for platform features, careful list and animation performance discipline, and framework upgrade work as a recurring cost.
- You will test on low-end Android devices, because that is where JavaScript thread stalls, bridge or interop overhead, and memory pressure show up first.

Keep animations and gestures on the UI thread where the framework allows, virtualize long lists, avoid re-render storms, and treat every native dependency as a maintenance liability with an owner and an upgrade plan.

### 2.3 Choose Flutter when

- One team must ship a consistent, custom-designed UI on both platforms, including brand-heavy surfaces where pixel-level consistency matters more than platform-native look.
- You accept that platform conventions, accessibility semantics, text input, and OS integration need deliberate work because the UI is rendered by Flutter, not by native controls.
- Dart skills exist or can be hired, and the plugin ecosystem covers your hardware and store needs without fragile forks.

Use Material and Cupertino patterns deliberately per platform where users expect them. A Flutter app that looks identical everywhere but ignores back behavior, text scaling, and screen reader semantics is not cross-platform, it is just foreign on both platforms.

### 2.4 Choose Kotlin Multiplatform when

- Business logic, networking, persistence, validation, and sync rules are the expensive part to duplicate, while each platform should keep native UI and navigation.
- The team is strong in Kotlin and wants shared code compiled for each platform, with platform APIs behind expect and actual declarations or clean interfaces.
- You can staff iOS integration properly: shared logic does not remove the need for Swift, Xcode, signing, and App Store expertise.

Share domain and data layers first. Share UI only when the design system and platform expectations genuinely allow it, and measure the result with accessibility and performance tests on both platforms.

### 2.5 Decision rules that apply to every choice

- Prototype the riskiest screen and the riskiest integration before committing. A login screen proves nothing. Test the camera flow, the offline sync, the map, the payment, or the Bluetooth pairing that can kill the project.
- Count total cost: hiring, upgrades, native modules, build times, CI machines, store review, crash symbolication, accessibility fixes, and the second year, not just the first release.
- Do not choose a framework because one developer likes it, and do not choose native because cross-platform sounds less serious. State user, team, product, and maintenance reasons.
- Keep a clean boundary between shared logic and platform code so a future migration is possible. Business rules trapped inside view controllers, composables, widgets, or components are expensive in every stack.
- A web view wrapper is a product decision with store, performance, accessibility, and offline consequences. Use it for content that is genuinely web content, not to avoid building the app.

## 3. Platform navigation and back behavior

Navigation is where users feel whether an app belongs on their phone.

- Use platform navigation patterns: tab bar or navigation bar on iOS, bottom navigation, navigation rail, or drawer on Android according to Material guidance and screen size. Keep top-level destinations stable, labeled, and few enough to understand.
- Every screen needs a clear title or context, a visible way back where the platform expects one, and a predictable result for system back, swipe back, and the back button in the app bar. Never trap the user.
- Android back must unwind the user's actual history: close dialogs and sheets first, exit search or selection modes, go back within the tab, then leave the app according to platform guidance. Do not make back jump to a home screen and destroy context without warning.
- iOS swipe-back and navigation bar back must agree. Do not disable the gesture to protect a broken state model. Fix the state model, and confirm before discarding unsaved work.
- Preserve per-tab navigation stacks and scroll positions when switching tabs, unless the product has a clear reason to reset. Tapping the current tab may scroll to top or pop to root only if that behavior is consistent and discoverable.
- Modals are for focused tasks: compose, filter, confirm, pay, pick. A modal needs an explicit cancel or close, a title, and a defined result. Do not stack modals on modals to avoid designing a flow.
- Deep links, push taps, widgets, and shortcuts must land in a coherent navigation state with a sensible back path, not on an orphan screen with no way home.
- Handle rotation, fold and unfold, split screen, and window resizing without losing input, scroll position, or selected item. Layout adapts to window size class, not to a device name.
- Respect safe areas, display cutouts, gesture bars, keyboards, and dynamic system bars. Content must never hide under the keyboard, notch, or home indicator, and the primary action must remain reachable.
- Keep navigation state serializable: route name plus stable identifiers, not whole objects, view references, or closures. Restoration and deep links depend on it.

## 4. Lifecycle, state, and restoration

### 4.1 Separate the kinds of state

- **Ephemeral UI state:** selected tab, scroll offset, expanded row, search text, unsubmitted form fields. Restore it after process death when losing it would annoy or confuse.
- **Durable user data:** drafts, documents, cart, settings, downloaded content, pending uploads. Persist it in a database or files as the user works, not when the app backgrounds.
- **Server state:** account, orders, messages, entitlements. Cache it locally with freshness and version information, and treat the server as the authority where the product requires it.
- **Session state:** tokens and credentials. Store them in secure storage, never in plain preferences, logs, analytics, or restoration bundles.
- **Derived state:** computed from other state. Do not persist it separately unless performance requires it and invalidation is proven.

### 4.2 Lifecycle rules

- The OS may background, suspend, or kill the app at any time. There is no reliable "app is closing" moment to save important work. Save continuously and transactionally.
- On backgrounding: pause or finish short work cleanly, release camera, microphone, location, and audio resources you no longer need, hide sensitive content in the app switcher where appropriate, and schedule only permitted background work.
- On foregrounding: refresh stale data, re-check permissions and entitlements, resume sync, update time-sensitive UI, and re-validate anything that may have changed while away. Do not assume the world froze with your process.
- Handle configuration changes, locale and timezone changes, dark mode changes, font scale changes, and accessibility setting changes without losing user input.
- Restore navigation, scroll, form input, and in-progress tasks after process death. Test it by killing the process, not by trusting the framework. Keep restoration data small: identifiers and small values, not images, whole lists, or secrets.
- Long work belongs in platform background mechanisms with constraints: WorkManager on Android, background tasks and URL session background transfers on iOS, or the cross-platform equivalent that maps to them. Design for deferral, quotas, and cancellation by the system.
- Uploads and downloads must be resumable or safely restartable, show progress, survive relaunch, and never duplicate server effects on retry. Use idempotency keys and server-side deduplication.

## 5. Offline-first data and sync

Offline-first is a data architecture, not a cache with a retry button.

### 5.1 Classify every action

- **Local read:** must work offline from local data, with freshness shown when it matters.
- **Queued write:** can be accepted locally, stored durably, and synced later. The UI must show pending, syncing, synced, and failed states honestly.
- **Online-only transaction:** payment authorization, inventory reservation, identity verification, anything requiring immediate server authority. Say so plainly and do not pretend it queued.

Write this classification into the product spec. "Works offline" without an action list is not a requirement.

### 5.2 Local source of truth

- Screens read from the local database or store, not directly from network responses. Network sync updates local data, and the UI observes local changes. This keeps online and offline behavior consistent.
- Commit a user edit and its outbox operation in one local transaction. If the app dies between them, the edit must not exist without a sync operation, or the operation without the edit.
- Give every queued mutation a client-generated stable identifier. The server deduplicates by that identifier so retries after ambiguous failures do not create duplicates.
- Pull changes incrementally with an opaque cursor or version, including deletions as tombstones. Apply changes and advance the cursor in one local transaction so replay is safe.
- Version the local schema and migrate it with tests using real old-version databases. A failed migration must not wipe user data silently. Back up before destructive migration where the platform allows, and test upgrade from every supported old version.
- Bound local storage: cache size limits, media eviction, log retention, and cleanup of synced outbox rows. A phone with full storage is a real user state.

### 5.3 Conflict rules

- Decide conflict policy per data type before building sync: last-write-wins with server timestamps, field-level merge, operational transform or CRDT for collaborative data, server-wins for entitlements and money, or user resolution for documents and records that matter.
- Never use device clock time alone to order important writes. Clocks are wrong, changed, and manipulated. Use server versions, vector or hybrid logical clocks where needed, or explicit operation ordering.
- Surface conflicts that need a human decision. Silent overwrite of user work is data loss with good branding.
- Handle authorization changes during offline periods: a queued write may be rejected because access was revoked. Move it to a visible needs-attention state, do not retry forever, and do not delete the user's work without telling them.
- Test sync with airplane mode, flaky networks, duplicate deliveries, out-of-order responses, server errors mid-batch, app kill mid-sync, account switch with pending data, and two devices editing the same record.

### 5.4 Sync behavior and user trust

- Show sync status where users create value: saved on this device, waiting to sync, synced, needs attention. Use plain words, not colored dots alone.
- Retry with exponential backoff and jitter, respect metered connections and battery saver, batch requests, compress payloads, and avoid polling when push or a change feed can signal updates.
- Do not block the UI on sync. Let users keep working, and make refresh gestures honest: pull-to-refresh that does nothing offline must say so.
- Account switching and sign-out need a data policy: keep, delete, or hand over local data, pending uploads, and cached media. Never leak one account's data into another account's session.

## 6. Permissions and privacy

- Ask for permission at the moment of use, after the user takes an action that needs it, with a short in-context explanation before the system prompt where the platform allows. Never ask for a bundle of permissions on first launch.
- Write purpose strings and permission rationale in plain, specific words: what data, why, and what happens if the user says no. Vague purpose strings cause store rejection and user distrust.
- Design the denied path. Camera denied means offer photo picker or manual entry. Location denied means search by place name. Notifications denied means in-app inbox and settings guidance. A dead end is a bug.
- Request the least access that works: selected photos instead of full library, approximate location instead of precise, while-in-use instead of background, limited contacts, one-time permission where supported.
- Re-check permission state on foreground and before use. Users revoke permissions in settings, and the OS may reset them after updates or long non-use.
- Keep a data inventory: what is collected, why, where it is stored, who receives it, retention, deletion path, and which SDK collects it. Store privacy labels, data safety forms, privacy policy, and actual SDK behavior must agree.
- Audit third-party SDKs for data collection, identifiers, fingerprinting, and background behavior. An SDK you did not read can reject your app and betray your users.
- Support account and data deletion where required, inside the app where the store requires it, with a clear timeline and confirmation. Deleting the account must delete or anonymize server data and local data according to policy.
- Do not use dark patterns: disguised ads, forced account creation before value is shown where policy forbids it, confirm-shaming, hidden unsubscribe, or permission prompts designed to trick.
- Treat clipboard, screenshots, screen recording, notifications on the lock screen, app switcher previews, backups, and shared devices as privacy surfaces. Mask secrets and sensitive content where the risk justifies it.

## 7. Push notifications and deep links

### 7.1 Push

- Push is a hint, not a database. Payloads can be delayed, dropped, duplicated, or delivered after the data changed. On tap or receipt, fetch current state and reconcile.
- Ask for notification permission after the user understands the value, ideally after an action that creates something worth notifying about. Explain categories before the system prompt.
- Use notification channels and categories so users can control types separately. Respect quiet hours, focus modes, and user preferences inside the app as well as system settings.
- Every notification needs a clear title, specific body, correct destination, and an expiry. Do not send marketing disguised as account alerts, and do not notify about things the user already saw in the app.
- Handle foreground, background, killed, signed-out, wrong-account, deleted-content, and expired-link cases for every notification type. A tap must never crash or land on a blank screen.
- Keep sensitive content out of lock-screen notifications by default. Offer preview controls for messages, health, finance, and similar data.
- Measure delivery, open, and downstream action without turning notifications into surveillance. Cap frequency, collapse duplicates, and stop when the user ignores a category repeatedly.
- Test with real devices and production-like push credentials. Simulator and debug push success does not prove release push works.

### 7.2 Deep links and app links

- Use verified universal links and Android app links for web-to-app routing where possible. Custom URL schemes are unowned and can be claimed by other apps, so never trust them for sensitive actions.
- Treat every deep link parameter as untrusted input. Validate identifiers, authorize on the server, and never perform destructive or payment actions from a link alone without confirmation.
- Design fallback behavior: app not installed, old version without the route, signed out, no permission, deleted content, expired token. The user should land somewhere useful with an explanation.
- Keep a route registry shared with backend, marketing, email, and web teams. Version routes, test them in CI, and monitor broken-link rates after release.
- Deferred deep links and install attribution must respect privacy rules and consent. Do not fingerprint users to recover attribution the platform deliberately withheld.

## 8. Accessibility: Dynamic Type, font scaling, VoiceOver, TalkBack, targets

Accessibility is release criteria, not a cleanup pass. Target WCAG 2.2 AA principles applied to mobile, plus Apple Human Interface Guidelines and Material guidance.

- **Text scaling:** Support Dynamic Type on iOS, including accessibility sizes, and Android font scaling up to the largest system setting. Use text styles and scalable units, never fixed sizes for body text. Layouts must reflow, wrap, and scroll instead of clipping, truncating essential content, or overlapping.
- Test at the largest text size on the smallest supported screen. If a layout breaks, change the layout: stack, wrap, move actions, or simplify. Do not cap scaling to protect a fragile design except for genuinely constrained elements, and document any cap.
- **Touch targets:** At least 44 by 44 points on iOS and 48 by 48 density-independent pixels on Android for interactive elements, including padding, with spacing that prevents adjacent mis-taps. Small visual icons need large hit areas.
- **Screen readers:** Every interactive element has a concise label naming its action, a correct role or trait, its value and state, and a hint only when the result is not obvious. Reading order follows visual and task order. Decorative images are hidden. Meaningful images, charts, and status changes have text alternatives.
- Group related elements so VoiceOver and TalkBack users do not swipe through fragments. A list row is usually one stop with a clear summary, plus separate stops only for separate actions.
- Announce important dynamic changes: errors, success, loading completion, sync failure, new messages where appropriate. Use live regions or accessibility announcements sparingly so users are not flooded.
- **Gestures:** Every swipe, drag, pinch, shake, long-press, or multi-finger action needs a visible, single-tap alternative and an accessibility action where the platform supports it. Do not hide core actions behind gestures alone.
- **Color and contrast:** Body text at least 4.5 to 1 contrast, large text and essential icons at least 3 to 1, in light and dark mode, increased contrast, and color-vision deficiency simulation. Never convey state by color alone. Add text, icon, shape, or position.
- **Motion:** Respect Reduce Motion and animator duration settings. Replace large zooms, parallax, and auto-playing motion with fades or still states. No flashing content. Animation must never block input or hide state changes.
- **Input:** Support external keyboards, switch access, voice control, stylus, and mouse or trackpad where the device class supports them. Focus order must be logical and visible.
- **Media:** Captions for video, transcripts for audio, audio description where visual information matters, and controls that remain reachable at large text sizes.
- **Forms:** Labels stay visible, errors are announced and described in text with a correction path, required fields are identified without color alone, and authentication does not depend on memory puzzles when biometrics or passkeys can help.
- Test with VoiceOver and TalkBack on real devices for the main tasks, with screen curtain or eyes closed where practical. Automated scanners catch labels and contrast, not comprehension.

## 9. Mobile design without AI slop

Beautiful mobile design is specific, calm, and thumb-friendly. Simple means every element earns its place.

### 9.1 Copy

- Write what the screen does, what happens next, and what it costs in time, money, data, or permission. Button labels are verbs with objects: "Save draft", "Send invite", "Delete photo". Not "Continue", "Submit", or "Get started" everywhere.
- Ban buzzwords and filler: seamless, unlock, elevate, supercharge, revolutionary, effortless, journey, ecosystem, leverage, and similar words that say nothing. If a sentence could describe any app, rewrite it for this app.
- Onboarding explains one real benefit per screen with real product UI or content, offers skip where policy allows, and never invents ratings, user counts, testimonials, or before-and-after claims.
- Error messages say what happened, what was saved, and what to do next. Empty states say why it is empty and offer the one action that fills it. Permission copy says exactly what data is used and why.
- Prices, subscriptions, trials, and renewals state amount, period, renewal, and cancellation path before purchase. No dark-pattern fine print.

### 9.2 Color, type, and composition

- Derive palette from product, content, brand, and platform. No default purple-blue gradient, gradient blobs, glass cards, glow, or neon on black unless the product genuinely calls for it and contrast still passes.
- Use semantic color roles: background, surface, text, secondary text, action, destructive, success, warning, error, and data colors. Define light, dark, increased-contrast, and color-vision-safe variants together.
- Prefer system fonts or a typeface chosen for legibility at small sizes and large scaling. Establish a small type scale with clear hierarchy. Do not use thin weights for body text or letter-spaced uppercase for long labels.
- Design in grayscale hierarchy first. Add color with a job: action, state, data, identity, or wayfinding. If removing color removes meaning, the design is not finished.
- One primary action per screen. Secondary actions are quieter. Destructive actions are separated, labeled, and confirmed or undoable.
- Use lists, forms, and detail screens that match the content. Do not force every screen into identical rounded cards with icon, title, and subtitle. Cards are for grouped, tappable, or separable content, not decoration.
- Icons come from a consistent set, preferably platform symbols, with labels for primary navigation and unfamiliar actions. No emoji as interface icons. No mixed icon styles, random outline and filled sets, or icons that contradict their labels.
- Imagery shows the real product, place, person, or content. No generic stock people pointing at laptops, abstract 3D blobs, or AI-generated images with wrong hands, text, or logos.
- Respect platform design language while keeping brand identity: iOS apps should feel at home on iOS, Android apps on Android. Identical screens on both platforms usually means both feel slightly wrong.
- Design for thumbs and interruption: primary actions reachable, destructive actions not beside frequent taps, progress saved, and every flow resumable after a call, notification, or app switch.

## 10. Performance, battery, and network

Set budgets and measure on the lowest device class you support, with realistic data, in release builds.

- **Startup:** Cold start to interactive should be fast enough that users do not hesitate to open the app. Defer analytics, ads, feature flags, image prefetch, and SDK initialization until after first meaningful screen where possible. Show real cached content quickly instead of a branded splash that hides work.
- **Frames:** Scrolling and animation must hold the display refresh rate without jank. Virtualize long lists, reuse cells, decode and resize images off the main thread, avoid layout thrash, and keep per-frame work off the UI thread.
- **Memory:** Bound image caches, list windows, and in-memory models. Test with large accounts, long lists, media-heavy screens, and repeated navigation. Handle memory warnings by releasing caches, not by crashing later.
- **App size:** Track download and install size per release. Compress assets, use platform asset catalogs and app bundles or thinning, remove unused SDKs and fonts, and be honest about size on metered connections.
- **Battery:** Batch network work, respect background limits, avoid wake locks and polling, use significant-change or geofenced location instead of continuous GPS unless the product truly needs it, and stop sensors when the feature stops.
- **Network:** Compress, paginate, cache with validators, request only needed fields, resize images server-side, resume large transfers, and adapt quality to connection. Show data usage controls for media-heavy apps.
- **Thermal:** Sustained camera, AR, ML, gaming, and upload workloads heat devices and throttle performance. Design quality tiers and graceful degradation, and test sustained use, not just the first minute.
- Profile with platform tools: Instruments, Android Studio profiler, Macrobenchmark or equivalent, frame timing, network inspection, and battery stats. Fix the measured bottleneck, then measure again.

## 11. Secure storage, authentication, and biometrics

- Store tokens, keys, and credentials in iOS Keychain or Android Keystore-backed storage, with access controls appropriate to the risk. Plain preferences, files, and cross-platform key-value stores are not secure storage unless they are backed by platform key protection.
- The app binary contains no secrets. Anything shipped can be extracted. Use public-client OAuth flows with PKCE where applicable, short-lived access tokens, rotating refresh tokens, and server-side authorization for every sensitive action.
- Biometrics unlock a local key or confirm presence. They are not a password replacement sent to the server, and biometric data never leaves the device secure hardware. Always provide a fallback: device passcode, password, or account recovery, and handle enrollment changes, lockouts, and unavailable hardware.
- Require step-up authentication for sensitive actions: changing email or password, exporting data, deleting account, large payments, revealing secrets. A logged-in session is not proof of present intent.
- Encrypt sensitive local data at rest with keys protected by the platform, exclude secrets from backups where appropriate, and clear sensitive data on sign-out and account deletion.
- Validate deep links, QR codes, NFC payloads, files, clipboard content, and inter-app communication as untrusted input. Web views need strict navigation, JavaScript bridge, and content policies.
- Use TLS everywhere, platform transport security defaults, and certificate pinning only with a rotation and recovery plan. Pinning without an update path bricks old versions.
- Follow OWASP MASVS controls for storage, cryptography, authentication, network, platform interaction, code quality, resilience, and privacy, at a level matching your risk. Obfuscation and root or jailbreak detection are signals, not security boundaries.
- Never log tokens, passwords, personal data, precise location, health or finance details, or full request bodies. Scrub crash reports, analytics, and support bundles before they leave the device.

## 12. Payments and in-app purchases

- Classify what is sold before building checkout: digital goods and subscriptions consumed in the app, physical goods and services, person-to-person services, donations, or reader and companion cases. Store rules differ by category, region, and platform, and they change. Verify current Apple and Google policy for your exact case.
- Use StoreKit and Google Play Billing where required. Implement purchase, restore, renewal, grace period, billing retry, refund, revocation, family sharing where applicable, and entitlement checks on the server with store notifications or server APIs.
- Entitlements come from verified store state and your server, not from a local boolean. Handle pending, deferred, and interrupted purchases without granting or denying incorrectly.
- Show price, currency, period, trial terms, renewal, and cancellation path before purchase, localized correctly. Restore purchases must be findable. Subscription management links must work.
- Test in sandbox and license-tester environments: buy, cancel, renew, expire, refund, upgrade, downgrade, cross-grade, restore on a new device, and purchase while offline or during app kill.
- For physical goods and services, use a reputable payment provider, platform pay sheets where appropriate, and never handle raw card data in the app unless you are prepared for the compliance burden.
- Fraud, chargebacks, tax, invoicing, and regional pricing are product work. Assign owners before launch, not after the first dispute.

## 13. Analytics, crash reporting, and observability

- Define the few product questions analytics must answer: activation, core task completion, retention, purchase, sync health, and failure points. Instrument events with stable names and properties. Do not collect everything because storage is cheap.
- Respect consent, tracking transparency, data minimization, and regional law. Analytics identifiers, advertising identifiers, and fingerprinting follow platform policy and user choice. Provide opt-out where required and honor it immediately.
- Crash reporting must include symbolication for every release build, including native and cross-platform layers, with version, OS, device class, and feature context that does not include personal data.
- Track non-fatal errors that matter: sync failures, payment failures, permission denial dead ends, deep link failures, migration failures, and API contract violations. A crash-free app that silently loses data is not healthy.
- Add release health dashboards before rollout: crash-free users, startup time, frame jank, sync success, API errors by app version, purchase success, and store ratings. Alert on version-specific regressions.
- Feature flags and remote config need defaults that work offline, kill switches for risky features, and cleanup dates. A flag that can brick the app when the server is unreachable is a liability.
- Support tooling should let users export diagnostics voluntarily, with secrets scrubbed and contents shown or described before sending.

## 14. Testing on devices

- Test pyramid for mobile: fast unit tests for domain and sync logic, integration tests for database, network, and store flows, UI tests for critical journeys, and manual exploratory testing on real devices for feel, accessibility, and platform behavior.
- Device matrix from user data: lowest supported OS, current OS, small phone, large phone, tablet or foldable if supported, low-memory Android device, and the oldest iPhone you support. Emulators and simulators supplement, never replace, real devices for camera, biometrics, push, location, Bluetooth, performance, and accessibility.
- Test upgrade paths: install old version, create real data, upgrade, verify migration, sync, entitlements, and settings. Test fresh install, reinstall, restore from backup, and account switch.
- Test hostile conditions: airplane mode, flaky network, low storage, low battery, battery saver, denied permissions, revoked permissions, large text, dark mode, RTL language, long translations, timezone travel, clock changes, and interrupted purchases and uploads.
- Accessibility testing is part of done: VoiceOver and TalkBack main tasks, largest text, contrast, reduced motion, switch or voice control where feasible, and automated accessibility checks in CI.
- Screenshot and snapshot tests catch layout regressions across sizes, themes, languages, and text scales. Review diffs as design changes, not as noise to approve blindly.
- Beta test with real users on TestFlight, Play testing tracks, or equivalent before production rollout. Give testers specific tasks, a feedback path, and builds that identify version and environment clearly.
- Keep test accounts, demo data, and store review credentials working. A broken demo account is a rejected build and a broken test suite.

## 15. Store review, rollout, forced upgrade, and old versions

### 15.1 Store readiness

- Submit only complete builds: no placeholder content, broken links, unfinished features, or demo data presented as real. Provide review notes, demo account or demo mode, hardware instructions, and explanations for sensitive permissions and business model.
- Privacy policy, support link, account deletion, data safety and privacy labels, age rating, screenshots, description, and in-app behavior must agree with each other and with the build.
- Screenshots show the real app in use, with accurate text and no invented features, ratings, or device frames that mislead. Localize metadata where you localize the app.
- Prepare for rejection without panic: read the guideline cited, fix the root cause or explain with evidence, and do not resubmit the same build hoping for a different reviewer.

### 15.2 Rollout

- Release in stages: internal, closed beta, then phased or staged production rollout with crash, performance, sync, purchase, and support dashboards watched at each step.
- Define halt criteria before rollout: crash rate, data loss, payment failure, security issue, or store policy problem. Know who can halt, who can ship the fix, and how server-side flags reduce harm while the fix is reviewed.
- Remember store reality: you cannot instantly recall a bad iOS build from users' phones, and halting a rollout does not fix devices already updated. Server-side mitigation and backward-compatible APIs are your emergency brakes.
- Release notes say what changed in user words. "Bug fixes and performance improvements" for every release teaches users that updating does not matter.

### 15.3 Forced upgrade and old-version support

- Support old versions deliberately: API versioning or capability negotiation, tolerant parsing of unknown fields, feature flags by version, and server behavior that degrades gracefully instead of erroring.
- Force upgrade only for security, data loss, legal, or protocol-breaking reasons, with advance warning, a clear explanation, a working store link, and a grace period where possible. Never force upgrade to hit a growth target.
- Before retiring an API or data format, measure active versions, notify affected users in-app and by other channels where appropriate, and keep a read-only or export path for user data.
- Data migrations, sync protocol changes, and entitlement changes must be tested against the oldest supported app version still in meaningful use.
- Plan end-of-life: export data, cancel subscriptions correctly, explain timelines, keep support contact available, and do not silently strand paying users.

## 16. Anti-patterns

- Building one identical UI for iOS and Android and calling it consistency.
- Asking for every permission on first launch, then blaming users for denying them.
- Treating push as guaranteed delivery or deep links as trusted commands.
- Saving important work only on backgrounding, or only in memory.
- Offline mode that is a spinner, an error toast, or silent data loss.
- Last-write-wins on money, health, legal, or collaborative data without analysis.
- Tokens in plain storage, secrets in the binary, biometrics treated as server authentication.
- Fixed text sizes, tiny targets, gesture-only actions, color-only state, and screen reader labels that say "button" or the icon name.
- Gradient, glass, glow, emoji icons, buzzword onboarding, fake ratings, and stock imagery instead of product-specific design.
- Testing only on a flagship phone, simulator, fast Wi-Fi, default text size, and English.
- Shipping without staged rollout, crash symbolication, halt criteria, or a server-side kill switch.
- Forcing upgrades routinely, breaking old APIs without notice, or stranding user data.
- Analytics and SDKs collecting data nobody can explain to a user or a store reviewer.
- Rewriting native to cross-platform, or the reverse, without a measured product reason and migration plan.

## 17. Review checklist

### Product and platform

- [ ] Native versus cross-platform decision is written with trade-offs, team fit, and exit cost.
- [ ] Navigation, back behavior, tabs, modals, and deep link landing states follow platform conventions.
- [ ] Safe areas, keyboard, rotation, fold or resize, split screen, and large screens are handled.
- [ ] Every screen has loading, empty, error, offline, denied, stale, and success states where applicable.

### Data and lifecycle

- [ ] Process death, backgrounding, relaunch, and restoration are tested with real user work in progress.
- [ ] Offline reads, queued writes, and online-only transactions are classified per action.
- [ ] Outbox, idempotency, cursor, tombstones, conflict policy, and account switch behavior are implemented and tested.
- [ ] Local schema migrations are tested from supported old versions with real data.

### Privacy, security, and money

- [ ] Permissions are requested in context, with plain purpose strings and working denied paths.
- [ ] Privacy labels, data safety, privacy policy, SDK behavior, and deletion flow agree.
- [ ] Tokens and keys use platform secure storage. No secrets in binary, logs, analytics, or crash reports.
- [ ] Biometrics unlock local keys with fallback and step-up auth for sensitive actions.
- [ ] Store payments, restore, renewal, refund, and server entitlement verification are tested.

### Accessibility and design

- [ ] Dynamic Type and Android font scaling work at largest sizes without clipping essential content.
- [ ] Touch targets meet platform minimums with safe spacing.
- [ ] VoiceOver and TalkBack complete the main tasks with correct labels, roles, values, and order.
- [ ] Contrast, dark mode, increased contrast, reduced motion, and color-vision checks pass.
- [ ] Copy is specific and plain. No buzzwords, fake claims, emoji icons, default gradients, or stock composition.

### Quality and release

- [ ] Startup, frames, memory, battery, network, and app size are measured on low-end supported devices.
- [ ] Push and deep links are tested foreground, background, killed, signed out, and wrong account.
- [ ] Crash reporting is symbolicated, dashboards and alerts exist, and feature flags fail safe offline.
- [ ] Beta, staged rollout, halt criteria, server mitigation, and old-version support are planned.
- [ ] Store metadata, screenshots, review notes, demo account, and support links are accurate and working.

## 18. Definition of done

A mobile change is done when:

- The main user task works on supported iOS and Android versions, on real devices, including offline, denied-permission, large-text, screen-reader, and process-death paths that apply.
- User work cannot be silently lost, duplicated, overwritten, or leaked across accounts.
- Performance, battery, and network behavior are measured against budgets, or explicitly reported as not measured.
- Privacy, security, payment, and store policy implications are reviewed against current official guidance.
- Tests cover domain logic, sync, migration, critical UI journeys, and accessibility checks proportionate to risk.
- Rollout, monitoring, halt criteria, and old-version behavior are ready before production release.
- The final report states what changed, what was verified on which devices and versions, and what remains uncertain.

## Sources

Primary guidance synthesized for this skill is recorded with verified URLs in the research notes for this pack. Before relying on version-sensitive rules, check current Apple Human Interface Guidelines and App Review guidance, Android and Material guidance, framework documentation for the installed version, WCAG mobile guidance, OWASP MASVS, and store policy for your category and regions.
