# Research notes — Frontend visual design and Animation 2D/3D/4D

Date researched: 2026-12-26. Method: web search plus opening key authoritative pages to verify content and URLs. Synthesis in the two SKILL.md files is in original words; no copyrighted text was copied. Books and papers are cited bibliographically where full text is paywalled or print-only; do not redistribute their text.

## What was verified by opening the page

- W3C WAI, Understanding Success Criterion 1.4.11 Non-text Contrast — meaningful visual cues need 3:1 against adjacent colors; ratios are thresholds and are not rounded; focus indicators and state cues included. https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- MDN, `prefers-reduced-motion` — detects user setting to minimize non-essential motion; large scaling/panning can trigger vestibular discomfort; `reduce` value semantics. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion
- Three.js manual, How to dispose of Objects — geometries, materials, textures, render targets, skeletons need explicit disposal; removing from scene does not dispose; `renderer.info` helps find leaks. https://threejs.org/manual/pages/how-to-dispose-of-objects
- Material Design 3, Styles index — color, elevation, icons, motion, shape, typography as systems. https://m3.material.io/styles
- web.dev, How to create high-performance CSS animations — prefer transform/opacity, avoid layout/paint properties, use `will-change` sparingly and temporarily, debug with DevTools. https://web.dev/articles/animations-guide?ref=hackernoon.com

## Standards and official guidance

- W3C, Web Content Accessibility Guidelines 2.2 (Recommendation, 2023). Contrast minimum 4.5:1 normal text / 3:1 large text (1.4.3), non-text contrast 3:1 (1.4.11), use of color (1.4.1), focus not obscured (2.4.11), dragging movements (2.5.7), target size minimum 24x24 CSS px (2.5.8). Start from the Understanding page above and follow links to the normative text.
- Material Design 3 styles and motion guidance (color roles with on-color pairs, type roles, shape scale, motion easing/duration and newer spring-based motion physics, spatial vs effects specs). https://m3.material.io/styles and motion theming article found in search: https://m3.material.io/blog/m3-expressive-motion-theming?utm_source=homepage&utm_medium=tile&utm_campaign=IO25
- Apple Human Interface Guidelines — clarity, deference to content, depth, semantic colors, Dynamic Type, Reduce Motion/Transparency, 44pt targets. Official entry point named in secondary sources: https://developer.apple.com/design/human-interface-guidelines (verify current page before citing specific numbers; Apple revises HIG frequently, including Liquid Glass era changes).
- GOV.UK Design System — constraint-first, content-first, WCAG 2.2 AA, functional color, strong focus states, plain language. Secondary summaries consulted; verify tokens on the official design system site before implementation because palettes were refreshed.
- MDN Web Docs — CSS animations/transitions, Web Animations API (`Element.animate`), motion path, transforms, `will-change`, Canvas, WebGL. Example verified: https://developer.mozilla.org/en-US/docs/Web/API/Element/animate
- W3C WebGPU and WGSL specifications — render/compute pipelines, WGSL shader stages (vertex, fragment, compute), uniformity and safety constraints. WGSL draft example from search: https://www.w3.org/TR/2022/WD-WGSL-20220125/ (check for the current Recommendation-track version before citing).
- Khronos glTF 2.0 — runtime 3D asset delivery, metallic-roughness PBR, animations/skins/morphs. Background deck: https://www.khronos.org/assets/uploads/developers/library/2017-gtc/glTF-2.0-and-PBR-GTC_May17.pdf ; specification is referenced in secondary sources at registry.khronos.org (verify current URL before citing).
- CSS Color Module Level 4 — OKLab/OKLCH, wide-gamut color, gamut mapping. Discussed via Oklab sources below.

## Color science and typography

- Björn Ottosson (2020), A perceptual color space for image processing (Oklab). Basis for OKLCH palette ramps: perceptual lightness/chroma/hue steps behave more evenly than HSL, especially for blues. Secondary explanations consulted, e.g. https://en.wikipedia.org/wiki/OkLCH
- Robert Bringhurst, *The Elements of Typographic Style* — measure, leading, hierarchy, classical typographic discipline. Print book; cited bibliographically.
- Ellen Lupton, *Thinking with Type* — type systems, grids, hierarchy for designers. Print book.
- Edward Tufte, *The Visual Display of Quantitative Information* — chartjunk, data-ink, graphical integrity. Print book.
- Practical synthesis used: body measure roughly 45-75 characters, body line-height about 1.5, type roles over arbitrary sizes, tabular figures for data, sentence case for UI.

## Usability and visual hierarchy research

- Jakob Nielsen's 10 usability heuristics (Nielsen Norman Group): visibility of system status, match with real world, user control, consistency, error prevention, recognition over recall, flexibility, aesthetic/minimalist design, error recovery, help. Applied as review heuristics, not as visual style rules.
- Gestalt principles (proximity, similarity, common region, continuity, figure-ground, common fate) as grouping/hierarchy mechanics.
- William S. Cleveland and Robert McGill (1984), Graphical Perception, *Journal of the American Statistical Association* — elementary perceptual tasks ordered by accuracy: position on common scale, position on non-aligned scales, length/direction/angle, area, volume/curvature, shading/color saturation. Basis for chart encoding rules.
- Jeffrey Heer and Michael Bostock (2010), Crowdsourcing Graphical Perception — replication/extension supporting position-over-angle/area guidance; also associated work on animated transitions and object constancy in data visualization.

## Animation craft

- Frank Thomas and Ollie Johnston (1981), *Disney Animation: The Illusion of Life*, chapter on the twelve principles: squash and stretch, anticipation, staging, straight-ahead/pose-to-pose, follow-through/overlapping, slow in/out, arcs, secondary action, timing, exaggeration, solid drawing, appeal. Print book; principles paraphrased and translated to UI/3D in the skill.
- John Lasseter (1987), Principles of Traditional Animation Applied to 3D Computer Animation, SIGGRAPH — bridge from traditional principles to computer animation.
- Material motion patterns: shared axis, fade through, container transform; emphasized easing; duration categories scaling with distance/surface size; newer spring physics distinguishing spatial (overshoot allowed) vs effects (opacity/color, no overshoot).
- web.dev rendering pipeline model: JavaScript, Style, Layout, Paint, Composite; transform/opacity can stay at composite stage.

## 2D, 3D, shaders, physics — projects and references

- Three.js (mrdoob) — scene graph, WebGL/WebGPU renderers, examples, manual. Repository snapshot from search: https://github.com/mrdoob/three.js/tree/18b2264a9b815d2a75a25d65e1ad2088a8e9e896 ; disposal manual verified above. Examples are useful implementation references; check license (MIT) before reusing code.
- Patricio Gonzalez Vivo and Jen Lowe, *The Book of Shaders* — fragment shaders, uniforms (`u_time`, `u_resolution`, `u_mouse`), shaping functions, SDFs, noise, raymarching. Repository: https://github.com/patriciogonzalezvivo/thebookofshaders
- Tomas Akenine-Möller, Eric Haines, Naty Hoffman, *Real-Time Rendering* — GPU pipeline, transforms, lighting/PBR, shadows, post-processing, performance. Print book; cited bibliographically.
- Physically based rendering background: Disney principled BSDF (Burley, 2012), Cook-Torrance microfacet model, glTF metallic-roughness workflow, energy conservation, Fresnel, roughness/metallic semantics, correct color-space handling for maps.
- Physics: fixed timestep with accumulator and render interpolation (classic "Fix Your Timestep" approach), clamping frame time, substeps/CCD for tunneling, collision layers/masks, sleeping bodies. Engines referenced for selection criteria: Matter.js (2D, JS), Planck.js/Box2D lineage, Rapier (2D/3D, Rust/WASM, determinism focus). Verify current versions/APIs before implementation; engine determinism claims must be checked per version and platform.
- Data/time visualization: object constancy in animated transitions, small multiples vs animation for comparison, change blindness, direct labeling, accessible data tables/summaries.

## Anti-AI-slop synthesis (original to these skills)

The banned-by-default lists (purple-blue gradients, gradient blobs, glassmorphism by default, buzzword copy, invented metrics, emoji icons, stock landing-page sequence, random rounded cards, shader soup, fake "4D") are editorial rules synthesized for this repository from the user's explicit requirement for no AI-slop words/colors and from the design sources above. They are defaults with an exception rule — written product-derived justification plus accessibility/performance gates — not claims that these patterns are never valid in any context.

## Gaps and cautions

- Apple HIG and Material 3 Expressive evolve quickly; specific numbers (targets, type sizes, motion tokens) should be re-verified on official pages at implementation time.
- WebGPU availability and WGSL specification status change over time; feature-detect in code and check current spec/browser support before committing.
- Books/papers cited bibliographically were not reproduced; consult originals for depth, especially Bringhurst for typography, Thomas and Johnston for animation acting, and *Real-Time Rendering* for GPU pipeline detail.
- Search results included low-quality and possibly AI-generated secondary pages; those were used only as leads. Load-bearing claims in the skills rest on the verified official pages above, long-established books/papers, and standard engineering practice. Where a URL above came from search results, it is reproduced verbatim from those results.
- No Excel/spreadsheet sources were relevant or used for these two topics; design tokens and budgets are better kept as code/tables in the skills themselves.
