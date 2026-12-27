# Critical Cross-Review: Frontend Skills

Date of review: 2026-12-26 (Asia/Kathmandu)

Scope reviewed:

- `skills/frontend-visual-design/SKILL.md`
- `skills/animation-2d-3d-4d/SKILL.md`
- `skills/frontend-engineering/SKILL.md`
- `skills/accessibility-and-web-performance/SKILL.md`
- `README.md` and `AGENTS.md` for consistency only. Neither was edited in this review.

Note on a moving target: `README.md` and `AGENTS.md` changed while this review was running (installer layouts, precedence rules, and an explicit statement that the pack has no mobile skill were added by parallel work). The consistency findings below are against the versions re-read after those changes. Word counts for those two files therefore do not isolate this review's effect, and this review made no edits to them.

## Verdict

The four skills were already strong, specific, and unusually honest about trade-offs. The main risks were not missing basics. They were:

1. Duplicated rules with no declared owner, so an AI loading two skills could follow the weaker or older copy.
2. Anti-AI-slop enforcement that relied on banned lists an AI can evade with synonyms, with no provenance requirement for claims and no audit procedure.
3. Several normative statements that blurred WCAG conformance thresholds, platform guidelines, AAA targets, and product design rules. An AI repeating those numbers in an audit report would misstate the standard.
4. A small number of factual overstatements and stale or vague platform claims (heading rules, texture dimensions, WebGPU detection, CLS/INP computation, axe configuration) that an AI would apply confidently and wrongly.
5. Missing senior territory: dark patterns and honest persuasion, validation with real users, data-visualization uncertainty, view transitions, identity-scoped cache clearing, pseudo-localization, and Trusted Types.

Clear problems were fixed directly in the four skill files. Larger structural questions are left as recommendations below.

## Findings and fixes

### Cross-cutting: duplication without ownership (high)

Finding: Contrast, target size, focus, reduced motion, form validation, motion duration, and anti-slop rules appeared in two to four skills with slightly different numbers and wording. Examples: touch targets were "aim 40-48px" in visual design, "44x44 design target" in accessibility, and "44x44 comfortable" in frontend engineering. Motion durations were 80-180/150-300/250-450ms in animation but 100-200/200-350ms in frontend engineering. Form validation was "on submit or blur" in visual design but "on submit first, do not error on blur before the user has had a chance" in frontend engineering. No file said which copy wins.

Fix: Added a "Canonical ownership and cross-references" section at the top of each of the four skills, with relative links to sibling skills, an explicit precedence rule for conflicts, and a portability note: if a sibling skill was not installed, the agent must not invent its contents or follow a dead link, and must state the gap. Aligned the target-size, duration, and validation wording to the owning skill.

Remaining risk: The summaries still exist. That is deliberate, because each skill must be usable alone, but every future edit to a duplicated rule must now check the owner first. A lint or review checklist item for duplicated numbers would help; see recommendations.

### Anti-AI-slop enforcement was a word list, not an audit (high)

Finding: The visual skill banned buzzwords, purple-blue gradients, glass cards, emoji icons, and stock composition, and gave a specificity test. That is good taste guidance but weak enforcement. An AI can replace "seamless" with "frictionless", keep an invented metric, keep a default font and stock layout, and pass the letter of the law. There was no requirement to source claims, no typography-slop or layout-slop sweep, no exception log, and no ban on manipulative design.

Fixes in `frontend-visual-design`:

- Added "Anti-slop audit procedure — enforcement, not taste": provenance ledger for every claim, metric, testimonial, logo, price, rating, image, and named customer (source, owner, date verified; no source means delete or rewrite); competitor swap test; decoration removal test; synonym sweep; typography slop sweep (default font untouched, oversized tight-tracked display type everywhere, tracked uppercase eyebrows, light gray body text); layout slop sweep; real-content screenshot test; exception log for every banned pattern kept.
- Added "Trust, dark patterns, and honest persuasion": no confirmshaming, disguised ads, fake urgency/scarcity, pre-checked consent or add-ons, drip pricing, hidden fees, forced continuity without reminder, or cancellation materially harder than signup; accept/decline and subscribe/cancel symmetry in prominence and step count; honest defaults; price, renewal, trial, data-use, and destructive consequences before commitment at the same visual weight as the offer.
- Added "Validation with people, not only gates": representative-user task testing including keyboard/zoom/screen-reader users for critical flows; task completion, errors, and comprehension as measures; A/B guardrails including harm metrics and a ban on winning by deception or exclusion; recording what was not tested.
- Strengthened imagery rules: AI-generated or stock imagery must never impersonate the actual product, customers, staff, results, or a claimed real place; label illustrative imagery where it could be mistaken for evidence.
- Softened two unsupported claims: sentence case no longer "reads faster" as a stated fact, and emoji are described accurately as announced by name by many screen readers rather than "breaking screen-reader flow".

### Color: OKLCH, gamut, APCA, and exemptions (high)

Finding: The visual skill correctly taught OKLCH ramps but did not warn that OKLCH lightness is not WCAG contrast, that high-chroma values can be out of sRGB/P3 gamut and get gamut-mapped to a different rendered color, or that APCA cannot support a WCAG claim. It also told designers to contrast-test "disabled-but-informative states" without noting the WCAG inactive-component exemption, which invites both over-claiming in audits and hiding needed information in disabled text. Placeholder contrast was stated as an absolute without the design-floor framing.

Fixes: Added OKLCH gamut and contrast warnings with an sRGB-first, wide-gamut-as-enhancement rule; added an APCA second-opinion-only rule in both visual design and accessibility; clarified incidental/logotype/inactive exemptions and the rule that needed information belongs in adjacent enabled text; reframed placeholder contrast as this pack's design floor; added that color-vision simulation is screening, not proof, and does not replace redundant encoding or testing with people.

### Headings and landmarks overstated as rules (medium)

Finding: Both visual design and frontend engineering stated one `h1` per page as if normative, and frontend engineering said `<section>` should be used "only with an accessible name". An AI would flag legitimate embedded content and misunderstand unnamed sections.

Fix: One primary `h1` is now stated as a clarity convention, not a WCAG rule, with embedded/syndicated exceptions; the non-negotiable parts are outline accuracy, no skipped levels for size, and visual rank matching structural rank. Unnamed `<section>` is now described correctly as generic grouping that assistive technology will not announce as a region.

### Accessibility levels blurred (high)

Finding: The accessibility skill listed flashing and interaction-motion together without levels, stated a 3:1 focus-indicator contrast without separating AA focus-visible/not-obscured from AAA focus appearance, stated reflow without the 256 CSS px height case or two-dimensional-layout exceptions, and stated target sizes without separating AA floor, AAA size, and Apple/Material guidance. The animation skill said "nothing flashing more than three times per second" without the threshold clause.

Fixes: Separated 2.3.1 Three Flashes or Below Threshold (A, with general/red flash thresholds) from 2.3.3 Animation from Interactions (AAA), while keeping reduced-motion honoring as a pack design rule and explicitly banning both misreporting it as an AA failure and ignoring it because it is AAA. Added 2.2.2 Pause, Stop, Hide (A) for auto-moving content over five seconds in parallel with other content, in both accessibility and animation skills. Separated focus criteria by level. Added reflow height case and exceptions with an alternative-path requirement. Rewrote target-size guidance with the standard each number belongs to. Added a top-level rule distinguishing conformance thresholds, platform guidelines, and product budgets, and banning blurred reporting.

### Performance metric computation errors and vague claims (high)

Finding: CLS was described with a vague "within input window" exclusion and no session-window definition, inviting the common AI error of summing all shifts. INP was "near-worst interaction" without the outlier rule. `scheduler.yield` was recommended "where available" without a fallback requirement, so generated code could call it unguarded and break in engines without it.

Fixes: CLS is now defined as the largest session window (shifts under one second apart, window capped at five seconds), with the 500ms discrete-input exclusion, scrolling explicitly not counting as that input, and a ban on exploiting the exclusion. INP now states roughly one highest-latency interaction is ignored per 50 interactions. `scheduler.yield` now requires feature detection with a fallback. Core Web Vitals thresholds themselves (LCP 2.5s, INP 200ms, CLS 0.1 at p75, segmented mobile/desktop) were checked and were already correct.

### Axe example could silently check almost nothing new (medium)

Finding: The Playwright/axe example used tags `wcag2a`, `wcag2aa`, `wcag22aa`, omitting the WCAG 2.1 tags, and did not warn that tag selection is cumulative or that some rules, including the WCAG 2.2 target-size rule in recent axe-core versions, have shipped disabled by default. An AI copying the snippet would claim WCAG 2.2 coverage it did not run.

Fix: Example now includes `wcag21a` and `wcag21aa`, and a new rule requires verifying the installed axe-core version's tags and default-enabled rules and recording version, tags, and disabled rules with the result. The exact default state of any rule is version-sensitive and must be checked against the installed version rather than trusted from this file.

### Animation and 3D gaps (high)

Findings and fixes in `animation-2d-3d-4d`:

- View transitions were mentioned only in frontend engineering. Added same-document and cross-document view-transition rules: feature-detect with instant fallback, unique names, reduced-motion handling, no delay to focus/title/actionability, and excluding sensitive or stale regions from snapshots.
- Scroll-driven animations lacked the failure mode that matters: unguarded, an unsupported browser can run the animation on the document timeline at load. Added `@supports` guarding and resting-state-outside-the-guard rules.
- Reduced motion was load-time only. Added live media-query change listening for JS/canvas/WebGL motion and immediate effect for in-product toggles, including stopping running loops.
- WebGPU detection was "feature-detect, do not assume" with no procedure. Added the ordered check: secure context, API present, adapter obtained (it can resolve to null), required features and limits on the adapter, device created, device-lost handling, with fallback at any step.
- Texture dimensions were vague folklore ("power-of-two where required"). Replaced with the actual rule split: WebGL1 restricts non-power-of-two textures to clamp-to-edge with no mipmaps; WebGL2 lifts those restrictions; block-compressed formats impose block-multiple dimensions.
- Physics determinism implied fixed timestep plus seeded randomness could be enough. Added that floating-point and solver differences across CPUs, GPUs, compilers, and engine versions can still diverge, and replays must be tested on the device matrix.
- 4D/time design lacked categorical-state and calendar rules. Added: never interpolate categories, identity, or status through invented intermediates; step between measured states with visible timestamps; timezone, day-boundary, daylight-saving, and irregular-sampling honesty.
- Flashing and pause/stop/hide rules corrected as described above.

Not fixed, by design: character performance (lip sync, facial rigs, mocap cleanup), game feel systems, XR/spatial interaction, and audio/haptic design depth. Those are separate disciplines; see recommendations.

### Frontend engineering gaps (medium)

Findings and fixes in `frontend-engineering`:

- Identity-scoped cache clearing was missing, a real privacy defect class. Added: clear or re-key server-state caches, persisted drafts, and in-memory stores on logout, account switch, or permission downgrade before rendering the next user's UI; sensitive values never in URL state, analytics, error reports, or logged cache keys.
- `localStorage` was stated as "~5MB". Replaced with quota varies by browser/origin/device, eviction under storage pressure, and never design against an assumed size.
- Pseudo-localization was missing from i18n. Added build-time accented/lengthened/bracketed pseudo-locale and RTL pseudo-locale testing, with much larger expansion for short labels than body copy.
- Trusted Types was missing from frontend security. Added named policies that sanitize or reject, CSP report-only rollout, same sanitizer where enforcement is unavailable, and the limits: it supplies no sanitizer and does not cover server-side injection.
- Motion durations and anti-slop summary now defer to their owning skills instead of stating a competing scale.

### Data visualization honesty (medium)

Finding: Visual design covered encoding choice and chartjunk but not uncertainty, provenance, or analytical manipulation. Added sample size, time range and timezone, aggregation method, missing-data gaps, error ranges, plain-language labeling of log/indexed/dual/truncated axes, no unmarked interpolation across gaps or definition changes, and a ban on sorting/binning/smoothing/time-window choices that reverse the conclusion the full data supports without showing sensitivity.

### Broken research paths (low, but exactly the kind of thing AI copies)

Finding: Visual design and animation cited `research/frontend-design-animation.md`, which is wrong relative to the skill folder; frontend engineering and accessibility correctly used `../../research/...`. Fixed both to `../../research/frontend-design-animation.md`. Note that even the corrected path only resolves inside this repository layout, not when a single skill folder is installed alone; the new ownership sections now tell the agent to state missing-sibling gaps instead of inventing contents, and the same discipline should apply to research links.

### README and AGENTS consistency (not edited)

What is consistent now:

- The skill table descriptions match the four skills' actual scope.
- The design law in both files matches the visual skill's anti-slop law in summary form.
- `AGENTS.md` now has an overlapping-skills chooser (look/read vs built/behaves vs usable/fast) that matches the ownership sections added in this review, and it explicitly states the pack has no dedicated mobile, desktop, embedded, game, machine-learning, or data-science skill and tells the agent to state the gap. That is the correct interim position.
- `README.md` honestly states the size trade-off against the Agent Skills recommendation of under 500 lines and about 5,000 tokens, and names splitting into references as the next improvement. Frontend engineering is 534 lines after this review; the other three are under 500 lines but well over 5,000 tokens by word count. The README claim remains true.

Remaining inconsistencies and risks for the parent to fix in those files:

1. `README.md` says for a new web product to add accessibility and web performance "before calling it done". That invites late accessibility. For a new interface, accessibility constraints (focus model, target sizes, contrast pairs, motion) change design decisions, so it should be loaded with visual design and frontend engineering, not appended at the end. `AGENTS.md` already says this better.
2. `AGENTS.md` routes motion to animation alone. Motion work also needs accessibility constraints (reduced motion, flashing, pause/stop/hide) and often visual design. The router should say so, as the README animated-site combination already does.
3. Neither file routes data visualization, checkout/payment forms, design-system governance, or content design explicitly. Those currently fall between visual design, frontend engineering, and security. A one-line routing note each would prevent an AI from loading only the visual skill for a dashboard full of regulated data.
4. The installer copies whole skill folders. If a user installs one frontend skill alone, the new sibling cross-links and the `../../research/...` links will not resolve. The installer or README should either warn about sibling dependencies, offer dependency-aware selection, or rewrite/strip those links for single-skill installs. The skills themselves now instruct the agent to state the gap rather than invent contents, which limits the damage but does not fix the links.
5. `README.md` license section says to name the license in each skill's frontmatter before publishing. None of the four reviewed skills has a license field. That is consistent with "not yet", but it is a publishing blocker the parent should track.
6. Frontmatter descriptions do not mention several now-explicit topics (dark patterns and provenance in visual design; view transitions in animation; Trusted Types and cache-identity in frontend engineering). Descriptions drive skill selection, so a parent pass should widen them without keyword stuffing.

## Is a separate mobile skill truly needed?

Yes, if native or cross-platform mobile apps are in scope. No, if the pack is honestly scoped to web software, provided that scope is stated wherever the pack is presented.

Reasoning: The current frontend skills are web skills. They mention cheap Android phones, touch targets, safe areas, and in-app browsers, but they do not cover the rules that decide native quality: platform navigation containers and back behavior (including Android predictive back and iOS edge-swipe), Dynamic Type and Android font scaling with semantic text styles instead of fixed sizes, VoiceOver versus TalkBack semantics and traversal, platform permission flows, share sheets and system pickers, offline-first sync and background limits, app lifecycle and state restoration, push notification discipline, store review constraints, signing and release trains, device fragmentation and OS version policy, and the consistent-intent/native-form rule for cross-platform work. An AI given only these web skills will produce a website in an app shell, with web navigation, fixed type sizes, and hover-era assumptions. `AGENTS.md` already states this gap correctly; that honesty is the minimum.

Recommendation: Add one `mobile-app-engineering` skill (iOS, Android, and cross-platform decision rules, platform accessibility, lifecycle, offline, permissions, release) and let visual design and animation keep owning look and motion across platforms, with platform target sizes and text scaling referenced from the mobile skill. Do not split it into separate iOS and Android skills at first; the senior judgment is mostly in knowing where platforms must differ and where they must not. If mobile is out of scope, say "web frontend" in the README title area and skill descriptions instead of implying all frontend.

## Is a separate product-design skill truly needed?

Yes, but name and scope it carefully, or it will duplicate visual design.

The visual skill now covers interface design, copy specificity, trust patterns, and a validation section. It does not cover product discovery and definition: problem framing, user research methods and their limits, jobs and task analysis, information architecture at product scale, service blueprints and cross-channel journeys, onboarding and activation design, pricing and packaging presentation, experiment design and interpretation, design critique and stakeholder decision records, and measuring whether a shipped design solved the problem. Those are senior product-design rules an AI currently has to invent, and invented research is a slop source just like invented metrics.

Recommendation: Add `product-design-and-ux-research` owning discovery, research ethics and method choice, information architecture, journey/service design, experiment guardrails, and outcome measurement. Keep visual design owning how interfaces look and read, and move the validation-with-people section's research-method depth into the new skill by cross-reference rather than duplicating it. If the pack's promise is only engineering execution, the alternative is to state that product definition is out of scope; but the user's request for "every type of skill" and beautiful simple design suggests product design is wanted.

## Remaining recommendations, in priority order

1. Split the longest skills into a short `SKILL.md` plus on-demand `references/` files, as the README already anticipates. Frontend engineering first (534 lines), then visual design and accessibility by token count. Keep ownership, hard rules, and checklists in `SKILL.md`; move framework notes, pattern catalogs, and budget tables to references. Re-test that an agent still finds the moved rules.
2. Add evaluation prompts and golden tasks for the frontend skills: a landing page brief with no real metrics, a dashboard with ugly data, a checkout form, an animated hero request, a 3D product viewer, and a time-series playback. Score outputs against the review gates. Skills this large need regression tests for behavior, not only proofreading.
3. Add small mechanical guards a project can run: banned-copy grep with an allowlist, contrast-pair token tests, target-size and focus-visible checks in component tests, and a duplicated-numbers check across the four skills. Enforcement that lives only in prose decays.
4. Add a design-token and handoff reference: token naming and layering, semantic foreground/background pairs, theme and density variants, design QA against implementation, and versioning/deprecation of components. The visual skill states principles; a worked token file would stop AI improvisation.
5. Decide the mobile and product-design questions above, and either add those skills or narrow the pack's stated scope in README and descriptions.
6. Consider reference-level coverage, not new skills, for email HTML, print/PDF, and data visualization depth. Consider separate skills only if game development, XR, or character animation are truly in scope; the animation skill should not be stretched to cover them by implication.
7. Add jurisdiction awareness to accessibility guidance without giving legal advice: WCAG is the technical standard, but legal duties reference specific versions and standards by jurisdiction and sector, so reports should name the applicable requirement and date rather than claiming generic compliance.
8. Verify version-sensitive claims that this review did not re-verify: framework notes (React, Vue, Svelte, Angular), the CSS Snapshot 2026 and React rules URLs in frontend engineering sources, Baseline status of popover/dialog/scroll-driven animations/view transitions at ship time, and axe-core rule defaults for the version a project installs. Each such claim should carry a check date in the research notes.
9. Widen the four frontmatter descriptions to match the added scope, and add license fields once a license is chosen.
10. Make the installer dependency-aware for sibling cross-links, or document single-skill install limits in the README.

## Sources checked for new or corrected factual claims

Primary and near-primary sources were preferred. Where only secondary summaries were reachable through search, the claim added to a skill was kept generic and version-checkable rather than tied to a specific version number, and the secondary source is labeled as such.

- WCAG 2.2 success criteria, levels, and new criteria list, including 2.3.1 flashing thresholds and 2.4.11/2.4.13/2.5.7/2.5.8: https://www.w3.org/TR/wcag/
- WCAG Understanding for Three Flashes or Below Threshold, including general/red flash threshold definitions: https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html
- Core Web Vitals thresholds and p75 assessment: https://web.dev/articles/defining-core-web-vitals-thresholds
- CLS session windows, 500ms input exclusion, and INP outlier handling were corroborated through search summaries of web.dev material; the skill text states the mechanism without version-specific claims. Secondary example: https://createchz.com/websites/core-web-vitals-explained/
- View Transition API behavior, duplicate-name skipping, and feature-detection pattern: https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/ready
- WebGPU adapter features, secure-context requirement, and adapter-null handling: https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/features
- `scheduler.yield` long-task guidance and fallback requirement: https://developer.chrome.com/docs/modern-web-guidance/guides/performance/break-up-long-tasks
- Trusted Types policies, CSP enforcement, and rollout: https://developer.chrome.com/docs/modern-web-guidance/guides/security/trusted-types
- Target-size standards split (WCAG AA 24, AAA/Apple 44, Material/Android 48) corroborated through search; secondary summary: https://lucky.graphics/learn/touch-target-size-wcag-apple-material-guide-2026/
- APCA not being a WCAG conformance basis corroborated through search; secondary summary: https://lucky.graphics/learn/apca-vs-wcag-contrast-ratio-guide-2026/
- OKLCH gamut mapping and sRGB-first fallback corroborated through search; secondary summary: https://www.dean.engineer/posts/designing-beyond-srgb/
- WebGL1 versus WebGL2 non-power-of-two texture restrictions corroborated through search; secondary summary: https://anypictoanypic.com/en/guides/power-of-two-textures/
- axe-core tags and disabled-by-default rule risk corroborated through search of axe-core documentation summaries; the skill now requires checking the installed version instead of asserting a permanent default. Secondary summary: https://stage.testmuinternal.ai/blog/axe-core/
- Dark-pattern families and symmetry expectations corroborated through search summaries of FTC and EU material; the skill states design rules without legal claims. Secondary summary: https://scanner.bdemerson.com/privacy-services/ftc-dark-patterns/
- Pseudo-localization method and short-string expansion corroborated through search summaries of W3C internationalization guidance. Secondary summary: https://aemeds.in/blogs/pseudo-localization-i18n-testing
- Native mobile platform differences (navigation, Dynamic Type/font scaling, VoiceOver/TalkBack, safe areas, consistent intent with native form) corroborated through search summaries of Apple HIG and Material guidance. Secondary summary: https://ui.ayushjaipuriyar.com/reference/mobile-platform-handbook/

## Files changed and word counts

Only the four skill files were edited, plus this review file created. `README.md` and `AGENTS.md` were not edited.

| File | Words before | Words after | Change |
|---|---:|---:|---:|
| `skills/frontend-visual-design/SKILL.md` | 4,427 | 5,850 | +1,423 |
| `skills/animation-2d-3d-4d/SKILL.md` | 4,833 | 5,549 | +716 |
| `skills/frontend-engineering/SKILL.md` | 7,592 | 8,027 | +435 |
| `skills/accessibility-and-web-performance/SKILL.md` | 4,693 | 5,315 | +622 |
| `research/review-frontend.md` | new | 3,853 | new |

Word counts are `wc -w` on the file contents. Before counts were taken at the start of this review; after counts after all fixes in this review. Parallel work by other agents may change these files again after this review.
