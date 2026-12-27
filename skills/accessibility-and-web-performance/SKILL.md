---
name: accessibility-and-web-performance
description: Senior accessibility and web performance engineering. Use when auditing, building, or fixing WCAG 2.2 AA compliance, keyboard/focus behavior, ARIA widgets, screen-reader support, contrast, motion, Core Web Vitals (LCP/INP/CLS), bundle/network/render performance, images/fonts, performance budgets, RUM, or visual regression. Enforces native semantics first, measured field performance, and testing with real assistive technology and devices.
license: MIT
---

# Accessibility and Web Performance

Accessibility and performance are the same discipline viewed twice: respect the user's device, senses, input method, network, time, and attention. A fast page nobody can operate is unfinished. A perfectly labeled page that takes 9 seconds on a mid-range phone is unfinished.

Targets in this skill: **WCAG 2.2 AA** as the floor (AAA where feasible for text contrast, focus appearance, target size), **Core Web Vitals good at the 75th percentile** in the field, segmented mobile and desktop: **LCP <= 2.5s, INP <= 200ms, CLS <= 0.1**. Lab scores support diagnosis; field data decides truth.

## Canonical ownership and cross-references

This skill owns normative accessibility interpretation (which criterion, which level, which exceptions) and web performance measurement, budgets, and diagnosis.

- [frontend-visual-design](../frontend-visual-design/SKILL.md) owns palette/type/composition derivation and anti-AI-slop judgment. A design can pass every ratio here and still be slop; a beautiful design that fails a ratio here still fails.
- [frontend-engineering](../frontend-engineering/SKILL.md) owns implementation architecture. Pattern summaries here are contracts to implement there, not a framework tutorial.
- [animation-2d-3d-4d](../animation-2d-3d-4d/SKILL.md) owns motion timing and technique. This skill states the accessibility and performance constraints motion must satisfy.
- Distinguish three kinds of number in this file and never blur them in a report: a WCAG conformance threshold, a platform design guideline (for example Apple or Material target sizes), and a product budget chosen by the team. Only the first supports a conformance claim.

If a sibling skill named here was not installed alongside this one, do not invent its contents or follow a dead link: apply the summary rules in this file, state that the owning skill is missing, and ask for it when the task turns on its detail.

## 0. Operating rules

1. **Native first.** Semantic HTML and native controls carry keyboard, focus, name, role, state, and platform behavior. ARIA is for gaps native HTML cannot fill. Bad ARIA is worse than no ARIA.
2. **Test with real input.** Keyboard, screen reader, zoom, touch, voice control where relevant. Automated checkers find a subset of issues; a clean axe run is not conformance.
3. **Measure before optimizing.** Field data (RUM/CrUX) for what users experience, lab traces for why. No optimization without a hypothesis, a metric, and a before/after.
4. **Budgets are requirements.** Performance budgets and accessibility gates live in CI with owners and exception expiry, like tests.
5. **Design for constraints.** Slow CPU, slow network, small screen, bright sunlight, one hand, tremor, low vision, no vision, no hearing, cognitive load, older device. Constraints produce better design for everyone.
6. **No overlays as compliance.** Accessibility overlay widgets do not make a site conformant and often interfere with assistive tech. Fix the DOM, semantics, and interaction.
7. **No performance theater.** Lazy-loading the hero image, preloading everything, memoizing everything, and Lighthouse-score chasing without field impact are anti-patterns.
8. **Users' settings win.** Reduced motion, forced colors, dark mode, text scaling, data saver, and browser zoom are instructions, not suggestions to override.

## 1. Accessibility foundations: WCAG 2.2 POUR

### 1.1 Perceivable
- **Text alternatives (1.1.1):** informative images/icons/charts have purpose-equivalent alt or adjacent text; decorative hidden from AT; CAPTCHA alternatives; complex images described.
- **Time-based media (1.2.x):** captions for video with audio, transcripts for audio/video content, audio description where visual content is not in audio, no information only in sound or only in visuals.
- **Adaptable (1.3.x):** structure conveyed programmatically (headings, lists, tables, landmarks), meaningful sequence = DOM order, sensory characteristics not sole instructions ("click the green button on the right" fails), orientation not locked without essential reason, input purpose identified via autocomplete tokens.
- **Distinguishable (1.4.x):** color not sole means, contrast AA (4.5:1 text, 3:1 large text and essential graphics/UI), resize text 200% without loss, reflow without two-dimensional scrolling at 320 CSS px width for vertical content and 256 CSS px height for horizontal content, except content that genuinely requires two-dimensional layout (data tables, maps, diagrams, toolbars), which still needs an accessible alternative path, images of text avoided, hover/focus content dismissible/hoverable/persistent, non-text contrast, text spacing overrides do not break layout.

### 1.2 Operable
- **Keyboard (2.1.x):** everything operable by keyboard, no trap, shortcuts can be disabled/remapped or only active on focus, character-key shortcuts guarded.
- **Enough time (2.2.x):** time limits adjustable/extended, auto-updating content pausable, session timeout warned with extension and data preservation.
- **Seizures and physical reactions (2.3.x):** 2.3.1 (A) prohibits flashing more than three times in any one-second period unless below the general flash and red flash thresholds; 2.3.3 Animation from Interactions is AAA, so disabling interaction-triggered motion is not an AA conformance requirement, but this pack requires honoring `prefers-reduced-motion` as a design rule anyway. Never report a reduced-motion failure as an AA criterion failure, and never use its AAA level as an excuse to ignore it. Separately, 2.2.2 Pause, Stop, Hide (A) covers auto-moving content lasting over five seconds in parallel with other content.
- **Navigable (2.4.x):** skip repeated blocks, descriptive page titles, logical focus order, link purpose from text/context, multiple ways to find pages, headings/labels descriptive, focus visible, **focus not obscured by sticky UI (2.4.11 AA)**, focus appearance strong (2.4.13 AAA as design target).
- **Input modalities (2.5.x):** pointer gestures have single-pointer alternatives, pointer cancellation (activate on up, abort by moving off), label-in-name (visible label matches accessible name start, for voice control), motion actuation alternatives, **dragging has non-drag alternative (2.5.7 AA)**, **target size minimum 24x24 CSS px or spacing exception (2.5.8 AA)**; design primary targets 44x44.

### 1.3 Understandable
- **Readable (3.1.x):** page language set, language changes marked, unusual words/abbreviations explained where needed.
- **Predictable (3.2.x):** focus does not trigger context change, input does not auto-submit/change context without warning, consistent navigation/identification, **consistent help location (3.2.6 A)**.
- **Input assistance (3.3.x):** errors identified in text, labels/instructions provided, suggestions for correction, error prevention for legal/financial/data-deleting submissions (review/confirm/reverse), **redundant entry avoided (3.3.7 A)** — do not ask twice for same info in a process, **accessible authentication (3.3.8 AA)** — no cognitive function test (memorized password transcription, puzzle) without alternative; allow paste, password managers, WebAuthn/passkeys, magic links where appropriate.

### 1.4 Robust
- **Compatible (4.1.x):** name/role/value programmatically determinable for all UI components, status messages announced without focus move (live regions), valid nesting/IDs in practice (duplicate IDs break label/ARIA references even though 4.1.1 Parsing was removed in 2.2).

Conformance is per full page/process, not per component screenshot. A checkout is accessible only if every step, error, email link landing, and confirmation is.

## 2. Semantics, names, and the accessibility tree

- Browsers build an accessibility tree from DOM semantics. Inspect it (DevTools Accessibility pane) for critical components: role, name, description, state, focusable.
- Accessible name computation priority matters: `aria-labelledby` > `aria-label` > native labeling/content > title (last resort, unreliable). Visible text should be included in the name (Label in Name) so voice control ("click Save") works.
- Names are concise and specific: "Delete invoice INV-1042", not "Delete" repeated 20 times without context, not "Click here", not icon font glyphs.
- Descriptions (`aria-describedby`) for hints/errors; do not stuff instructions into the name.
- Landmarks and headings are the table of contents for screen-reader users. One main, labeled navs, heading outline without skips for styling.
- Lists, tables, figures, quotes, code, emphasis use native elements. Screen readers announce list position/count and table headers only when markup is real.
- Hidden content discipline:
  - `display:none` / `hidden`: hidden from everyone including AT. Use for truly inactive panels.
  - Visually hidden class: available to AT, not sighted. Use for skip links, icon labels, status text. Implement with clip/position technique, never `display:none`.
  - `aria-hidden="true"`: removes from AT only; never on focusable elements or ancestors of focusable elements; never to hide visible interactive content from AT while sighted users use it.
  - `inert`: makes subtree non-interactive and hidden from AT; ideal for background behind modal, off-canvas closed drawers.
- Dynamic content: live regions (`aria-live="polite"` for status, `assertive`/role=alert sparingly for urgent errors), inserted into DOM before content changes, not re-created per message, text concise. Toasts that are the only confirmation for important actions fail users who miss them.

## 3. Keyboard and focus engineering

### 3.1 Keyboard model
- Tab order = DOM order = reading order. Positive `tabindex` values are forbidden. `tabindex="0"` only for genuinely interactive custom elements or scrollable regions needing keyboard access; `tabindex="-1"` for programmatic focus targets (headings, dialog container, error summary).
- Composite widgets use roving tabindex or `aria-activedescendant` per APG pattern: one Tab stop for the widget, arrows move within. Tabs, menus, listboxes, grids, trees, toolbars each have a defined key map. Implement the whole map or use a simpler native pattern.
- Keys: Enter activates links/buttons; Space activates buttons/checkboxes and scrolls when not on control; Escape closes popup/dialog and returns focus; arrows navigate composites; Home/End jump; type-ahead in listbox/menu where expected; PageUp/Down in grids/sliders.
- No keyboard traps except modal dialogs (intentional, escapable). Embedded third parties and rich text editors are common trap sources; test them.
- Skip links, landmark navigation, and heading navigation are features. Focus shortcuts must not collide with AT/browser keys.

### 3.2 Focus management rules
- Focus is always visible, with indicator contrast >= 3:1 against adjacent colors, not clipped by overflow, not obscured by sticky headers/banners (use `scroll-padding-top` on scroll container).
- On route change (SPA): update title, move focus to main heading/container (`tabindex="-1"`), or announce; do not leave focus on a removed element (focus falls to body and users restart).
- On dialog open: focus first meaningful element or dialog itself per pattern; trap within; Escape closes (unless destructive confirmation requires choice); on close return focus to invoker. Native `<dialog>.showModal()` provides top layer, backdrop, Escape, and inert background; still manage initial/return focus and labeling (`aria-labelledby`).
- On disclosure/accordion: focus stays on trigger; expanded state exposed; content follows in DOM.
- On item deletion: focus moves to logical neighbor or list heading with announcement, never body.
- On error submit: focus error summary or first invalid field consistently; summary links move focus to fields.
- On async completion: do not steal focus for background updates; announce politely. Steal focus only for user-initiated context changes they are waiting on.
- Focus order with portals/teleports: DOM placement determines tab order. Modal portals at body end are fine because trap controls it; popovers/menus must be placed or managed so tab sequence remains logical.

### 3.3 Pointer, touch, and alternative input
- Targets: 24x24 CSS px is the WCAG 2.2 AA floor (2.5.8, with spacing, inline, and other exceptions); 44x44 is the WCAG AAA size (2.5.5) and Apple's general button guidance, and is this pack's default design target; 48x48 matches Material/Android guidance and suits primary or destructive-adjacent actions. Report which standard a target finding is measured against; adjacent destructive vs primary actions separated.
- Hover content also available on focus and touch; tooltips dismissible with Escape, hoverable, persistent (1.4.13). Essential info never hover-only.
- Drag and drop: button/keyboard alternative (move up/down, select + place), instructions, announcements of position.
- Gestures: pinch-zoom not disabled (`user-scalable=no` forbidden), swipe actions have visible button equivalents, pull-to-refresh not required.
- Voice control: visible labels match accessible names; icon-only controls get visible text or tooltip plus name that voice users can discover.
- Switch/keyboard-only: scanning order logical, no timing-dependent interactions without adjustment.

## 4. ARIA widgets: pattern discipline

Use ARIA Authoring Practices Guide patterns as contracts. For each custom widget, document: role structure, required states/properties, keyboard map, focus behavior, announcements. If the team cannot implement and test the contract, choose a simpler pattern.

Common patterns and traps:
- **Disclosure:** button + `aria-expanded` + `aria-controls`; or native details/summary. Not a div with click.
- **Accordion:** headings containing buttons, expanded state, optional arrow-key navigation between headers; panels labeled by headers.
- **Tabs:** tablist/tab/tabpanel, selected state, arrow navigation, activation manual vs automatic decided by panel load cost, tabs are not navigation links to pages (that is nav).
- **Dialog/modal:** role dialog/alertdialog or native dialog, labeled, modal behavior complete. Non-modal popovers are not dialogs.
- **Menu/menu button:** menus are for actions, not site navigation. Navigation with submenus is disclosure navigation, not ARIA menu, in most websites. Misusing menu role creates wrong keyboard expectations.
- **Combobox/listbox:** the hardest common pattern. Prefer native select/datalist where possible. Full pattern needs expanded, controls, active descendant, autocomplete behavior, announcements, and extensive AT testing.
- **Slider:** native `input[type=range]` first; custom needs value text, arrow/Home/End/Page keys, orientation.
- **Switch vs checkbox:** switch = immediate effect setting; checkbox = selection submitted later. `aria-checked` states correct; native checkbox styled is often best.
- **Tree/grid/treegrid:** only for true hierarchical/tabular interactive data; full keyboard model; virtualization must expose row counts/positions (`aria-rowcount`, `aria-rowindex`) or AT users lose place.
- **Carousel:** pause control, no auto-advance by default, slides labeled, controls named, content reachable without carousel interaction. Most carousels should be lists/grids instead.
- **Tooltip:** supplementary only, not focusable content inside, Escape dismiss, hover+focus trigger, describedby association.
- **Live regions/alerts:** role=status/alert used sparingly; alert interrupts, so reserve for urgent. Progress: `role=progressbar` with value or native `<progress>`, plus text.

ARIA rules of thumb:
1. Native element/attribute first.
2. Do not change native semantics unless you truly must (button role on link, heading role on div).
3. Interactive ARIA must be keyboard operable.
4. Focusable elements must not be `aria-hidden`; presentation role must not hide focusable descendants' semantics.
5. Interactive elements need accessible names.
6. States must stay in sync with visual state in the same commit; stale `aria-expanded` is a bug.
7. Test pattern in at least one screen reader + browser combo; APG example code is illustrative, not production-hardened.

## 5. Visual accessibility

- Contrast measured, not eyeballed: text 4.5:1 (3:1 large), UI components and essential graphics 3:1 against adjacent colors, chart series distinguishable and labeled. Focus visible (2.4.7, AA) and focus not obscured (2.4.11, AA) are conformance requirements; the detailed focus appearance measures in 2.4.13 are AAA and are this pack's design target, including a 3:1 indicator contrast goal. State which level a focus finding belongs to. Check gradients/images behind text at worst point; add scrim/solid background. WCAG exempts incidental text, logotypes, and inactive components from contrast criteria; do not hide needed information in exempt text, and do not present APCA scores as WCAG conformance evidence.
- Dark mode contrast separately verified; pure black/white extremes can cause halation for some users, but contrast ratios still rule. Do not invert images/charts blindly.
- Forced colors (Windows High Contrast): test; borders, focus, selected states, and icons must survive. Use `forced-color-adjust` sparingly, system colors for custom controls, SVG `currentColor`.
- Text: relative units, user scaling to 200% resize and 400% zoom reflow, text-spacing bookmarklet test (line-height 1.5, paragraph spacing 2em, letter spacing 0.12em, word spacing 0.16em without clipping/overlap).
- Motion: `prefers-reduced-motion` removes parallax, auto-play, large translations; vestibular triggers (zooming, spinning, background movement) opt-in. Blinking/flashing limits absolute.
- Cognitive accessibility: plain language, consistent layout/help, clear headings, chunked content, progress in multi-step, undo/review, no time pressure, error messages that teach, icons with text labels, avoid memory-dependent tasks across screens (show summary, allow copy/paste, redundant entry rule).
- Low vision: no text in images, scalable vector icons, sufficient spacing, focus indicator thick/offset, content not lost at zoom, sticky elements do not consume viewport at zoom.

## 6. Accessibility testing program

### 6.1 Layers
1. **Design review:** contrast, target size, focus states, heading/label copy, error/empty states, motion, annotation of keyboard/announcement behavior in specs.
2. **Static/lint:** jsx-a11y or framework equivalents, eslint rules, template a11y checks (Svelte/Angular), HTML validation, duplicate ID checks.
3. **Automated runtime:** axe-core (via Playwright/component tests) on key pages and states (dialog open, menu open, error shown, empty, loading complete). Fail CI on new violations; baseline legacy with burn-down owner.
4. **Keyboard manual:** full task completion keyboard-only, focus visible/not obscured, order logical, traps, skip links, composite widgets.
5. **Screen reader manual:** NVDA+Firefox/Chrome, JAWS+Chrome, VoiceOver+Safari (macOS/iOS), TalkBack+Chrome Android for critical flows. Test tasks, not just page load: find, operate, error recovery, confirmation.
6. **Zoom/reflow/forced-colors/reduced-motion:** 200%/400%, 320px, text spacing, forced colors emulation + real Windows where possible.
7. **User testing:** people with disabilities in research for major flows; pay participants; do not treat one user as representing all.
8. **Audit:** periodic independent WCAG audit for public/regulated products; VPAT/ACR honesty, remediation roadmap with severity by user impact.

### 6.2 Writing a11y tests
```ts
// Playwright + axe: state-specific, not just initial load
test("checkout errors are accessible", async ({ page }) => {
  await page.goto("/checkout");
  await page.getByRole("button", { name: "Pay" }).click();
  await expect(page.getByRole("alert")).toContainText("2 fields need attention");
  await expect(page.getByLabel("Card number")).toHaveAttribute("aria-invalid", "true");
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  expect(results.violations).toEqual([]);
});
```
- Query by role/label in all tests; inaccessible UI then fails functional tests too.
- Verify the installed axe-core version's tags and default-enabled rules before trusting a scan: tag selection is cumulative across WCAG versions, and some rules (including the WCAG 2.2 target-size rule in recent versions) have shipped disabled by default. A scan configured with only `wcag22aa`, or run with defaults nobody inspected, can silently check almost nothing new. Record the axe version, tags, and disabled rules with the result.
- ARIA snapshot tests for component structure where stable and reviewed.
- Keyboard tests: Tab sequence for dialogs/menus, Escape returns focus, arrows in composites.
- Contrast cannot be fully automated over images/gradients; manual/design-token tests cover palette pairs.

### 6.3 Severity and triage
Blockers: task impossible by keyboard/SR, focus trap/loss, unlabeled essential controls, error not announced/identified, contrast unreadable, flashing. Fix before release.
Major: wrong role/state, heading/landmark confusion, target too small, focus obscured, timeout data loss.
Minor: redundant alt, suboptimal label wording, advisory technique misses.
Severity by user impact and task criticality, not by axe impact label alone.

## 7. Performance model: how browsers render

Critical rendering path: HTML parsed incrementally to DOM, CSS parsed to CSSOM (render-blocking), render tree, layout, paint, composite. JavaScript can block parsing (classic scripts), block rendering, and monopolize the main thread.

Pixel pipeline for updates: JavaScript -> Style -> Layout -> Paint -> Composite. Cheapest updates touch only composite (transform/opacity on promoted layers), then paint, then layout. Know what your change triggers; measure with DevTools Performance, Rendering panel, Layout Shift regions, paint flashing.

Main thread is the scarce resource on real devices: JS execution, style, layout, paint preparation, input handling, and framework rendering compete. Long tasks (>50ms) delay input and hurt INP. Compositor can scroll/animate transform/opacity independently when layers are set up correctly; excessive layers cost memory and raster time.

Network reality: latency dominates on mobile; bandwidth varies; TLS/TCP/QUIC setup, DNS, redirects, server TTFB, and third-party origins each add round trips. HTTP/2/3 multiplexing helps but does not repeal physics or server slowness.

## 8. Core Web Vitals deep rules

### 8.1 LCP (loading) <= 2.5s at p75
LCP element is usually hero image, headline text, or video poster. Identify it per template (field attribution/RUM, Lighthouse, DevTools), then optimize its path:
- Server/TTFB: fast HTML, cache, CDN edge, no redirect chains, streaming where appropriate, database/API waterfalls removed from critical path.
- Discovery: LCP resource in initial HTML, not injected by JS, not lazy-loaded, not hidden behind carousel/background-image without preload. `fetchpriority="high"` for LCP image, preload only when browser cannot discover early (CSS background, responsive variants with correct `imagesrcset`).
- Size: responsive sizes actually matching rendered size, modern format, compression quality tuned visually, no desktop hero served to phones.
- Render blocking: critical CSS inline or small, non-critical deferred; fonts not blocking text (swap, fallback metrics); JS deferred/async, no parser-blocking scripts in head without reason.
- Client rendering delay: hydration/framework boot before LCP paint means SSR/prerender or smaller JS. Measure element render delay vs resource load delay separately.

### 8.2 INP (responsiveness) <= 200ms at p75
INP covers input delay + processing + presentation delay for interactions across the visit. It is not simply the worst interaction: for pages with many interactions, roughly one highest-latency interaction is ignored for every 50 interactions, so a single outlier on a long session may not set the score, while repeated slow interactions will. Fixes:
- Break long tasks: yield to the main thread (`scheduler.yield` only behind feature detection with a `setTimeout` or equivalent fallback, because it is not available in every engine; chunked work, `requestIdleCallback` with a timeout for non-urgent work where supported, workers for heavy compute). Code that calls `scheduler.yield` unguarded breaks in browsers without it.
- Reduce handler work: update UI optimistically/minimally first, defer analytics/logging/heavy rendering, avoid synchronous layout reads after writes (forced reflow).
- Render less: state colocation, memoization after profiling, virtualize lists, avoid re-rendering whole page for keystroke (debounce expensive filtering, keep input uncontrolled/local where appropriate).
- Third parties: chat, ads, A/B, analytics scripts create long tasks and input delay. Budget, defer, facade, remove. Measure with third parties blocked vs enabled.
- DOM size: huge DOM slows style/layout/input. Paginate/virtualize, remove hidden duplicate mobile/desktop trees.
- Test interactions, not just load: type in search, open menu, add to cart, filter list, on throttled CPU and mid-range device profile.

### 8.3 CLS (visual stability) <= 0.1 at p75
- Reserve space: image/video/iframe dimensions or aspect-ratio, skeleton matching final size, min-height for dynamic regions, scrollbar gutter stable where shifts occur.
- Fonts: fallback metric matching (`size-adjust`, ascent/descent overrides), preload critical font, avoid late font swap shifting text blocks.
- Injected content: banners, cookie bars, ads, embeds, toasts must not push existing content. Overlay or reserve slot; ads with fixed slot sizes.
- CLS is the largest session window of layout shifts (shifts less than one second apart group into a window capped at five seconds), not the sum of every shift in the visit. Shifts within 500ms after a discrete user input such as a tap, click, or key press are excluded; scrolling is not such an input. Do not exploit the exclusion: a shift the user did not expect is a defect even when the metric does not count it. Animations use transform instead of layout properties; expanding accordions still need care for content below the fold of the interaction.
- Late data: numbers/badges/prices arriving and reflowing; reserve or design stable containers.
- Scroll anchoring and bfcache: back navigation restores position without shift; test.

### 8.4 Supporting metrics
TTFB, FCP, Total Blocking Time (lab proxy), long task count, JS bundle/execution, image weight, request count by priority, cache hit rate, error rate, conversion/task success. A metric without an owner and alert is decoration.

## 9. Resource optimization

### 9.1 JavaScript
- Budget initial JS per route (compressed and parsed/executed cost). Code-split routes and heavy features; lazy-load editors, charts, maps, 3D, PDF, admin tools.
- Tree-shaking requires ESM, side-effect discipline, importing named/small modules; verify bundle analyzer, check duplicate versions of libraries, replace heavy deps with platform APIs (Intl, URL, structuredClone, native dialog/popover) where support allows.
- Transpile to support policy only; modern browsers should not receive legacy polyfills. Differential serving or Baseline-targeted build.
- Defer non-critical JS, async independent third parties, modulepreload critical chunks only. Preload misuse steals bandwidth from LCP.
- Workers for CPU-heavy: parsing large files, image processing, search indexing, crypto. Transferables for large buffers; worker startup cost counted.
- Memory: leaks from listeners, timers, detached DOM, unbounded caches, subscriptions without cleanup. Long-session apps profile heap, test route change cycles.

### 9.2 CSS
- Critical CSS small; unused CSS removed (coverage analysis, design system discipline); component CSS split with routes where framework supports.
- Selector performance is rarely the bottleneck; huge style recalculation from DOM size, frequent class toggles on root, and expensive properties (blur, shadow on large areas) are. Measure style/layout time in trace.
- `content-visibility: auto` with `contain-intrinsic-size` for long off-screen sections; containment for independent widgets. Test find-in-page, anchor scrolling, accessibility tree behavior.
- Avoid `@import` chains in CSS (serial requests). Bundle or link directly.

### 9.3 Images, video, fonts, icons
- Images: AVIF/WebP with fallback where needed, quality by content, srcset/sizes correct, CDN resizing, lazy below fold, decoding async, dimensions always. SVG for icons/logos, optimized, sprite/inline/component strategy by cache and styling needs; icon fonts discouraged (accessibility, rendering, single-color limits).
- Video: poster, preload metadata/none below fold, adaptive streaming for long video, no autoplay hero video on mobile/data-saver, captions, reduced-motion/data alternatives.
- Fonts: max families/weights with purpose, subset unicode ranges, WOFF2, preload 1-2 critical faces max, `font-display: swap/optional`, fallback stack tuned, variable font when it truly reduces bytes. Self-host vs CDN decided by privacy/cache/CSP, measured.
- Third-party embeds: facade (click-to-load) for video/maps/chat/social; reserve dimensions; consent-gated where required.

### 9.4 Network and caching
- Hashed static assets: `Cache-Control: public, max-age=31536000, immutable`. HTML: no-cache/revalidate or short TTL with stale-while-revalidate by content type. API caching explicit per endpoint, private data never shared-cached.
- Compression Brotli/gzip for text; images already compressed. HTTP/2/3, TLS session resumption, OCSP stapling, CDN for static and cacheable HTML, origin shield where useful.
- Resource hints sparingly: `preconnect` to 1-3 critical origins, `dns-prefetch` for later third parties, `preload` only critical and used within seconds, `prefetch` for likely next navigation respecting data-saver, prerender speculation rules only with measured benefit and privacy review.
- Redirects: zero in critical path; http->https, www, trailing slash, locale, and campaign redirects consolidated server-side.
- Service workers/PWA: cache strategy per resource type, update flow that does not strand users on old HTML with new assets, offline fallback honest, storage quota handling, unregister/kill-switch plan. A bad service worker is a persistent outage.

## 10. Rendering and interaction performance

- Lists: virtualize beyond ~100 complex rows (windowing with accessible semantics), pagination for data tasks, `content-visibility` for simpler long pages. Keys stable, row components memoized/isolated where framework needs.
- Tables/grids: column virtualization for wide data, avoid rendering thousands of cells, sticky headers without layout thrash.
- Animation: transform/opacity, `will-change` sparingly and removed after, rAF for JS-driven motion with delta time, pause off-screen/hidden tab, reduced motion respected, 60fps target means ~16ms frame budget including browser work.
- Scroll: passive listeners, IntersectionObserver over scroll handlers, avoid scroll-linked layout reads, sticky elements composited, parallax only with budget and reduced-motion off.
- Input: keystroke path minimal; search/filter debounced with cancellation and stale-result guard; large state updates transitioned/deferred so typing stays responsive.
- Layout thrash: batch reads then writes; cache measurements; ResizeObserver over resize polling; avoid synchronous forced layout in loops.
- Hydration: partial/islands/lazy hydration, server components, streaming, resumability where framework offers; measure hydration time and INP during load (early clicks queued/lost is a UX bug).
- BFCache: pages eligible (no unload handlers, correct cache headers), state restored on back, test analytics/auth on pageshow persisted.

## 11. Performance budgets and governance

Example starting budgets (tune by product, device, market; document rationale):
```text
Route JS (initial, compressed):   <= 150-250 KB app, less for content pages
Route CSS (compressed):           <= 50 KB
LCP image:                        <= 150 KB mobile variant target
Fonts (initial):                  <= 100 KB, <= 2 families
Third-party JS:                   <= 50 KB and named owner per script
LCP p75 mobile:                   <= 2.5s   INP p75: <= 200ms   CLS p75: <= 0.1
Long tasks on load:               minimized, none > 200ms without exception
```
- CI: bundle size diff on PR, Lighthouse CI (median of runs, throttled, key routes), image/font checks, third-party inventory diff.
- Field: RUM with web-vitals attribution (LCP element, INP target/timing, CLS sources), segmented by route template, device class, connection, geography, release. Alerts on regression by release, not only absolute threshold.
- Performance review for: new dependency, new third party, hero/media change, framework upgrade, tag manager change, A/B test scripts.
- Exceptions expire. "Temporary" 800KB widget with no owner becomes permanent tax on every user.

## 12. Visual regression testing

Purpose: catch unintended visual change in components and key states. It complements, never replaces, functional/a11y tests.

Rules:
- Scope small and valuable: design system components (all variants/states), key page templates, critical flows' screens. Hundreds of full-page screenshots create noise and slow CI.
- Determinism: fixed viewport/device scale, seeded data, frozen clock, animations disabled/reduced motion, fonts loaded and pinned, same OS/browser/container for baselines and CI, mask dynamic regions (timestamps, avatars, ads), stable network mocks.
- Tolerance: start strict, small pixel ratio allowance for antialiasing; never raise tolerance to hide real change. Review diffs as images in PR; baseline update is a deliberate commit with explanation.
- States captured: hover/focus where feasible, error, empty, loading skeleton, dark mode, RTL, narrow/wide, zoom/reflow spot checks. Focus indicator regression is an a11y bug visual tests can catch.
- Tools: Playwright screenshots, Storybook + Chromatic/Argos/Percy-type services, framework component testing. Choose by privacy, cost, CI speed; screenshots may contain sensitive data, use synthetic data.
- Flake policy: visual flake investigated (animation, font, race), not auto-retried into green. Quarantine with owner/expiry.

## 13. Combined audit workflow

When asked to audit a page/app:
1. Define templates/routes, devices, browsers, AT combos, budgets, WCAG target.
2. Field data first: CrUX/RUM p75 by template/device; identify worst templates by traffic x pain.
3. Lab traces: throttled mobile, LCP element/path, long tasks, CLS sources, network waterfall, bundle analysis, third-party cost.
4. Accessibility pass: automated axe, keyboard task walk, screen reader task walk, zoom/reflow, contrast sampling, focus/obscured checks, forms/errors, dialogs/menus/widgets inventory against APG.
5. Findings ranked by user impact x frequency x fix cost, each with evidence (trace, screenshot, criterion, metric), reproduction, fix pattern, and verification method.
6. Fix in order: blockers (task impossible), LCP/INP/CLS structural causes, semantics/focus, then polish. Re-measure same conditions.
7. Guardrails: CI gates, budgets, tests, RUM alerts so regressions are caught before users report them.
8. Report honestly: what was tested, what was not (devices, AT, routes, authenticated states), residual risk, and next steps. Never claim full WCAG conformance from automated scan or Lighthouse score.

## 14. Anti-patterns

Accessibility:
- Overlay widget as compliance; aria-label on everything; role=button divs; positive tabindex; focus outline none; placeholder labels; color-only errors; hover-only menus; modal without trap/return; toast-only confirmation; autoplay carousel; disabled buttons with no explanation where enablement criteria are hidden; CAPTCHA without alternative; session timeout losing work.

Performance:
- Lazy LCP image; preload everything; giant hero video; uncompressed/unresized images; webfont with 12 weights; third-party tag soup; client-only rendering for content pages; hydration of static content; memoizing without profiling; virtualizing 20 rows; service worker caching HTML forever; Lighthouse 100 on desktop claimed as user experience.

Both:
- Testing only on fast laptop, large monitor, mouse, English, light mode, empty database, and perfect network. That is not the user base.

## 15. Review checklist

**Accessibility**
- [ ] Native semantics, landmarks/headings, names/labels, alt/captions correct.
- [ ] Keyboard complete, focus visible/not obscured, order logical, dialogs/menus APG-conformant.
- [ ] Contrast, target size, zoom/reflow, text spacing, forced colors, reduced motion pass.
- [ ] Errors identified/suggested/announced, input preserved, redundant entry avoided, auth accessible.
- [ ] Live regions/status correct, route change focus/title handled, language set.
- [ ] Automated axe clean for states tested; manual keyboard + SR smoke done or explicitly not done.

**Performance**
- [ ] LCP element identified, discovered early, sized/prioritized, not lazy; TTFB path clean.
- [ ] INP interactions tested throttled; long tasks broken; third parties budgeted.
- [ ] CLS space reserved for media/ads/fonts/dynamic content.
- [ ] Bundle diff known; code-split/lazy heavy features; images/fonts optimized.
- [ ] Cache headers, compression, hints, redirects correct.
- [ ] Field metric or lab trace evidence attached; budget gate passes or exception documented.

## 16. Definition of done

Done means: WCAG 2.2 AA criteria for the changed surface verified by automated + keyboard + spot SR checks (or gaps stated), focus/contrast/motion/zoom behavior correct, Core Web Vitals budget respected in lab and no known field regression, visual diffs reviewed, and guardrails (tests/budgets/alerts) updated so the fix stays fixed.

## 17. Sources and further reading

Synthesized from authoritative sources; consult originals for normative detail. Full research notes: `../../research/frontend-engineering.md` in this repository.

- W3C WCAG 2.2 — https://www.w3.org/TR/2023/REC-WCAG22-20231005/
- W3C ARIA Authoring Practices Guide — https://www.w3.org/WAI/ARIA/apg/
- WHATWG HTML Living Standard — https://html.spec.whatwg.org/dev/semantics.html
- web.dev Web Vitals — https://web.dev/articles/vitals
- OWASP Content Security Policy Cheat Sheet — https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
- Inclusive Components, Heydon Pickering — https://www.smashingmagazine.com/printed-books/inclusive-components/
- High Performance Browser Networking, Ilya Grigorik (ISBN 9781449344764)
- axe-core, Deque Labs — https://github.com/dequelabs/axe-core
