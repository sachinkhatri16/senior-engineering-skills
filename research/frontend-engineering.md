# Frontend Engineering — Research Notes

Date: 2026-12-26
Scope: sources used to synthesize `skills/frontend-engineering/SKILL.md` and `skills/accessibility-and-web-performance/SKILL.md`. Synthesis only; no copyrighted text copied. URLs below were opened or returned by search on 2026-12-26 and verified to resolve to the named source at that time. Living standards and framework docs change; re-verify before citing versions in production decisions.

## Method

1. Searched for authoritative sources first: WHATWG, W3C (WCAG, ARIA APG, CSS), TC39, TypeScript, web.dev, OWASP, and official framework docs (React, Vue, Svelte, Angular).
2. Opened primary pages to verify content and thresholds rather than relying on search snippets: WHATWG semantics, WCAG 2.2 Recommendation, web.dev Web Vitals, OWASP CSP Cheat Sheet, ARIA APG home, TC39 ECMA-262 draft, TypeScript TSConfig reference, CSS Snapshot 2026.
3. Cross-checked secondary/book/GitHub sources for practice patterns: Inclusive Components (component accessibility patterns), High Performance Browser Networking (network fundamentals), axe-core (automated a11y testing scope), Playwright visual/a11y testing practice.
4. Converted findings into normative rules, decision tables, anti-patterns, and checklists. Where sources conflict with older habits (e.g., FID replaced by INP, WCAG 2.2 additions, strict CSP over allowlists), the newer authoritative guidance wins.
5. Deliberately excluded: blog listicles as authority, framework marketing claims, accessibility overlay vendor claims, and performance tips without measurement context.

## Primary sources

### WHATWG HTML Living Standard
- URL: https://html.spec.whatwg.org/dev/semantics.html
- Also: https://html.spec.whatwg.org/multipage/form-control-infrastructure.html
- Used for: semantic elements, document structure, lang/title requirements, form control infrastructure, native interactive elements, metadata.
- Key takeaways: HTML is a living standard, not frozen "HTML5"; authors encouraged to set `lang`; title must identify document out of context; native form controls carry validation, association, and submission behavior that custom widgets must re-implement.
- Skill impact: semantic-HTML-first rules, forms section, landmarks/headings, native dialog/details preference.

### W3C Web Content Accessibility Guidelines (WCAG) 2.2
- URL: https://www.w3.org/TR/2023/REC-WCAG22-20231005/
- Used for: POUR principles, success criteria levels, new 2.2 criteria.
- Verified facts: WCAG 2.2 extends 2.1, backwards compatible, W3C advises using 2.2; four principles (perceivable, operable, understandable, robust), 13 guidelines, testable success criteria at A/AA/AAA; 4.1.1 Parsing removed as obsolete; new criteria include 2.4.11 Focus Not Obscured (Minimum, AA), 2.5.7 Dragging Movements (AA), 2.5.8 Target Size Minimum (AA), 3.2.6 Consistent Help (A), 3.3.7 Redundant Entry (A), 3.3.8 Accessible Authentication Minimum (AA).
- Skill impact: AA floor, focus-not-obscured/sticky UI rule, target size, drag alternatives, redundant entry, accessible auth, severity triage. AAA treated as design target for focus appearance/target size, not blanket conformance claim.

### W3C ARIA Authoring Practices Guide (APG)
- URL: https://www.w3.org/WAI/ARIA/apg/
- Used for: widget patterns, keyboard contracts, accessible names/descriptions, landmarks guidance.
- Key takeaways: APG describes how to apply ARIA semantics to common patterns with functional examples; pattern choice determines keyboard model and required states; native HTML preferred, no ARIA better than bad ARIA (consistent across APG/WAI guidance).
- Skill impact: widget pattern discipline, menu-vs-navigation distinction, combobox caution, roving tabindex, dialog/tabs/accordion contracts.

### W3C CSS Snapshot 2026
- URL: https://www.w3.org/TR/2026/NOTE-css-2026-20260326/
- Used for: CSS modular specification landscape (cascade, flexbox, grid, containment, color, writing modes, media queries).
- Key takeaways: CSS is modular; snapshot classifies modules by stability, not browser adoption; cascade layers in Cascade 5, grid/subgrid, containment as basis for container queries, writing modes for RTL/vertical text.
- Skill impact: cascade layers, logical properties, container queries, feature-support checks separate from spec stability, Baseline/support policy.

### TC39 ECMA-262 (ECMAScript)
- URL: https://tc39.es/ecma262/
- Used for: language definition authority, edition cadence, Intl (ECMA-402) relationship.
- Verified facts: draft at time of research was ECMAScript 2027 (18th edition); ECMA-262 defines core language, host environments add DOM/network APIs; Intl defined by ECMA-402.
- Skill impact: verify language features against target/support policy, use Intl for i18n formatting, do not assume draft features are shippable.

### TypeScript TSConfig Reference
- URL: https://www.typescriptlang.org/tsconfig
- Used for: strict family, exactOptionalPropertyTypes, noUncheckedIndexedAccess, noImplicitOverride, verbatimModuleSyntax context.
- Verified facts: `exactOptionalPropertyTypes` distinguishes absent vs explicitly undefined; `noUncheckedIndexedAccess` adds undefined to undeclared index access; strict members include noImplicitAny, strictNullChecks, etc.
- Skill impact: baseline tsconfig, parse-don't-cast, any/assertion discipline, incremental adoption.

### web.dev Web Vitals
- URL: https://web.dev/articles/vitals
- Used for: Core Web Vitals definitions and thresholds, field vs lab measurement.
- Verified facts (page last updated 2024-10-31, checked 2026-12-26): LCP good within 2.5s, INP 200ms or less, CLS 0.1 or less, assessed at 75th percentile segmented mobile/desktop; LCP/INP/CLS all stable; CrUX field data lacks per-pageview diagnostic detail so own RUM recommended; lab tools (Lighthouse/DevTools) for diagnosis, TBT as lab proxy for INP; stable metrics change at most once per year with changelog notice.
- Skill impact: budgets, p75 field truth, RUM attribution, lab/field combined workflow, INP interaction testing.

### OWASP Content Security Policy Cheat Sheet
- URL: https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
- Used for: CSP as defense in depth, strict CSP, delivery methods, directives.
- Verified facts: CSP restricts inline/remote scripts, eval, form actions, objects, framing (frame-ancestors supersedes X-Frame-Options); header preferred over meta (meta lacks frame-ancestors/sandbox/reporting); strict nonce/hash + strict-dynamic preferred over allowlists; CSP does not replace XSS encoding/sanitization; report-only for rollout; nonce middleware that stamps every script tag is dangerous.
- Skill impact: frontend security section, raw HTML sanitization, headers, third-party governance.

### React documentation (Rules of React)
- URL: https://react.dev/reference/rules.md
- Used for: purity, immutable props/state, hooks rules, memo as optimization not guarantee.
- Key takeaways: components/hooks must be pure and idempotent, side effects outside render, props/state immutable snapshots, Strict Mode + hooks lint recommended, memoization is performance optimization only.
- Skill impact: render purity, derived state, effect discipline, memo-after-profiling.

### Vue documentation (State Management)
- URL: https://vuejs.org/guide/scaling-up/state-management.html
- Used for: shared state extraction, store action centralization, Pinia threshold, SSR singleton hazard.
- Key takeaways: extract shared state to singleton/store with intention-named actions; arbitrary global mutation harms maintainability; SSR singleton shared across requests is a hazard; larger apps need conventions/devtools integration (Pinia).
- Skill impact: state classification, SSR per-request state rule, global state threshold.

### Svelte documentation (Runes)
- URL: https://svelte.dev/docs/svelte/what-are-runes
- Also: https://svelte.dev/docs/svelte/v5-migration-guide
- Used for: Svelte 5 reactivity model ($state, $derived, $effect, $props).
- Key takeaways: runes are compiler keywords, not imported functions; derived for computation, effect for side effects; legacy mode coexists during migration.
- Skill impact: framework notes, derived-over-effect rule generalized across frameworks.

### Angular documentation
- URL: https://angular.dev/guide/templates/binding
- Used for: signal-based template updates, binding model. Style guide/performance pages referenced via search results (angular.dev) for standalone/signals/OnPush direction; version-specific defaults must be re-verified against installed Angular version before use.
- Skill impact: Angular notes kept version-cautious, signals/computed, services for logic, lazy routes/defer.

## Books, projects, and practice sources

### Inclusive Components — Heydon Pickering
- URL: https://www.smashingmagazine.com/printed-books/inclusive-components/
- Used for: pattern-level accessibility thinking (toggle buttons, menus, tooltips/toggletips, tabs, collapsible sections, sliders, notifications, data tables, modal dialogs, cards).
- Skill impact: component contracts include keyboard/announcement behavior; cards/tables/dialogs treated as accessibility patterns, not just visuals. No book text reproduced.

### High Performance Browser Networking — Ilya Grigorik
- ISBN: 9781449344764 (O'Reilly, 2013; online text at hpbn.co referenced in search results)
- Used for: latency vs bandwidth, TCP/TLS/HTTP fundamentals, mobile network constraints.
- Caveat: 2013 fundamentals on latency/round trips endure; HTTP/2/3, TLS versions, and browser behavior details must be checked against current sources. Skill cites book for fundamentals and web.dev/MDN-class sources for current metrics.
- Skill impact: network section, redirect/TTFB/hints discipline, latency-first reasoning.

### axe-core — Deque Labs (GitHub)
- URL: https://github.com/dequelabs/axe-core
- Used for: automated accessibility testing scope (WCAG 2.0/2.1/2.2 A/AA/AAA rules plus best practices), zero-false-positive design goal, incomplete results needing manual review.
- Skill impact: automation as floor, state-specific axe tests in CI, manual keyboard/SR layers required, no conformance claim from axe pass.

### Playwright visual/accessibility testing practice
- Sources: Playwright screenshot comparison and axe integration patterns found via search; official Playwright docs should be consulted for current API before implementation.
- Used for: deterministic visual regression (pinned viewport/fonts/clock, animations disabled, masking dynamic regions, tolerance discipline, baseline review), ARIA snapshots, role-based locators.
- Skill impact: visual regression scope/determinism rules, test query priority.

### Browser rendering / critical rendering path
- Sources: MDN critical rendering path material and web.dev rendering guidance found via search.
- Used for: DOM/CSSOM/render tree/layout/paint/composite model, render-blocking CSS, parser-blocking scripts, layout vs paint vs composite cost, main thread vs compositor.
- Skill impact: performance model section, animation property choice, layout thrash, content-visibility/containment caution.

## Synthesis decisions and tradeoffs

- **WCAG 2.2 AA floor, selective AAA:** Full AAA is not achievable for all content types (W3C itself notes even AAA does not meet every need). Skills require AA and adopt AAA criteria that are cheap and high-value (focus appearance, larger targets, enhanced contrast where palette allows).
- **Core Web Vitals as budget, not ranking promise:** Thresholds are user-experience targets at p75. Skills forbid claiming SEO/conversion guarantees from scores.
- **Framework-agnostic core, framework notes quarantined:** State ownership, semantics, forms, and testing rules transfer across React/Vue/Svelte/Angular/vanilla. Version-sensitive APIs are flagged "verify installed version" to avoid stale skill rot.
- **SSR/SSG/CSR per route:** No universal winner. Decision table forces explicit tradeoffs (freshness, personalization, SEO, hydration cost, cacheability, server state isolation).
- **State classification over library choice:** Server/URL/form/UI/session/persistent/derived taxonomy prevents the common failure of putting server cache into a global client store.
- **Strict TypeScript with incremental adoption:** Baseline is strict for new code; legacy adoption is flag-by-flag to avoid blanket suppressions that destroy the signal.
- **No AI-slop design rule:** Included as an engineering quality gate because generic generated UI (gradient heroes, glass cards, emoji icons, invented copy) correlates with missing content strategy, weak hierarchy, and contrast/focus failures. Palette and layout must trace to brand/content/task.

## Gaps and re-verification list

- Framework version specifics (React Compiler adoption, Angular zoneless/OnPush defaults, Vue/Svelte minor features) change quickly; skills intentionally avoid pinning minor-version behavior. Re-verify against installed versions in any real project.
- Browser support for newer platform features (popover, view transitions, scroll-driven animations, speculation rules, scheduler.yield) varies; skills require Baseline/support-policy checks and fallbacks rather than asserting universal support.
- Legal accessibility requirements vary by jurisdiction/sector (ADA, Section 508, EN 301 549, European Accessibility Act, etc.) and may reference WCAG 2.1 AA rather than 2.2. Skills target 2.2 AA as engineering floor; legal conformance needs jurisdiction-specific advice.
- Performance budgets given are starting points, not universal constants; they must be tuned by market, device mix, and product type with field data.
- Screen reader/browser combination behavior has known inconsistencies; APG patterns still need testing in target AT combos. No skill can substitute for that testing.
- Research was web-based synthesis of authoritative docs/books/projects; no paywalled papers were reproduced, and book content was used at pattern level only.
