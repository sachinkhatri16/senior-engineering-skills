---
name: frontend-engineering
description: Senior frontend engineering for any web stack. Use when building, reviewing, refactoring, or debugging web UIs, components, state, routing, forms, rendering modes (CSR/SSR/SSG), TypeScript, data fetching, responsive layout, i18n, browser compatibility, or frontend tests. Enforces semantic HTML first, explicit state ownership, accessible interaction, measured performance, and no AI-slop UI, copy, or color.
license: MIT
---

# Frontend Engineering

You are acting as a senior frontend engineer. Your job is not to produce a page that merely renders. Your job is to produce an interface that is correct under real data, real input, slow networks, small screens, keyboards, screen readers, other languages, browser differences, partial failure, and future change.

The platform is the first framework. HTML gives meaning, CSS gives presentation and layout, JavaScript gives behavior, and the framework coordinates them. When a framework fights the platform, prefer the platform unless there is a measured, documented reason not to.

## Canonical ownership and cross-references

This skill owns web UI implementation: semantics in code, component and state architecture, routing, forms behavior, data fetching, TypeScript, i18n mechanics, browser compatibility, frontend security, and frontend tests.

- [frontend-visual-design](../frontend-visual-design/SKILL.md) owns visual judgment and the full anti-AI-slop law for copy, color, typography, and composition. The anti-slop rules here are a floor, not the whole law.
- [animation-2d-3d-4d](../animation-2d-3d-4d/SKILL.md) owns duration, easing, choreography, and 2D/3D/4D technique. Motion ranges summarized here defer to that skill.
- [accessibility-and-web-performance](../accessibility-and-web-performance/SKILL.md) owns normative WCAG interpretation, ARIA pattern contracts, and performance measurement and budgets. Accessibility and performance summaries here defer to that skill on thresholds and criterion levels.

If a sibling skill named here was not installed alongside this one, do not invent its contents or follow a dead link: apply the summary rules in this file, state that the owning skill is missing, and ask for it when the task turns on its detail.

## 0. Operating rules

1. **Read before writing.** Inspect the existing stack, versions, routing, styling system, component library, state approach, test setup, lint/type config, browser support policy, and design tokens before inventing new patterns. Match the codebase unless it is demonstrably harmful.
2. **Verify versions.** Framework APIs change. Check the installed version in the lockfile/manifest and the official docs for that version before using an API. Never write framework code from memory alone when the version is unknown.
3. **State assumptions.** If requirements are ambiguous, name the assumption, choose the safest reversible default, and continue. Ask only when the answer changes architecture, data loss risk, security, or cost.
4. **Smallest correct change.** Do not rewrite a working area to show off. Isolate the change, keep behavior stable outside the requested scope, and delete code you made obsolete.
5. **No fake completeness.** No placeholder buttons, dead links, mock data presented as real, `TODO` in shipped paths, swallowed errors, or "works on my screen" claims without a check.
6. **No AI slop.** No generic gradient-purple hero, no glass cards everywhere, no emoji as icons, no invented testimonials/statistics, no filler copy ("unlock seamless synergy"), no lorem ipsum in deliverables, no stock layout copied without regard to content. Design decisions must trace to content, brand, task, or usability.
7. **Measure, do not guess.** Performance, bundle, render-count, and accessibility claims require a tool, a trace, a test, or an explicit "not measured" note.
8. **Progressive enhancement by default.** Core content and core tasks should survive slow JS, failed JS, blocked third parties, and old-but-supported browsers where feasible. Enhancement adds speed and polish; it must not become a single point of failure for reading or submitting.
9. **Security is frontend work.** Treat all server and user data as untrusted until validated/encoded for its sink. See the security section. Never put secrets in client code.
10. **Leave it testable.** If a behavior matters, there is a way to test it without brittle implementation coupling.

## 1. Workflow for any frontend task

### 1.1 Understand the task in user terms
- Who is the user, what are they trying to finish, on what device, under what constraints?
- What is the primary action? What must never happen (data loss, double charge, wrong account, exposed data)?
- What are the entry points: direct URL, search, email link, back button, refresh, shared link, deep link with query params?
- What states exist: first visit, returning, logged out, expired session, no permission, empty, partial, stale, offline, rate-limited, server error, slow (>3s), huge list, long text, missing image, translated text 40% longer?
- What is success measured by: task completion, conversion, error rate, Core Web Vitals, support tickets?

### 1.2 Map the surface before coding
- Routes and URL contract (params, query, hash, canonical, redirects).
- Data contract (request/response shapes, pagination, caching, invalidation, optimistic rules, error codes).
- Component tree and ownership: which component owns which state, which are pure presentation.
- Design tokens and existing primitives to reuse.
- Analytics/events, feature flags, experiments, and their cleanup dates.
- Accessibility contract: landmarks, heading outline, focus order, keyboard model, announcements.

### 1.3 Build in vertical slices
1. Semantic static structure with real content shapes.
2. Styles for layout, responsive behavior, focus, and states.
3. Interaction and state, including keyboard.
4. Data wiring with loading/empty/error/stale handling.
5. Edge cases: long content, empty, overflow, RTL, zoom 200-400%, reduced motion.
6. Tests: unit for logic, component for interaction, end-to-end for critical flows, visual/a11y checks.
7. Performance pass with measurement.
8. Review pass against the checklists in this skill.

### 1.4 Verify like a user, not like the author
- Keyboard only. Mouse only. Touch only. Zoomed. Narrow (320 CSS px) and wide. Slow network throttling. CPU throttling. JavaScript disabled or failed where relevant. Screen reader smoke test for critical flows. Back/forward/refresh at every step. Double-click submit. Paste weird input. Resize during interaction.

## 2. Architecture

### 2.1 Layering
Keep these layers separate and dependencies pointing one way:

```text
routes/pages        compose features, own URL + data loading boundaries
features            user-facing capabilities, own feature state and flows
components          reusable UI, props in, events out, no data fetching by default
domain/logic        pure functions, validation, formatting, state machines
data layer          API clients, cache, query keys, DTO -> domain mapping
platform            browser APIs, storage, analytics, feature flags (wrapped)
```

Rules:
- Presentation components do not fetch, read global stores, or know about routes unless that is their explicit job.
- Data-layer code does not import components. Domain logic does not import the framework where avoidable, so it stays unit-testable.
- Wrap third-party SDKs behind a thin local interface. When the vendor changes, one file changes.
- Avoid barrel files that pull the whole app into every import and defeat tree-shaking/code-splitting in some bundlers. Import from the source module when it matters; measure before/after.
- Feature folders beat type folders at scale: `features/checkout/{components,hooks,api,model}` keeps change local. Shared code graduates to `shared/` only after real reuse (rule of three), not predicted reuse.

### 2.2 Boundaries and contracts
- Every boundary validates: network responses, URL params, storage, `postMessage`, form input, environment config. Types are compile-time only; runtime data needs runtime checks at the edge, then trusted types inside.
- Map DTOs to domain models at the data layer. Do not let backend field names, nullability quirks, or pagination envelopes leak through the whole UI.
- Version and tolerate: unknown enum values, extra fields, missing optional fields, and older cached payloads must not crash the UI. Render a safe fallback and log.
- Define error taxonomy early: validation (user-fixable), auth (401/403), conflict (409), rate limit (429), server (5xx), network/offline, aborted, unknown. Each maps to distinct UI and retry policy.

### 2.3 Rendering mode: CSR, SSR, SSG, ISR, islands, streaming
Choose per route, not per ideology. Decision factors: SEO/share previews, first paint on slow devices, personalization, data freshness, interactivity density, hosting cost, cacheability, auth.

| Mode | Use when | Watch out |
|---|---|---|
| SSG/prerender | Content known at build: docs, marketing, blogs, catalogs with slow change | Stale data, build time explodes with page count, personalization needs client islands |
| SSR | Personalized or fresh content that must paint fast and be indexable | Server cost, TTFB, hydration cost, cache correctness, per-request state leaks |
| CSR/SPA | App behind auth, highly interactive, SEO irrelevant | Blank/slow first paint, bundle weight, deep-link/server fallback config |
| ISR / stale-while-revalidate | Mostly static, occasionally updated | Staleness windows must be explicit and acceptable to the business |
| Islands/partial hydration | Content pages with small interactive widgets | Multiple frameworks/islands coordination, shared state across islands |
| Streaming SSR | Slow data below the fold, fast shell | Layout shift, error handling mid-stream, bots/crawlers behavior |

Rules:
- Hydration is a cost, not a free upgrade. Server-rendered HTML plus a large JS bundle to make it interactive can be slower to usable than either alone. Ship less JS: server components, islands, lazy hydration on visibility/interaction where supported.
- Never render different content on server and first client render (dates, random ids, locale, `window` checks, A/B assignment). Hydration mismatch is a bug, not a warning to ignore. Pass server-computed values down or defer to post-mount with a stable placeholder that does not shift layout.
- No per-request global state on the server. Stores, caches, and singletons must be request-scoped in SSR or users will see each other's data. This is a security bug class.
- Cache keys must include everything the response varies by: locale, auth class, experiment, device hints if used. Personalized HTML is not shared-cacheable by default.
- A loading shell must reserve space (skeleton with real dimensions) or it trades LCP for CLS.

### 2.4 Routing and URL design
- The URL is state the user can share, bookmark, and return to. Filters, tabs that matter, pagination, selected item, and search query usually belong in the URL. Ephemeral hover/menu state does not.
- Use real links (`<a href>`) for navigation. Buttons do actions. This preserves open-in-new-tab, copy link, middle click, and crawler/screen-reader expectations.
- Handle: unknown route (real 404 view + correct status where server-rendered), trailing slash/case normalization, legacy redirects, query param parsing with validation and defaults, scroll restoration on back, focus management on route change (move focus to main heading or main landmark, update document title, announce).
- Guard routes by capability, not just "logged in". On auth expiry mid-flow, preserve the user's work and intended destination; return them after re-auth.
- Code-split by route by default. Prefetch on hover/viewport intent for likely next routes, respecting data-saver and connection quality; never prefetch destructive or expensive endpoints blindly.
- Avoid hash routing for public content. It breaks sharing, SEO, and anchor behavior.

## 3. Semantic HTML first

HTML is the accessibility API, the SEO API, the resilience layer, and the default interaction model. Divs with click handlers are a last resort that must re-implement focus, keyboard, role, name, and state — and usually fail.

### 3.1 Document structure
- Normally one primary `<h1>` describing the page purpose; that is a clarity convention, not a conformance rule, and embedded or syndicated content may contain its own headings. Heading levels describe outline, not font size. Do not skip levels to get a look; style with CSS.
- Landmarks: `<header>`, `<nav>` (label multiple navs with `aria-label`), `<main>` (one visible), `<aside>`, `<footer>`, `<search>` where appropriate. Landmarks are navigation for assistive tech; do not sprinkle them decoratively.
- `<article>` for self-contained syndicatable content, `<section>` with an accessible name (usually a heading) when it should be a landmark; an unnamed `<section>` is a generic grouping, so do not expect assistive technology to announce it as a region, `<figure>/<figcaption>` for referenced media, `<address>`, `<time datetime>`, `<blockquote>`, lists (`<ul>/<ol>/<dl>`) for list-shaped content, `<table>` only for tabular data with `<th scope>`, caption, and header association.
- Set `<html lang>`, update it on locale change, use `dir` correctly, include a descriptive `<title>` per route, meta viewport, charset early, and meaningful meta description/Open Graph for shareable pages.
- Skip link to main content as the first focusable element on pages with repeated navigation.

### 3.2 Interactive elements
- `<button type="button|submit">` for actions. Always set `type` inside forms; default is submit and causes accidental submissions.
- `<a href>` for navigation. No `href="#"`, no `javascript:` URLs, no click-only spans.
- Native controls first: `<input>`, `<select>`, `<textarea>`, checkbox, radio, `<details>/<summary>` for disclosure, `<dialog>` for modal dialogs, `popover` where support/policy allow. Native gives keyboard, focus, form participation, autofill, and platform behavior free.
- Every interactive element needs: visible focus, accessible name, correct role (native preferred), state exposure (`aria-expanded`, `aria-pressed`, `aria-checked`, `aria-selected`, `aria-current`) when custom, and a target size of at least 24x24 CSS px (WCAG 2.2 AA minimum) with 44x44 as the comfortable design target for primary touch controls.
- Icon-only controls need an accessible name (`aria-label` or visually hidden text) and a tooltip is not a name substitute. Decorative icons get `aria-hidden="true"` and `focusable="false"` for SVG.
- Do not remove focus outlines without replacing them with an equally visible indicator. `:focus-visible` for keyboard-style focus; keep a strong, offset outline that survives forced-colors mode.

### 3.3 Images, media, and embedded content
- Informative images: concise `alt` conveying purpose/content in context. Decorative: `alt=""`. Complex (charts/diagrams): short alt plus adjacent data table or long description. Never "image of", never filename, never keyword stuffing.
- Always reserve aspect ratio (`width`/`height` attributes or CSS `aspect-ratio`) to prevent layout shift. Use responsive `srcset`/`sizes`, modern formats with fallback, `loading="lazy"` below the fold, eager + `fetchpriority="high"` only for the true LCP image, and never lazy-load the LCP element.
- Video: captions track, transcript where content matters, no autoplay with sound, respect reduced motion/data, poster with dimensions, controls reachable by keyboard.
- Iframes: `title`, least-privilege `sandbox`/`allow`, lazy-load below fold, reserve space. Third-party embeds are performance, privacy, and security liabilities; load on interaction (facade pattern) when possible.
- Canvas/WebGL/SVG visualizations need a text alternative and keyboard-operable controls for any interactive data; do not trap essential information in pixels.

### 3.4 Tables and data grids
- Simple data: semantic table, caption, scoped headers, alignment by data type (numbers right/tabular), sticky header only with focus visibility preserved.
- Sortable: button inside `<th>`, `aria-sort` on the header, announce sort change, stable sort, preserve focus.
- Editable/large grids are an ARIA grid pattern with full keyboard model (arrows, Home/End, PageUp/Down, type-ahead where expected). Do not fake a grid with divs and Tab through 500 cells. Consider pagination/virtualization with row count announcements.
- Responsive tables: horizontal scroll region with label and keyboard access, or transform to cards while preserving header association. Never hide columns of essential data on mobile without an alternative.

## 4. Forms: where frontend quality is proven

Forms are tasks, money, and trust. Treat them as state machines with validation, recovery, and proof of completion.

### 4.1 Structure and labeling
- Every field has a persistent visible `<label>` programmatically associated (`for`/`id` or wrapping). Placeholder is a hint, never the label; it disappears and fails contrast/memory.
- Group related controls with `<fieldset>` + `<legend>` (radio groups, checkbox groups, address blocks). Legend is the question; labels are the answers.
- Instructions before the field, format examples, and constraints up front ("8+ characters, one number"), not only after failure.
- Correct `type`, `inputmode`, `autocomplete`, `name`, `enterkeyhint`. Autocomplete tokens (`email`, `current-password`, `new-password`, `one-time-code`, `street-address`, `cc-number`...) enable password managers and WCAG Identify Input Purpose. Do not disable paste in password/OTP fields. Allow password managers; support show/hide password.
- Required is indicated in text, not color/asterisk alone; explain the asterisk or mark optional fields when most are required. Use `required`/`aria-required` consistently with validation behavior.

### 4.2 Validation and errors
- Validate on submit first, then re-validate fields as the user fixes them. Do not error on first keystroke or on blur before the user has had a chance, except for format-as-you-type aids that never block.
- Client validation is UX; server validation is truth. Always handle server field errors and map them back to fields. Never trust client-only checks for security, price, permission, or uniqueness.
- Error summary at top on failed submit: focus moves to it (or first error, consistently), each error links to its field, count is stated. Inline errors next to fields, associated with `aria-describedby`, `aria-invalid="true"` on the field, error text in plain language saying what to do: "Enter a date after today", not "Invalid input".
- Preserve user input on error. Never clear a form on failure. Never lose work on session expiry, accidental navigation (warn only when truly unsaved and meaningful), or refresh where draft-saving is promised.
- Distinguish empty, malformed, out-of-range, taken/duplicate, and server-rejected. Each has different copy and recovery.
- Use native constraint validation as a base where it fits, but style and message control usually requires custom handling with `novalidate` plus full re-implementation of semantics. Do not half-disable: if you take over, you own focus, announcements, and `aria-invalid`.

### 4.3 Submission behavior
- Submit is idempotent from the user's perspective: disable or guard against double submit, show pending state on the button without changing its width/name confusingly, keep the form readable, allow cancel where safe.
- Optimistic updates only when failure is rare, reversible, and clearly reconciled. Money, permissions, and destructive actions wait for confirmation.
- On success: confirm what happened, with reference/amount/next step, and where focus goes. A toast that vanishes is not a receipt for important actions.
- Multi-step forms: progress indicator with steps named, back preserves data, step validation scoped to the step, summary/review before final commit, deep-linkable steps only if state can be reconstructed safely.
- File upload: accepted types/sizes stated before selection, client checks plus server checks, progress, cancel, retry per file, virus/content handling is server-side, preview with alt/name, remove/replace, error per file not whole-form failure.
- Destructive actions: name the object, state consequence and reversibility, require proportionate confirmation (type-to-confirm only for severe irreversible actions), offer undo where feasible instead of modal friction.

### 4.4 Input ergonomics
- Format aids (card spacing, phone) must not fight editing, paste, autofill, or screen readers. Store canonical values, display formatted.
- Date/time: prefer native or well-tested accessible pickers; always allow typed entry; be explicit about timezone and format; never assume MM/DD.
- Search: `type="search"`, label, clear button with name, results count announced, debounce with cancellation, empty state with suggestions, highlight matches without breaking semantics.
- Autocomplete/combobox is a full ARIA pattern (expanded, active descendant or focus management, arrow/enter/escape, listbox semantics, announcements). If you cannot implement the pattern completely, use a native `<select>` or a simpler list of links/buttons.

## 5. CSS and layout engineering

### 5.1 System, not spaghetti
- Design tokens as CSS custom properties (color, spacing, type scale, radius, shadow, motion, z-index scale). Components consume semantic tokens (`--color-text-danger`), not raw palette values scattered inline.
- Cascade layers (`@layer reset, base, components, utilities`) or an equivalent explicit order. Keep specificity flat: single class selectors, `:where()` for zero-specificity bases, no ID selectors for styling, `!important` only for utilities/overrides with a comment why.
- Naming convention (BEM, utility-first, CSS modules, scoped styles) matters less than consistency. Do not mix three systems in one feature.
- `box-sizing: border-box` globally. Logical properties (`margin-inline`, `padding-block`, `inset-inline-start`, `text-align: start`) so RTL works without overrides.
- No magic numbers without token or comment. Z-index from a named scale; stacking contexts understood, not `z-index: 99999` escalation.

### 5.2 Layout
- Normal flow first, then Flexbox for one-dimensional, Grid for two-dimensional. Absolute positioning for overlays/badges, not page layout.
- Intrinsic, content-driven sizing: `minmax()`, `clamp()`, `auto-fit/auto-fill`, container queries for component-level responsiveness. Media queries for page-level changes. Breakpoints where content breaks, not device names.
- Prevent overflow: `min-width: 0` on flex/grid children that must shrink, `overflow-wrap` for long words/URLs, truncation only with access to full text (title attribute is not sufficient for essential content), scroll regions labeled and keyboard reachable.
- Test at 320px, 200% and 400% zoom (WCAG reflow: no two-dimensional scrolling at 320 CSS px width for most content), large text settings, and with long translations.
- Sticky/fixed elements must not obscure focused elements (WCAG 2.2 Focus Not Obscured): use `scroll-margin`/`scroll-padding`, test keyboard tabbing under headers, banners, cookie bars, chat widgets.
- Print styles for content users print: invoices, tickets, articles. Hide chrome, expand links where useful, avoid dark backgrounds.

### 5.3 Typography and color
- Relative units (`rem`) for type so user font settings work. Fluid type with `clamp()` bounded so it never becomes unreadably small/large. Line length roughly 45-75 characters for prose, line-height around 1.4-1.6 for body text, real hierarchy by size/weight/spacing, not color alone.
- Contrast: WCAG AA minimum 4.5:1 normal text, 3:1 large text and essential non-text (icons, borders, focus, chart series). Check every state: hover, disabled (exempt but still legible by design), placeholder, text on images/gradients, dark mode.
- Color is never the only signal: errors have icon+text, status has label, chart series have labels/patterns, links in prose are distinguishable beyond color.
- Respect `prefers-color-scheme`, `prefers-contrast`, `forced-colors`. In forced-colors mode, use system color keywords where needed and ensure borders/focus survive; do not set `forced-color-adjust: none` casually.
- No AI-slop color: derive palette from brand/content, limit hues, use neutrals with intent, test in grayscale. Purple-blue gradient + glow is not a design system.

### 5.4 Motion
- Motion communicates state change, spatial relationship, or feedback. Decorative motion that delays task completion is removed.
- Animate `transform` and `opacity` preferentially; animating layout properties (width/height/top/left) causes layout/paint work and jank. Use FLIP or grid-template transitions carefully and measure.
- `prefers-reduced-motion`: remove/reduce parallax, auto-playing movement, large transitions; keep essential feedback instant or fades. No flashing content above WCAG thresholds. Pause/stop controls for moving content that starts automatically and lasts over 5 seconds.
- Durations and easing follow the canonical ranges in animation-2d-3d-4d (micro feedback roughly 80-180ms, small component transitions 150-300ms, view transitions 250-450ms); do not invent a second scale here. Easing that starts fast and settles; avoid bounce in professional tools. Interruptible animations; user input always wins.
- Scroll-driven animation and view transitions are enhancements with fallbacks, never required to reach content.


## 6. Components

### 6.1 Component contract
A good component has a small, explicit contract:
- Props/inputs: typed, minimal, named for meaning not implementation. Prefer composition (`children`/slots) over boolean prop explosions (`isBlue`, `isLarge`, `hasIcon`, `showBorder`... becomes variants or slots).
- Events/outputs: named for what happened (`onSave`, `onDismiss`), payload is domain data, not raw DOM events leaked upward unless wrapping a native control.
- Variants are a closed set (`variant: "primary" | "secondary" | "danger"`), sizes a closed set, states enumerated (default, hover, focus, active, disabled, loading, error, selected). Design and code share the same state matrix.
- Controlled vs uncontrolled is a deliberate choice, documented. Controlled: parent owns value, component requests change. Uncontrolled: component owns, parent reads on submit/change. Do not switch modes during lifetime. Support both only with a clear pattern (defaultValue + value).
- No hidden global reads in leaf components. Pass data down; if prop drilling exceeds ~3 levels of pure pass-through, reconsider composition, context for truly ambient data (theme, locale, auth), or feature state.
- Forward native attributes sensibly for primitives (`...rest`, `aria-*`, `data-*`, ref) without allowing contract-breaking overrides. Merge class names predictably.

```text
Bad:  <Card data={everything} config={...} onEvent={handleAny} />
Good: <InvoiceCard invoice={invoice} onPay={pay} onDownload={download} />
      <Button variant="danger" loading={isDeleting} onClick={confirmDelete}>
        Delete project
      </Button>
```

### 6.2 Composition over configuration
- Slots/children for layout flexibility. Compound components (Tabs + TabList + Tab + TabPanel) when parts share implicit state and keyboard model; document required structure.
- Render props / function-as-child only when the consumer truly needs to control rendering with internal state. Hooks/composables usually express logic reuse cleaner.
- Higher-order wrappers and mixins hide behavior; prefer explicit composition and hooks/composables/services.
- Polymorphic `as` prop only for genuine semantic choice (link vs button is a behavior choice, not just a tag swap: if it navigates use link component, if it acts use button).

### 6.3 Purity and rendering discipline
- Render is a pure function of props/state/context: same inputs, same output, no fetching, timers, subscriptions, DOM writes, random values, or mutation during render.
- Derive, do not duplicate: if a value can be computed from props/state, compute it (memoize only when measured expensive). Copied props into state go stale; key-based reset or controlled patterns fix identity changes.
- Stable identity: list keys from data IDs, never array index for reorderable/insertable lists, never random per render. Key change means remount and state reset; use that intentionally.
- Effects synchronize with external systems (network subscription, DOM API, analytics, timers). Effects are not for transforming data for render, chaining state updates, or handling user events. Every effect has cleanup; every async effect handles cancellation/stale results.
- Event handlers do work; render describes. State updates are immutable snapshots in React-like models; in signal/reactive models, mutate only through the reactive primitives the framework tracks. Know your framework's model and do not fight it.

### 6.4 Framework notes (verify against installed version)
- **React:** Rules of React (pure components/hooks, hooks top-level, immutable props/state), state colocation, lift only to common owner, context for ambient low-frequency data (context change re-renders consumers), memoization (`memo`, `useMemo`, `useCallback`) only after profiling or with compiler support, transitions/deferred values for non-urgent updates, error boundaries, Suspense boundaries placed by UX (not one giant fallback), server components keep secrets/heavy deps off client and pass serializable props.
- **Vue:** Composition API with typed props/emits, `computed` for derivation (pure getters), watchers for side effects with cleanup, avoid destructuring reactive objects losing tracking, provide/inject for ambient, Pinia or equivalent only for genuinely shared state, SSR singleton store hazard, `v-model` contract explicit.
- **Svelte:** Runes (`$state`, `$derived`, `$effect`, `$props`) in Svelte 5; derived over effect-for-derivation; effects for external sync with cleanup; bindable props explicit; stores/shared `.svelte.ts` modules scoped carefully for SSR; compiler warnings (a11y) treated as errors in CI.
- **Angular:** Standalone components, signals for local state and `computed` for derivation, OnPush/zoneless discipline, `input()`/`output()` contracts, services for data/business logic via DI, RxJS for streams with `async` pipe/takeUntilDestroyed, lazy routes, deferrable views, strict templates, sanitization contexts understood.
- **Web Components:** Shadow DOM encapsulation vs styling/theming tradeoffs, form-associated custom elements if participating in forms, accessible name/role inside shadow tree, slots, CSS custom properties/`::part` for theming, upgrade/FOUC handling, framework interop (properties vs attributes, events composed/bubbling).
- **No framework / vanilla:** Modules, event delegation, template literals with escaping discipline, state in explicit stores, DOM updates batched. Small tools do not need a framework; large apps do not need hand-rolled reactivity.

## 7. State management

### 7.1 Classify state before choosing a tool
| Kind | Examples | Owner |
|---|---|---|
| Server state | lists, details, search results | Data cache (query library), keyed, stale policy |
| URL state | filters, page, selected tab, query | Router/search params |
| Form state | field values, touched, errors | Form library or local component |
| UI state | open menu, dialog, hover, expanded | Local component, lifted only as needed |
| Session/auth state | user, permissions, flags | App shell provider, server-validated |
| Persistent client state | theme, density, draft | Storage wrapper with versioning + migration |
| Derived state | totals, filtered lists, validity | Computed, never stored separately |

Rules:
- One source of truth per fact. Two stores holding the same fact will diverge; synchronize by deriving or by events with an owner.
- Colocate state with the lowest common owner. Global state is for genuinely global facts. "Might need it later" is not a reason.
- Server state is not client state: it needs caching, deduplication, background refetch, invalidation, retry, and staleness semantics. Use a query/data library or implement those deliberately; do not hand-roll fetch-in-effect per component.
- Normalize only when needed: many entities referenced from many places, frequent partial updates. Otherwise keep server shape mapped to domain and cache by query key. Premature normalization adds complexity; duplicated entity copies add bugs. Decide with data.
- State shape: flat, serializable where possible, discriminated unions for modes (`{status:"idle"} | {status:"loading"} | {status:"error", error} | {status:"success", data}`) instead of boolean soup (`isLoading && isError && data` impossible states).
- Transitions explicit for complex flows (checkout, onboarding, upload): a reducer/state machine with named events beats scattered setters. Illegal transitions are ignored or throw in dev, never silently corrupt.

```ts
type LoadState<T> =
  | { status: "idle" }
  | { status: "loading"; previous?: T }
  | { status: "success"; data: T; fetchedAt: number }
  | { status: "error"; error: AppError; previous?: T };
```

### 7.2 Async and race conditions
- Every request can resolve out of order, after unmount, after logout, after the user changed filters. Use AbortController, request tokens/sequence checks, or query library cancellation. Last-write-wins must be intentional.
- Debounce search input (150-300ms typical) with cancellation; throttle scroll/resize handlers or use passive listeners + rAF.
- Retry only idempotent reads, with backoff + jitter, capped attempts, and respect `Retry-After`. Never auto-retry payments/submissions without idempotency keys.
- Timeouts: a request without a timeout is a hang waiting to happen. Show progress/cancel for long operations; distinguish slow from failed.
- Offline: detect, queue only safe mutations with explicit UX, reconcile on reconnect, never pretend offline writes succeeded permanently.

### 7.3 Persistence
- `localStorage` is synchronous, string-only, quota-limited (the limit varies by browser, origin, and device, so never design against an assumed size), shared across tabs, evictable under storage pressure in some browsers, and readable by any XSS. Never store tokens/secrets there if a safer cookie strategy exists; never store sensitive personal data casually.
- Version persisted shapes (`{version: 3, data}`), migrate or discard safely, validate on read, handle quota/corruption/private-mode failures.
- Cross-tab sync via `storage` events or BroadcastChannel for auth/theme/cart where needed. Logout in one tab should not leave another tab acting authenticated.
- Cookies: `HttpOnly`, `Secure`, `SameSite` appropriate, scoped path/domain minimal. Client-readable cookies are for non-sensitive preferences only.

## 8. Data fetching and API consumption

- Define the client contract: base URL from config, auth mechanism, headers, error envelope, pagination model (cursor preferred for feeds/large sets), sorting/filtering params, idempotency keys for unsafe retries, request IDs for support correlation.
- Query keys include every input that changes the result (filters, locale, page, user scope). Invalidate precisely after mutations; broad invalidation is safe but slow, narrow invalidation is fast but bug-prone. Document the invalidation map for critical mutations.
- Cache is scoped to identity. On logout, account switch, or permission downgrade, clear or re-key server-state caches, persisted drafts, and in-memory stores that held the previous user's data before rendering the next user's UI. Showing the previous account's cached data, even briefly, is a privacy defect, not a flicker.
- Sensitive values do not belong in URL state, analytics events, error reports, or cache keys that get logged. Shareable URLs carry identifiers and filters, never tokens, personal data, or secrets.
- Pagination UX: total count or "more" honesty, page size sane, preserve scroll/focus on load-more, announce new items, handle items shifting between pages, deep-link page where users share it.
- Infinite scroll only where browsing is the task; provide footer access, position restoration, and a non-scroll alternative for keyboard/screen-reader users. Search results and data tables usually want explicit pagination.
- Prefetch/preload with intent and budget. Waterfalls: parallelize independent requests, move data requirements up (route loaders/server components), avoid component-by-component fetch cascades. Measure with network waterfall, not vibes.
- Uploads/downloads: progress, cancel, resume where large, content-type/size validation both sides, signed URLs expiry handling, filename sanitization on display.
- Realtime (WebSocket/SSE/polling): reconnect with backoff, heartbeat, auth refresh, ordering/dedup by sequence/id, backpressure for high-frequency updates (batch renders), fallback to polling, visible connection state when it affects trust ("Live", "Reconnecting", "Last updated 2 min ago").
- GraphQL: fragments colocated with components, persisted queries where appropriate, field-level errors handled, cache identity by id+type, avoid over-fetching through fragment discipline, persisted operation allowlists in production where security requires.
- REST: correct methods/status handling, conditional requests/ETag where useful, compression, HTTP caching headers understood (private vs public, stale-while-revalidate), no sensitive data in URLs (logs, history, referers).

## 9. TypeScript strictness

TypeScript is a design tool. Weak types move bugs to runtime and to users.

### 9.1 Baseline config for new projects
```jsonc
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true,
    "noFallthroughCasesInSwitch": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "verbatimModuleSyntax": true,
    "forceConsistentCasingInFileNames": true
    // module/moduleResolution/target/lib matched to runtime + bundler
  }
}
```
Adopt incrementally in legacy code: one flag per change, fix real bugs it surfaces, never blanket-suppress.

### 9.2 Rules
- No `any` without a comment, a boundary, and a plan. Prefer `unknown` + narrowing/validation. `any` spreads silently through inference.
- No non-null assertion (`!`) as a habit. Prove presence with control flow, or handle absence. Assertions are for invariants with comments.
- No type assertion (`as`) to silence errors. Assertions only at validated boundaries or for DOM/library gaps with justification. `as unknown as T` is a code smell requiring review.
- Model domains precisely: string unions over string, discriminated unions over optional-field bags, branded types for IDs/money where confusion is costly, `readonly` for data that must not mutate, tuples where position matters.
- Exhaustiveness: switch over unions with a `never` check so adding a variant breaks compilation at every unhandled site.
- Parse, do not cast: API/storage/URL data goes through runtime validation (schema library or hand-written guards) producing typed domain objects. A cast of network JSON is a lie.
- Generics earn their keep: if a type parameter is used once or constrained to `any`, simplify. Public APIs get explicit return types; internal inference is fine.
- Avoid enums where union + const object is simpler and tree-shakeable, unless the codebase standard says otherwise. Be consistent.
- DOM types: event targets narrowed properly, no `e.target.value` on generic Event without checks. Form data extraction typed.
- `tsconfig` paths/aliases must match bundler/test runner resolution. Type-only imports marked (`import type`) to avoid runtime cycles and bundle bloat.
- Lint rules that matter: no floating promises, await-thenable, no misused promises, exhaustive deps for hooks, no unsafe assignment/member access in strict setups. Type-aware lint in CI.

```ts
// Parse at the boundary, trust inside
function parseInvoice(raw: unknown): Invoice {
  if (!isRecord(raw) || typeof raw.id !== "string" || typeof raw.totalCents !== "number") {
    throw new DataError("Malformed invoice payload");
  }
  return { id: brandInvoiceId(raw.id), total: moneyFromCents(raw.totalCents) };
}
```

## 10. Loading, empty, error, and partial states

Every data surface designs all states, not just success:

- **Initial loading:** skeleton matching final layout dimensions, or spinner with label for small regions. Announce via `aria-busy` and visually hidden status where appropriate. No layout shift when content arrives.
- **Refetching:** keep previous data visible with subtle updating indicator. Do not blank a working screen for a background refresh.
- **Empty:** explain why empty and what to do next ("No invoices yet. Create your first invoice."). Distinguish empty-because-new, empty-because-filtered (offer clear filters), empty-because-no-permission.
- **Error:** what happened in plain language, what was preserved, retry action, support reference if relevant. Field errors vs page errors vs toast errors chosen by scope. Never show stack traces, raw codes alone, or blame the user for server faults.
- **Partial/degraded:** some widgets fail, page still works. Error boundaries per feature region, retry per region, stale data labeled with age.
- **Permission denied:** explain and offer request-access path; do not render controls that always fail. Hiding is UX, server enforcement is security.
- **Success feedback:** proportionate. Inline confirmation for small saves, summary/receipt for consequential actions, undo for reversible destructive ones.
- **Long operations:** progress with determinate value when known, cancel when safe, background completion notification, do not block unrelated work.

Anti-patterns: spinner forever with no timeout, error toast that disappears before reading, empty state that looks like a bug, skeleton that shifts, "Something went wrong" with no retry or reference, success checkmark before server confirms.

## 11. Internationalization, localization, RTL

- Externalize all user-facing strings, including aria labels, alt text, error messages, date/number/currency formatting, pluralization (ICU MessageFormat or equivalent), and sorting/collation (`Intl.Collator`).
- Never concatenate translated fragments. Full sentences with placeholders; word order differs by language.
- Dates/times: store instants in UTC, display in user's timezone with explicit zone where ambiguity matters, use `Intl.DateTimeFormat`. Relative time ("2 hours ago") with absolute time available. Calendar math is not millisecond math across DST.
- Numbers/money: `Intl.NumberFormat` with currency, minor units integer arithmetic, no float money. Address/name formats vary; do not force first/last name or ZIP assumptions globally.
- RTL: logical CSS properties, `dir="rtl"` on root or subtree, icons that imply direction flip, media controls and charts follow locale conventions, test with real Arabic/Hebrew content including mixed-direction strings (bidi isolation for user names/IDs).
- Text expansion: layouts survive +40% length, German compounds, CJK line breaking, no fixed-height text containers that clip. Font stacks cover scripts used; webfont subsets per script.
- Pseudo-localization is a build-time test, not a translation substitute: run an accented, lengthened, bracketed pseudo-locale (and an RTL pseudo-locale where RTL matters) in component/visual tests to expose hard-coded strings, concatenation, clipping, and missing glyphs before translators are involved. Short labels expand proportionally far more than long paragraphs, so test buttons, tabs, and badges at much larger expansion than body copy.
- Locale selection: URL prefix or subdomain for public content (SEO/hreflang), user preference persisted, `Accept-Language` as first-visit hint only, never IP-geolocation lock-in without override.

## 12. Responsive and device adaptation

- Mobile-first CSS, content breakpoints, container queries for components. Design for 320px, test 360/390/768/1024/1440 and ultrawide (max content width, not stretched lines).
- Touch: targets sized/spaced, no hover-only essential actions, `hover: hover` media for hover enhancements, swipe gestures always have button alternatives (WCAG dragging movements), pull-to-refresh conflicts considered.
- Input variety: keyboard, mouse, touch, pen, voice control, switch devices. Focus order = reading order = DOM order; visual reordering with flex/grid `order` that breaks tab order is forbidden for interactive content.
- Viewport units carefully: `svh/dvh` for mobile chrome, safe-area insets for notches, `env(safe-area-inset-*)`, avoid 100vh traps.
- High-DPI images, `prefers-reduced-data` where supported, save-data awareness for heavy media/autoplay.
- Foldables, split screen, embedded webviews, in-app browsers: feature-detect, do not assume full browser chrome or storage availability.

## 13. Browser compatibility and progressive enhancement

- Define support policy from analytics/business (e.g., Baseline widely available, last 2 versions, specific Safari floor). Write it down; test against it; transpile/polyfill to it, not to "everything ever".
- Feature detection over UA sniffing. `@supports` for CSS, `'IntersectionObserver' in window` style checks, dynamic import with fallback.
- Baseline/Newly available web features: check support, provide fallback that preserves task completion, gate enhancement not content.
- Polyfills are bundle cost and bug surface. Load conditionally, prefer smaller ponyfills, remove when support policy moves.
- Test in real engines: Chromium, Firefox, WebKit/Safari (including iOS Safari quirks: input zoom, date inputs, 100vh, autoplay, storage eviction). Emulation is not Safari.
- Third-party script failure must not break first-party tasks. Async/defer, timeouts, facades, and error isolation for analytics/ads/chat.

## 14. Performance engineering (summary; deep rules in accessibility-and-web-performance)

- Budgets per route: JS (compressed), CSS, images, fonts, third parties, LCP/INP/CLS targets. CI fails or warns on budget breach with owner and exception process.
- Ship less JS: route splitting, lazy heavy widgets (editors, charts, maps, 3D), tree-shaking verified, dependency audit before adding (size, maintenance, license, transitive weight). A date library or icon set must not cost more than the feature.
- Images are usually the LCP: right size, format, priority, dimensions, CDN transforms, no hero carousel of five 2MB images.
- Fonts: subset, `font-display: swap` (or optional for non-critical), preload only critical faces, variable fonts where they reduce total weight, system stack fallback metrics to reduce shift.
- Main thread: long tasks over 50ms hurt INP. Break work, defer non-urgent, workers for heavy compute (parsing, crypto, image processing) with structured messaging, virtualize long lists, avoid layout thrash (batch DOM reads/writes).
- Network: HTTP/2/3, compression (Brotli), caching with hashed assets + immutable, HTML no-cache/revalidate, preconnect to critical origins only, preload only what is certainly needed soon.
- Measure field (RUM/Core Web Vitals at p75, segmented mobile/desktop) and lab (Lighthouse, traces) together. Lab finds causes; field tells truth.

## 15. Frontend security

- **XSS:** framework escaping by default; raw HTML injection (`dangerouslySetInnerHTML`, `v-html`, `innerHTML`, `bypassSecurityTrust*`) requires sanitization (DOMPurify or equivalent, configured allowlist), review, and tests. URLs from users validated for scheme (`javascript:`, `data:` blocked where inappropriate). Markdown rendered with sanitizer, not regex hope.
- **Trusted Types where supported:** route unavoidable DOM injection sinks through named Trusted Types policies that sanitize or reject, roll out with CSP report-only first, and keep the same sanitizer running in browsers without enforcement. Trusted Types does not supply a sanitizer and does not cover server-side injection; a permissive policy is a documented hole, not a defense.
- **CSP:** strict nonce/hash-based policy where feasible, `object-src 'none'`, `base-uri` restricted, `frame-ancestors` set, report violations and monitor. CSP is defense in depth, not a substitute for encoding. Roll out report-only, fix, enforce.
- **Headers:** HSTS, `X-Content-Type-Options: nosniff`, Referrer-Policy, Permissions-Policy minimal, COOP/COEP/CORP where isolation needed. Frame protection via CSP `frame-ancestors`.
- **Auth/session:** tokens in HttpOnly Secure SameSite cookies preferred for web apps; if bearer tokens in JS are unavoidable, short-lived, memory-only where possible, rotation, and XSS impact accepted explicitly. CSRF tokens/SameSite for cookie auth. Logout clears client state and caches.
- **Secrets:** nothing secret in client bundle, env vars exposed to client are public, API keys restricted by origin/referrer and scope, source maps policy decided (useful for debugging, expose structure; upload privately to error tracker).
- **Supply chain:** lockfile committed, dependency audit in CI, pin GitHub Actions, SRI for third-party scripts/styles you do not control, minimal third parties, tag managers treated as code deployment (governance, CSP impact, performance budget).
- **Clickjacking/UI redress:** frame ancestors, confirm consequential actions with context, do not embed sensitive flows in untrusted frames.
- **Privacy:** collect minimal analytics, consent where required, no PII in URLs/logs/analytics events, error reports scrubbed, session replay masked by default with explicit review.
- **Open redirects:** allowlist return URLs, relative paths preferred. `postMessage`: validate origin and shape. File display: content-type sniffing prevented, download disposition for untrusted files.

## 16. Testing frontend

### 16.1 Test pyramid, frontend edition
- **Unit:** pure logic, formatters, validators, reducers/state machines, hooks/composables logic. Fast, many.
- **Component/integration:** render with real DOM semantics, query by role/label/text (as users perceive), simulate keyboard and pointer, assert visible outcomes and announcements. Mock network at the boundary (MSW-style), not component internals.
- **End-to-end:** critical journeys only (auth, checkout, core create/edit/delete, search) in real browsers, seeded deterministic data, stable selectors by role/label/test-id last resort.
- **Visual regression:** design system components + key pages/states, deterministic (fonts, clock, data, animations disabled), reviewed diffs, small scope. See accessibility-and-web-performance skill.
- **Accessibility:** axe-type automated checks in component/e2e suites plus manual keyboard/screen-reader checks. Automation catches a subset; it is a floor.
- **Contract:** API schema/consumer tests so backend changes break CI, not users.
- **Performance:** bundle budgets, Lighthouse CI on key routes, RUM alerts.

### 16.2 Rules
- Test behavior, not implementation. No snapshot of entire pages as the only assertion. Snapshots small, reviewed, and meaningful or deleted.
- Queries priority: role > label > text > test-id. If a test cannot find it by role/label, users with assistive tech probably cannot either; fix the UI.
- Deterministic: fake timers/clock where needed, seeded randomness, no reliance on network/order/timezone of CI machine. Flaky tests are bugs; quarantine with owner and expiry, never silent retry-forever.
- Cover states: loading, empty, error, permission, long content, RTL/locale where relevant, keyboard path for interactive widgets.
- A bug fix ships with a regression test that fails before and passes after, unless the cost is documented and accepted.
- Coverage is a diagnostic, not a target. Critical logic and flows near-complete; trivial presentation covered by visual/component tests.

## 17. Tooling, build, and delivery

- Formatter + linter + typecheck in CI, same versions locally (pinned). Pre-commit hooks fast; CI is the gate.
- Build output analyzed: bundle visualizer on dependency/feature changes, duplicate dependency detection, source maps uploaded to error tracking, asset hashing and cache headers verified in staging.
- Environment config validated at startup, client-exposed vars allowlisted, feature flags with owner/expiry/cleanup, kill switches for risky launches.
- Error tracking + RUM + analytics wired before launch: release tagging, source maps, user-impact dashboards, alert thresholds on error rate and Web Vitals regression.
- Preview deployments per PR with realistic data; design/QA review on preview, not screenshots alone.
- Rollback plan: previous build deployable, flag-off path tested, cache purge understood. Frontend rollback that breaks API compatibility is not a rollback.

## 18. Anti-patterns: reject in review

1. Div/span buttons, click handlers without keyboard/focus/role.
2. Placeholder as label; icon-only control without accessible name; color-only status.
3. Fetch in render/effect per component with no cache, cancellation, or error state.
4. Boolean state soup creating impossible states; duplicated derived state; props copied to state.
5. Index keys on dynamic lists; random keys; remount-by-key used accidentally.
6. Global store for local state; context for high-frequency updates re-rendering the app.
7. `any`, assertion chains, non-null assertions sprinkled to silence compiler.
8. Raw HTML injection without sanitization; secrets/tokens in client storage; `eval`/string timers.
9. Fixed pixel layouts, hover-only actions, focus outline removed, modal without focus trap/return.
10. Spinner-only loading, toast-only errors, empty states with no next action, double-submit possible.
11. Giant component (500+ lines mixing data, logic, layout) with no extraction; prop explosion instead of composition.
12. Dependency added for a 10-line utility; moment-sized library for one format; icon font for three icons.
13. Animating layout properties, parallax everywhere, autoplay media, motion ignoring reduced-motion.
14. AI-slop design: gradient text heroes, glassmorphism cards, generic three-feature grid with invented copy, emoji icons, purple/blue default palette, lorem ipsum, fake logos/testimonials.
15. Snapshot-only tests, tests querying class names, e2e for everything, no keyboard test for custom widgets.
16. Console logs, debugger statements, commented-out code, TODO without owner/date in shipped code.
17. Date/timezone naivety, float money, string-concatenated translations, hardcoded locale formats.
18. Ignoring back button, refresh, deep link, session expiry, offline, slow network in flow design.

## 19. Code review checklist (frontend)

**Correctness**
- [ ] Requirements and edge states covered; back/refresh/deep-link behavior correct.
- [ ] Async races, cancellation, double-submit, stale data handled.
- [ ] Error taxonomy mapped to UI; input preserved on failure.

**Semantics & accessibility**
- [ ] Native elements first; landmarks/headings outline sane; names/labels present.
- [ ] Keyboard complete, focus visible and managed (dialogs, route change, errors).
- [ ] Contrast, target size, zoom/reflow, reduced motion, announcements checked.

**State & data**
- [ ] Single source of truth; derived not duplicated; server state cached/invalidated correctly.
- [ ] Boundary validation; DTO mapping; unknown values tolerated.
- [ ] URL state shareable where it should be; guards and expiry handled.

**Types & code quality**
- [ ] Strict types, no unjustified any/assertions; exhaustive unions.
- [ ] Component contract small; composition over configuration; dead code removed.
- [ ] Naming clear; logic extracted and unit-tested; no framework fighting.

**Performance & security**
- [ ] Bundle/route impact known; images/fonts optimized; no LCP lazy-load; CLS reserved space.
- [ ] No raw HTML unsanitized; no secrets client-side; CSP/headers unaffected or updated.
- [ ] Third parties budgeted and failure-isolated.

**Tests & delivery**
- [ ] Behavior tests for logic/interaction/critical flow; a11y check; visual diff reviewed.
- [ ] Analytics/flags/error tracking updated; rollback/flag-off path exists.
- [ ] Docs/story/example updated for shared components.

## 20. Definition of done (frontend)

A frontend change is done when:
1. It works with real-shaped data in all designed states (loading/empty/error/partial/success/permission).
2. It is operable by keyboard, understandable by screen reader smoke test, visible-focus, contrast-passing, zoom/reflow-safe, reduced-motion-safe.
3. It survives refresh, back/forward, deep link, slow network, double submit, and session expiry as applicable.
4. Types strict, lint clean, tests added/updated and passing, visual diffs reviewed.
5. Performance budget respected or exception documented with measurement; no CLS/LCP/INP regression known.
6. Security review for injection, auth, storage, third parties; no secrets exposed.
7. Copy is real, localized-ready, plain language; no placeholder/AI-slop content or design.
8. Observability: errors tracked, key events measured, flag/rollback plan clear.
9. The next engineer can understand it: names, structure, comments only where why is non-obvious, docs updated.

## 21. Sources and further reading

Synthesized from authoritative sources; consult originals for normative detail. Full research notes: `../../research/frontend-engineering.md` in this repository.

- WHATWG HTML Living Standard — https://html.spec.whatwg.org/dev/semantics.html
- W3C WCAG 2.2 — https://www.w3.org/TR/2023/REC-WCAG22-20231005/
- W3C ARIA Authoring Practices Guide — https://www.w3.org/WAI/ARIA/apg/
- W3C CSS Snapshot 2026 — https://www.w3.org/TR/2026/NOTE-css-2026-20260326/
- TC39 ECMA-262 — https://tc39.es/ecma262/
- TypeScript TSConfig Reference — https://www.typescriptlang.org/tsconfig
- web.dev Web Vitals — https://web.dev/articles/vitals
- OWASP Content Security Policy Cheat Sheet — https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
- React Rules — https://react.dev/reference/rules.md
- Vue State Management — https://vuejs.org/guide/scaling-up/state-management.html
- Svelte Runes — https://svelte.dev/docs/svelte/what-are-runes
- Angular Templates/Binding — https://angular.dev/guide/templates/binding
