---
name: frontend-visual-design
description: Use when designing, building, reviewing, or fixing any frontend visual interface — websites, landing pages, dashboards, apps, components, design systems, typography, color, layout, copy presentation, icons, imagery, data visualization, dark mode, responsive design — especially to produce beautiful simple design with no AI slop in words, color, or composition.
license: MIT
---

# Frontend Visual Design — Senior Rules

## Canonical ownership and cross-references

This skill owns visual judgment: copy specificity, palette and type derivation, composition, hierarchy, component appearance and states, imagery, and data-visualization design. It does not own the normative accessibility thresholds, the implementation architecture, or motion timing.

- Load [accessibility-and-web-performance](../accessibility-and-web-performance/SKILL.md) for WCAG criteria, keyboard and focus behavior, ARIA patterns, and Core Web Vitals. If a summary here conflicts with that skill on a threshold or criterion level, that skill wins.
- Load [frontend-engineering](../frontend-engineering/SKILL.md) for semantic implementation, state, forms behavior, routing, TypeScript, and tests.
- Load [animation-2d-3d-4d](../animation-2d-3d-4d/SKILL.md) for duration, easing, choreography, 2D/3D rendering, and time-based design. If a duration here conflicts with that skill, that skill wins.
- Summaries of another skill's rules in this file are reminders at the point of design, not a second source of truth. Do not copy them into a project as a substitute for loading the owning skill.

If a sibling skill named here was not installed alongside this one, do not invent its contents or follow a dead link: apply the summary rules in this file, state that the owning skill is missing, and ask for it when the task turns on its detail.

## Prime directive

Beautiful simple design is not empty design. It is design where every visible decision can be explained from the product, the audience, the content, the task, the brand, or a real constraint. If you cannot explain a color, a word, a card, a gradient, a radius, a shadow, an icon, or a section in one plain sentence tied to those inputs, delete it or replace it.

You are not decorating a rectangle. You are making information findable, actions obvious, state legible, and trust earned. Taste is the residue of correct decisions repeated consistently.

Hard order of operations, never reversed:

1. Understand the job, audience, content, and constraints.
2. Write real words.
3. Establish hierarchy and layout with type, space, and alignment.
4. Derive color from meaning, brand, material, and accessibility.
5. Add imagery, iconography, motion, and ornament only where they carry information or earned character.
6. Test with real content, real viewports, keyboard, zoom, reduced motion, and ugly data.

If a design only looks good with fake names, short headlines, perfect photos, and three identical cards, it does not look good. It is a mockup of a design.

## Trigger and workflow

Use this skill before writing frontend code for any new screen, and during review of any existing screen. Do not start with a component library theme, a Tailwind palette, or a remembered landing-page template.

### Step 1 — Extract the brief before pixels

Write down, even if only in your working notes:

- Product in one sentence: who it helps, to do what, instead of what.
- Primary user and their literacy, device, context, time pressure, and risk. A nurse at 3 a.m., a trader, a child, a farmer on a cheap Android phone, and a designer on a 4K monitor need different interfaces.
- The one primary task per screen, the secondary tasks, and what must never happen.
- Real content inventory: longest names, largest numbers, empty states, error states, translated strings 40% longer, right-to-left text, missing images, slow data.
- Brand facts that actually exist: logo, legal colors, typeface license, photography style, voice, history, physical material, place, culture. Invented brand values are not facts.
- Constraints: platform conventions, accessibility target, performance budget, browser/device support, offline, print, legal copy, localization.
- Success evidence: task completion, comprehension, conversion with honest copy, error rate — not "looks modern."

If these are unknown, state your assumptions explicitly and design so assumptions are easy to change: tokens, real component boundaries, no baked-in fake copy in images.

### Step 2 — Content first, in plain words

Draft the actual headings, labels, buttons, empty states, and errors before layout. Layout serves words; words are not filler poured into boxes.

### Step 3 — Structure in grayscale

Build hierarchy with size, weight, spacing, alignment, and rules/borders first. If hierarchy collapses without color, color was hiding a structural failure. Squint test: blurred, you should still see what matters first, second, third.

### Step 4 — System, then screens

Define tokens and component states once. Then compose screens. Never style one screen as a snowflake and hope a system emerges.

### Step 5 — Stress and review gates

Run the checklists at the end. Fix failures in structure before polishing surfaces.

## The anti-AI-slop law

AI slop is recognizable because it is averaged: averaged words, averaged colors, averaged composition, averaged components. The cure is specificity. Every choice must be traceable to this product and no other.

### Banned by default — words and copy

Never ship these unless the user explicitly supplied them or they are literally true and specific:

- Buzzword fog: "seamless", "supercharge", "unlock", "elevate", "revolutionize", "game-changing", "cutting-edge", "next-generation", "world-class", "robust solutions", "empower", "delightful experiences", "harness the power of", "in today's fast-paced world", "take it to the next level", "all-in-one platform", "effortlessly", "simply", "just" (when the task is not simple).
- Empty superlatives without evidence: "the best", "the ultimate", "the perfect", "stunning", "beautiful" as a claim instead of a shown fact.
- Lorem-like marketing copy: three benefits that could describe any product ("Fast. Secure. Scalable."), invented metrics ("10x faster", "99.9% satisfaction", "trusted by thousands") with no source, fake testimonials, fake logos, fake ratings, fake user counts.
- Headlines that say nothing: "Welcome to the future of X", "Your journey starts here", "Everything you need, all in one place", "Built for modern teams."
- Button labels that hide the action: "Get started" when the action is "Create account", "Learn more" repeated five times, "Submit", "Click here", "Explore" with no object.
- Microcopy that blames or baffles: "Invalid input", "Something went wrong", "Oops!", "Are you sure?" with no consequence stated.
- Emoji as icons, emoji as bullet points, emoji in headings to fake friendliness. Emoji render differently per platform, are announced by name by many screen readers (turning a label into a spoken list of picture names), and signal template. Use them only when the product's real voice and audience use them, sparingly, never as functional iconography.
- Exclamation-mark inflation. One per page is already a decision. Zero is usually better.
- Title Case Every Heading Because It Looks Designed. Use sentence case for interface text unless brand or language rules say otherwise; it matches how people write and scan ordinary sentences, and it keeps proper nouns distinguishable.
- ALL-CAPS paragraphs, tracked-out tiny labels everywhere, and eyebrow labels ("FEATURES", "OUR SOLUTION") above every heading as decoration.

Replacement method — the specificity test:

1. Name the concrete thing: the file, the fee, the minute, the person, the place, the limit.
2. Use the user's words for their task, not the company's words for its org chart.
3. Put the verb and object in every action: "Download invoice (PDF, 212 KB)", "Delete 3 drafts", "Book Tuesday 9:40".
4. State price, time, and consequence near the decision, not in a footnote.
5. If a sentence could be pasted onto a competitor's site unchanged, rewrite it until it cannot.

Good vs bad:

- Bad: "Unlock seamless productivity for modern teams." Good: "Assign a task, set a due date, and see who is blocked — without opening another app."
- Bad: "Revolutionary AI-powered analytics." Good: "See which products sold yesterday, by store, updated every hour."
- Bad: "Get started today!" Good: "Create a free account — no card required."
- Bad: "Oops! Something went wrong." Good: "We could not save your changes. Your draft is still here. Try again, or copy it before leaving."
- Bad: "Trusted by industry leaders." Good: name real customers with permission, or delete the claim.

### Banned by default — color

Never use these as a default. Each needs a written reason tied to brand, content, or material:

- Purple-to-blue linear gradients, indigo/violet primary buttons on dark navy, cyan-magenta glows. This is the single most recognizable generated palette. If the brand is not actually purple, you are wearing someone else's clothes.
- Gradient blobs, aurora meshes, blurred color orbs behind heroes, gradient text on headings, gradient borders on every card.
- Glassmorphism by default: frosted translucent cards over busy backgrounds. It destroys contrast, costs GPU paint, and usually exists to hide that there is no layout. Use translucency only for real layering over content that must remain partly visible, with a tested contrast floor and a reduced-transparency fallback.
- Neon on near-black for ordinary products (banking, health, education, tools) to fake "premium tech."
- Rainbow category colors where categories have no color meaning.
- Gray text so light it fails contrast because it "looks elegant." Elegance that cannot be read is failure.
- Pure black `#000` large surfaces with pure white text as a default dark mode, and pure white with pure black as a default light mode, without considering halation, brand, and context. Near-black and off-white derived from the palette usually read better — but measure contrast, do not vibes it.
- Default framework palettes shipped untouched (stock Tailwind blue/gray, stock Material purple) when the product has its own identity. Defaults are starting points for prototypes, not a brand.

### Banned by default — composition and components

- The stock landing page: centered hero, pill badge ("New: v2.0"), huge gradient headline, two buttons, logo strip, three feature cards with icons, testimonial grid, pricing three tiers with middle highlighted, FAQ accordion, giant CTA, footer. Any one element may be right. The full sequence unexamined is a template, not a design.
- Random rounded cards: everything in a `border-radius: 16-24px` card with soft shadow, including things that are not objects (paragraphs, lists, table rows). A card must mean "this is one thing you can act on or compare." If removing the card border loses nothing, remove it.
- Bento grids as decoration, cells filled with filler stats.
- Icon-in-a-colored-circle above every feature heading.
- Stock-photo people pointing at laptops, abstract 3D chrome shapes, floating dashboard screenshots tilted in perspective with glow.
- Center-aligning everything. Centered text is for short standalone lines. Reading text is start-aligned.
- Equal-weight everything: same size headings, same cards, same buttons, so nothing is primary.
- Decorative charts with invented data, sparklines that encode nothing.
- Fake browser chrome, fake phone frames, fake code windows as hero art when the real product could be shown.
- Hover effects that move layout, scale text, or hide essential actions until hover. Touch and keyboard users exist.
- Scroll-jacking, parallax on text, auto-playing carousels, marquees of logos.
- Modals for content that deserves a page, toasts for errors that need action, tooltips carrying essential information.

The exception rule: a banned pattern may be used when you can state, in writing, why this product, this audience, and this content require it, and it passes accessibility and performance gates. "It looks modern" is not a reason. "Our brand color is violet, sampled from the physical product, and the gradient maps elevation in the data" is a reason.

## Deriving design from the product

### Palette derivation method

1. Start from a source that belongs to the product: physical material (paper, steel, soil, film, fabric), place (coast, desert, forest, city), existing brand mark, data semantics, cultural context, or the imagery the product actually contains.
2. Choose one dominant neutral family first. Most of the interface is neutral. Pick its temperature deliberately: warm neutrals for human/editorial, cool neutrals for clinical/technical, true neutral when content supplies color.
3. Choose one primary action color. It means "do this" and almost nothing else. If everything is primary, nothing is.
4. Add semantic colors only with fixed meanings: danger, warning, success, info. Never reuse them decoratively.
5. Add a secondary/accent only if a second meaning exists (selection vs action, data series, brand counterpoint). Accent is a spice measured in drops, not a second main course.
6. Build ramps in a perceptual space (OKLCH) by stepping lightness while controlling chroma, then verify every text/background pair against WCAG contrast. HSL lightness is not perceptual; equal HSL steps look unequal and blue/yellow behave wildly differently.
7. Test the palette in grayscale, in color-vision-deficiency simulation, on a cheap screen in sunlight, and printed if print matters.
8. Write the rationale in the design tokens file as a comment: where each color came from and what it means. Future editors must not re-randomize it.

Proportion discipline: roughly, neutrals carry the surface, ink carries text, primary appears at decision points, semantics appear at state changes. If a screenshot is mostly saturated color, the hierarchy is shouting.

### Typography derivation method

1. Choose type for voice and task: editorial serif for long reading and authority, humanist sans for friendly tools, grotesque for neutral systems, mono for data/code/precision — or one family used well. Two families maximum unless a third is data/code. One excellent family beats three mediocre ones.
2. Check real language coverage, weights actually needed, tabular figures for numbers, and license/performance cost before falling in love.
3. Build a scale with a ratio (for example 1.125 for dense tools, 1.25 for marketing, 1.333 for editorial) from a base that respects user settings. Use roles, not arbitrary sizes: display, headline, title, body, label, caption, data.
4. Body text: start at 16px equivalent on web, line-height about 1.5 for paragraphs, measure about 45-75 characters. Dense data tools may go smaller for secondary data, never for primary reading or actions.
5. Headings: tighter line-height (1.05-1.25), slight negative tracking at large sizes, no faux bold, no stretching.
6. Use weight and space for hierarchy before using color or size extremes. Two to three weights are usually enough.
7. Numbers that change or align in columns use tabular figures. Prices, times, and measurements align on the decimal or unit.
8. Never set text in images. Never use light weights (300 and below) for body or small text. Never justify body text on narrow measures. Avoid widows/orphans in headings by editing words first, then `text-wrap: balance` where supported.
9. Respect user font-size settings: relative units, no fixed-height text containers, layout survives 200% zoom and 400% reflow without horizontal scrolling for reading content.

### Layout derivation method

1. Layout follows task order: what is read first, decided second, acted on third. Put the primary action where the eye ends, not where a template puts a button.
2. Use a spacing scale (4/8 base is a good default) and apply it without exception. Related things closer than unrelated things — proximity is the strongest grouping signal, stronger than boxes.
3. Align to few edges. Every extra alignment edge is visual noise. Optical alignment beats mathematical alignment for icons, punctuation, and round shapes.
4. Whitespace is structure, not leftover. Space around a thing says it matters. Crowding everything to "use the space" destroys hierarchy.
5. Choose density by task: scanning/monitoring tools are dense with clear rows; reading/decision pages are airy. Density is a feature when users compare many items; it is a bug when users must understand one thing.
6. Responsive means re-prioritizing, not shrinking. Decide what moves, stacks, hides behind disclosure, or becomes a bottom action on small screens. Test at 320px, at large text, and in landscape phones.
7. Breakpoints come from content breaking, not device names. Add a breakpoint where the layout actually fails.
8. Sticky elements must earn their permanent rent: primary action, context header, or navigation. Never let sticky bars cover focused elements or most of a small viewport.

## Visual hierarchy rules

- One primary focal point per view. If two things compete, demote one.
- Hierarchy levers in order of preference: position, size, weight, spacing, contrast, color, containment. Use the fewest levers that make rank obvious; using all levers on everything flattens rank.
- Gestalt discipline: proximity groups, similarity classifies, common region contains, continuity guides, figure-ground separates. Do not fight perception; perception always wins.
- Signifiers over decoration: if it looks clickable it must be clickable; if it is clickable it must look it, without hover. Links in text are distinguishable by more than color (underline is the honest default).
- Consistency is a feature: same action, same label, same place, same look. Novelty budget is spent on the product's core value, not on reinventing buttons.
- Recognition over recall: show options, recent items, and current state. Do not make users remember codes, previous screens, or hidden gestures.
- Fitts and target rules: frequent and destructive-adjacent actions get size and distance respect. Pointer targets at least 24x24 CSS px (WCAG 2.2 AA minimum, with its spacing and inline exceptions), design touch targets at 44x44 CSS px by default (the WCAG AAA size and Apple's general button guidance), and use 48x48 where the platform is Android/Material or the action is primary, frequent, or destructive-adjacent. The visible glyph may be smaller than the hit area; the hit area is what counts.
- Hick discipline: more choices, slower decisions. Group, stage, or default choices; do not present twelve equal options and call it freedom.

## Color rules — hard

- WCAG 2.2 AA is the floor: normal text contrast at least 4.5:1, large text (about 24px regular or 18.66px bold and up) at least 3:1, meaningful non-text cues (input borders that identify the field, focus indicators, essential icons, chart lines) at least 3:1 against adjacent colors. Ratios are not rounded up: 4.49:1 fails.
- Placeholder text that conveys information is text and must meet the same ratio in this pack's design floor, or it is removed in favor of a real label and hint. Do not argue about whether a given placeholder is legally incidental; if a user needs to read it, it needs contrast, and it still disappears while typing, so it is never the label.
- Color is never the only carrier of meaning. Error = color + icon + words. Selected = color + shape/weight/check. Chart series = color + label/pattern/position.
- Test every pair actually used, in every theme, including text on tinted surfaces, hover/focus/selected states, and text over images/gradients at the worst point of the background, not the average. WCAG contrast criteria exempt incidental text, logotypes, and text in inactive components; that exemption is a legal floor, not a design goal. If a disabled control carries information the user needs (why it is disabled, what unlocks it), put that information in adjacent enabled text instead of relying on low-contrast disabled text.
- Dark mode is a redesign, not an inversion: raise surface lightness for elevation instead of heavier shadows, desaturate large saturated areas, re-check every contrast pair, keep semantic meanings identical, respect `prefers-color-scheme` and user override, avoid pure-black smearing on OLED for scrolling text where relevant.
- Forced-colors mode (Windows High Contrast) must not break meaning: use system color keywords where appropriate, keep borders/outlines that survive, never encode state only in background color or shadow.
- Data color: sequential scales vary lightness monotonically; diverging scales have a meaningful midpoint; categorical palettes are distinguishable under color-vision deficiency and in grayscale print; never rainbow/jet for quantitative data.
- Brand color that fails contrast for text becomes a surface/accent color with dark or light text on it, or a darker/lighter text variant. Brand does not override legibility.
- OKLCH is an authoring space, not a contrast guarantee and not a display gamut. Equal OKLCH lightness steps do not produce equal WCAG contrast ratios, and high-chroma OKLCH values can fall outside sRGB (and sometimes outside Display P3), where the browser gamut-maps them and the rendered color differs from the authored one. Author a deliberate sRGB-safe palette first, verify contrast on the rendered sRGB values, and treat wider-gamut chroma as progressive enhancement behind a gamut media query with the sRGB value as fallback.
- APCA or any other perceptual contrast score may be used as a second opinion, especially for light text on dark surfaces. It is not a substitute for the WCAG 2.2 ratio and never supports a WCAG conformance claim. A pair that passes APCA and fails 4.5:1 fails.
- Color-vision-deficiency simulation is a screening tool, not proof. Simulators model common deficiencies under assumed conditions; they do not replace redundant encoding (words, icons, position, pattern) or testing with people who have color-vision deficiency.

## Typography rules — hard

- Semantic heading order matches visual order. A page normally has one primary `h1` naming its purpose; that is a clarity convention, not a WCAG rule, and embedded or syndicated content can legitimately contain its own headings. What is not negotiable: headings describe the outline, levels are not skipped to get a font size, and visual rank matches structural rank. Change the style, keep the structure.
- Labels are always visible for form fields. Placeholder is not a label.
- Links describe destination: "2026 price list (PDF)" not "click here" or a bare URL in interface text.
- Truncation only with a way to see the full text, and never for primary actions, errors, or legal meaning. Prefer wrapping and layout change.
- Hyphenation and language attributes are set correctly; numbers, dates, and units follow locale.
- Font loading must not cause invisible text or layout shift: `font-display: swap` or optional with metric-matched fallback, subsetting, preload only the critical face. A beautiful font that shifts layout is a performance bug wearing a costume.

## Components and states

Every interactive component is designed in all states before it is coded: default, hover, focus-visible, active, selected, disabled, loading, error, success, empty, and read-only where relevant. A component designed only in its happy state is half designed.

- Buttons: one primary per view or dialog. Verb-object labels. Destructive actions are visually distinct and confirm with consequence, or better, offer undo. Loading state prevents double-submit and says what is happening.
- Forms: one column by default, labels above fields, hints before errors, errors in words next to the field plus a summary for long forms, input types and autocomplete attributes correct, never clear user input on error, validate on submit first, then re-validate a field as the user fixes it; do not error on first keystroke or on blur before the user has had a fair chance to complete the field, and never with red shouting (behavior contract in frontend-engineering).
- Tables: header row, aligned numbers, sticky header for long tables, row actions discoverable, sorting state announced, empty and loading states, responsive strategy chosen (scroll region with affordance, priority columns, or card transformation that preserves comparison where comparison is the task).
- Navigation: current location is obvious, depth is shallow, back works as users expect, menus do not hide primary tasks, search is present when the corpus is large.
- Dialogs: only for decisions that must interrupt. Focus moves in, is trapped, returns on close. Esc closes non-destructive dialogs. Title states the decision.
- Toasts/snackbars: confirmations only, never the sole record of an error or a required action. They do not steal focus and they persist long enough to read.
- Empty states teach the next action with real words and one clear action. No sad-robot illustration as a substitute for guidance.
- Loading: skeletons only when layout is known and stable; otherwise honest progress. Never fake progress bars. Content must not jump when data arrives (reserve space, aspect ratios).
- Icons: one coherent set, consistent stroke/grid/optical size, paired with labels for anything not universally understood. Decorative icons are hidden from assistive tech; meaningful icons have accessible names. No emoji icons. No mixing filled, outline, duotone, and 3D icons in one interface.
- Imagery: real product, real people with consent, real place, or purposeful diagram. AI-generated or stock imagery must never impersonate the actual product, actual customers, actual staff, actual results, or a real place the product claims to show; label illustrative imagery where a reasonable user could mistake it for evidence. Alt text conveys function/content, decorative images have empty alt. Images have dimensions/aspect ratio reserved, responsive sources, and are not text containers.

## Design systems and tokens

- Tokens are semantic, not raw: `--color-text-primary`, `--color-surface-raised`, `--color-action-primary`, `--space-inset-md`, `--radius-control`. Raw palette values live one layer below and are not used directly in components.
- Every foreground token names its background partner. A color without a tested pair is unfinished.
- Scale tokens exist for space, type, radius, elevation, motion duration/easing, and z-index layers. Magic numbers in components are review failures.
- Radius is a system: controls, containers, and media may differ, but by rule, not by mood. Sharp systems and soft systems are both valid; random radius is not.
- Elevation is a system: tonal surface steps and/or shadows with consistent light direction. Shadow is not confetti; if everything floats, nothing does.
- Document component anatomy, states, do/don't, and accessibility notes where the component lives. A design system without usage rules is a sticker sheet.
- Version and deprecate tokens/components; do not silently change meanings.

## Data visualization design

- Choose encoding by perceptual accuracy: position on a common scale first, then length, then angle/slope, then area, then color saturation/hue last for quantity. Bars and dots beat pies and bubbles for comparison.
- Title states the takeaway or the measure honestly; axes are labeled with units; zero baseline for bar lengths; truncated axes only with clear signaling and a reason.
- Direct-label series where possible instead of legend hunting. Gridlines are faint servants, not the main event. Chartjunk — 3D pies, bevels, drop shadows, decorative icons in plots — is banned.
- Every chart has a text alternative: summary sentence, data table, or accessible description with the key values. Color-blind-safe palettes and pattern/label redundancy are mandatory.
- Show uncertainty and provenance where they affect the reading: sample size, time range and timezone, aggregation method, missing-data gaps shown as gaps, and error bars or ranges when the data has them. A precise-looking line through noisy or sparse data is a false claim.
- Log scales, indexed scales, dual axes, and truncated axes are labeled in words a non-specialist can parse, with the reason. Never interpolate across a gap, a category change, or a definition change without marking the interpolation as invented.
- Do not sort, bin, smooth, or cherry-pick a time range in a way that reverses the conclusion the full data supports. If a different reasonable window changes the story, show that sensitivity instead of hiding it.
- Interaction (tooltip, filter, brush) enhances but never gates the core reading. Keyboard and touch equivalents exist.

## Accessibility — non-negotiable

Design to WCAG 2.2 AA minimum; AAA contrast where reading is the product.

- Keyboard: everything operable, visible focus not obscured by sticky UI, logical order, skip links for repeated navigation, no keyboard traps.
- Focus indicator is designed, thick enough, and contrasting in every theme. Removing outlines without replacement is a defect, not a style.
- Touch/pointer: target size and spacing rules above; dragging has a single-pointer alternative unless dragging is essential.
- Motion: honor `prefers-reduced-motion`; no flashing content that risks seizures; auto-moving content can be paused/stopped/hidden.
- Text: resizable to 200% without loss, reflow at narrow widths, spacing overrides do not clip.
- Language, headings, landmarks, labels, and error identification are part of visual design because they are part of the interface, seen or heard.
- Authentication and forms do not demand memory/cognitive tests without alternatives; redundant entry is avoided.

## Performance as design

- Budget first paint and interaction: critical CSS, optimized images, few font files, no layout shift from late media/ads/embeds.
- Every visual effect has a cost line: blur, shadow, gradient, animation, webfont, image weight. Spend where users look; cut where they do not.
- Test on a mid-range Android phone on throttled network, not only on a flagship over fiber.

## Anti-slop audit procedure — enforcement, not taste

A banned-words list is easy to game with synonyms. Enforce specificity with an audit an AI cannot pass by swapping vocabulary:

1. Provenance ledger. For every headline claim, metric, testimonial, logo, price, rating, image, and named customer, record the source, owner, and date verified. No source means the element is deleted or rewritten as a plain description of what the product does. Invented proof is the most serious slop because it is also deception.
2. Competitor swap test. Replace the product name and logo with a competitor's. Any sentence, section, or visual that still works unchanged is generic; rewrite it from this product's facts or cut it.
3. Decoration removal test. Remove gradients, blobs, glass, glow, shadows, cards, icons, and animation one layer at a time. If hierarchy and meaning survive, the layer was decoration and stays removed unless it carries brand or information that can be stated in one sentence.
4. Synonym sweep. Search the copy for the banned list and its cousins (streamline, optimize your workflow, powerful yet simple, designed for teams of all sizes, and similar fog). The test is not the word; it is whether the sentence names a concrete thing, number, limit, or consequence.
5. Typography slop sweep. A default font stack or a fashionable geometric sans shipped untouched, oversized display type with tight tracking on every page, tracked-out uppercase eyebrows over every heading, and light-weight gray body text are template signals even when the words are specific. Type choices need the same written derivation as color: voice, language coverage, tabular figures, license, and performance cost.
6. Layout slop sweep. Centered hero plus two buttons plus logo strip plus three icon cards plus testimonial grid plus three pricing tiers is a composition that must be re-derived from the content, not assembled. If the sections could be reordered without loss, they are filler sections.
7. Real-content screenshot test. Review screenshots filled with the longest real names, largest numbers, empty states, errors, missing images, and translated strings. A design reviewed only with short fake content has not been reviewed.
8. Exception log. Every banned pattern kept needs a written reason tied to product, audience, content, or material, recorded with the design tokens or in the pull request. An exception without a log entry is treated as slop in review.

## Trust, dark patterns, and honest persuasion

Beautiful simple design never manipulates. The following are defects, not growth tactics:

- No confirmshaming decline labels, disguised ads, fake countdowns or scarcity, pre-checked consent or add-ons, drip pricing, hidden fees, forced continuity without clear reminder, or cancellation that is materially harder than signup.
- Accept and decline, subscribe and cancel, share and do-not-share get comparable prominence and comparable step counts. Asymmetry at a money or data decision is a review failure.
- Defaults are chosen for the user's interest and stated plainly. Consent is specific, revocable, and never bundled into an unrelated action.
- Price, renewal, trial conversion, data use, and destructive consequences appear before the commitment, in the same visual weight as the offer, not in footnotes.
- Social proof, urgency, and popularity claims follow the provenance ledger above. If the number cannot be sourced and dated, it does not ship.

## Validation with people, not only gates

Checklists catch known failures; they do not prove the design works.

- Test the primary task with representative users, including at least one person using keyboard only, zoom, or a screen reader for critical flows, before calling a design done. Watch where they hesitate; hesitation is data.
- Measure task completion, errors, and comprehension of the primary claim and price. Clicks and time-on-page alone reward confusion and manipulation.
- Treat analytics and A/B tests as evidence with guardrails: pre-state the hypothesis and the harm metrics (errors, cancellations, complaints, accessibility regressions), and never ship a variant that wins by deception or by excluding users who cannot operate it.
- Record what was not tested (devices, languages, assistive technology, content extremes) in the handoff. Untested is a stated risk, not an implied pass.

## Review gates — fail the design if any is true

1. A headline or claim could belong to any competitor unchanged.
2. Any invented metric, testimonial, logo, rating, or user count.
3. Purple-blue gradient / gradient blob / glass cards present without written product-derived reason.
4. Emoji used as functional icons.
5. Hierarchy unclear in grayscale squint test.
6. Any text/background pair below AA, or meaning carried by color alone.
7. Primary action not findable in two seconds, or more than one primary competing.
8. Component missing focus, error, empty, loading, or disabled states relevant to it.
9. Layout breaks with long words, 200% zoom, 320px width, RTL, or missing images.
10. Cards/borders/shadows that can be removed without losing meaning remain.
11. Hover-only essential actions or information.
12. Copy contains banned buzzwords without specific evidence.

## Worked examples

Example A — invoicing tool for freelancers.
Bad: dark navy page, violet gradient headline "Supercharge your billing workflow", glass cards, emoji feature icons, fake "trusted by 10,000+".
Good: warm paper-white background derived from invoices/receipts, near-black ink, one deep green action color (money, paid state), tabular numbers everywhere, headline "Send an invoice. See when it is opened. Get paid." Real screenshot of an invoice list with real-looking amounts, primary button "Create invoice", price stated plainly. Character comes from typography, numbers, and specific words — no gradient required.

Example B — hospital appointment dashboard.
Bad: playful rounded cards, pastel rainbow categories, tiny gray labels, animated blobs.
Good: high-contrast neutral surfaces, large legible type, semantic color only for status with words and icons, dense but aligned rows, one primary action per patient card, works at 200% zoom and in forced-colors. Beauty here is calm, speed, and zero ambiguity under stress.

Example C — portfolio for a photographer.
Bad: generic SaaS hero, gradient text, three service cards.
Good: the photographs supply all color; interface recedes to near-neutral, type is quiet and precise, layout is a strict grid with generous margins, captions carry place/date/camera facts. Restraint is the brand.

## Final checklist before shipping

- [ ] Brief, audience, primary task, and assumptions written down.
- [ ] Real copy written, specificity test passed, banned words removed.
- [ ] Grayscale hierarchy works; one primary action per view.
- [ ] Palette derived from product/brand/material, rationale recorded, all pairs contrast-tested in all themes.
- [ ] Type roles, scale, measure, line-height, tabular numbers, zoom/reflow tested.
- [ ] Spacing/alignment system applied without magic numbers.
- [ ] All component states designed and implemented.
- [ ] Keyboard, focus, target size, reduced motion, forced colors checked.
- [ ] Real-content stress: long, empty, error, missing, translated, RTL.
- [ ] Performance budget checked on modest hardware/network.
- [ ] Anti-slop review gates passed, exceptions justified in writing.

## Sources and further reading

Synthesized in original words from, among others: W3C WCAG 2.2 and Understanding documents; Material Design 3 styles (color roles, typography, shape, motion); Apple Human Interface Guidelines principles; GOV.UK Design System constraint-and-clarity approach; Nielsen Norman Group usability heuristics and visual hierarchy research; Cleveland and McGill (1984) on graphical perception; Ottosson (2020) Oklab and CSS Color 4 OKLCH; Bringhurst, *The Elements of Typographic Style*; Lupton, *Thinking with Type*; Tufte, *The Visual Display of Quantitative Information*. Full URLs and notes are in `../../research/frontend-design-animation.md` in this repository. Verify current standards before citing them in client work; guidelines evolve.
