---
name: animation-2d-3d-4d
description: Use when designing, implementing, reviewing, or debugging animation and motion in software — UI transitions, CSS/Web Animations, SVG, Canvas 2D, sprite/character animation, data animation, WebGL/WebGPU, Three.js and other 3D scenes, shaders, physics, particles, scroll-driven and time-based (4D/spatiotemporal) interaction and visualization — with senior rules for choreography, easing, accessibility, performance budgets, GPU pipeline, assets, and fallbacks.
license: MIT
---

# Animation 2D, 3D, and 4D — Senior Rules

## Canonical ownership and cross-references

This skill owns motion judgment and implementation: duration and easing ranges, choreography, renderer choice, 2D/3D/4D technique, physics, shaders, and motion fallbacks.

- Load [frontend-visual-design](../frontend-visual-design/SKILL.md) for whether a surface should exist at all, its copy, color, typography, and composition. Motion cannot rescue a slop layout; it usually makes the slop more expensive.
- Load [frontend-engineering](../frontend-engineering/SKILL.md) for component/state architecture, routing, and framework integration.
- Load [accessibility-and-web-performance](../accessibility-and-web-performance/SKILL.md) for normative WCAG levels, focus behavior, and Core Web Vitals budgets. Motion summaries there defer to this skill for timing; criterion levels there govern conformance claims.

If a sibling skill named here was not installed alongside this one, do not invent its contents or follow a dead link: apply the summary rules in this file, state that the owning skill is missing, and ask for it when the task turns on its detail.

## Prime directive

Motion must earn its frame budget. Every animation answers at least one question for the user: What changed? Where did it go? Where did it come from? What can I do now? What is happening over time? If an animation answers none of these, it is decoration taxing attention, battery, and vestibular systems. Cut it or make it answer.

Senior animation work is four disciplines at once:

1. Choreography — timing, easing, staging, causality.
2. Engineering — frame budget, GPU pipeline, memory, asset pipeline.
3. Accessibility — reduced motion, flashing safety, keyboard/touch equivalence, no motion-gated information.
4. Honesty — especially for "4D": time is a real dimension you can design with; fake dimensional claims are marketing slop.

## What 2D, 3D, and 4D mean here — no fake claims

- 2D: motion in a plane. UI transitions, SVG, Canvas 2D, sprites, vector character rigs, charts, maps, particles in screen space.
- 3D: motion in a simulated volume with perspective/orthographic projection. Scene graphs, meshes, materials, lights, cameras, skeletal/morph animation, physics, shaders, post-processing. Rendered via WebGL, WebGPU, native GPU APIs, or engines.
- 4D: time treated as an explicit, navigable dimension on top of 2D or 3D — spatiotemporal design. Examples that are legitimately "4D" in product language: scrubbing a 3D model through its construction history; a map where time is a controllable axis (weather, traffic, epidemics); medical/scientific volumes over time; version history visualized spatially; simulation playback with branching timelines; a chart whose marks move through time with trails and state. The fourth dimension is time/data-time, and the design problems are temporal: playback control, temporal resolution, interpolation honesty, trails, state comparison, and causality.

Never claim a screen shows "true 4D objects", "4D graphics" as if a fourth spatial axis were rendered, or use 4D as a synonym for "very impressive." If you visualize a 4D mathematical object (tesseract projections, 4D polytopes), say exactly that: a projection/slice of a 4D object into 3D/2D, with the projection method named. Precision here is the difference between senior and slop.

## Trigger and workflow

### Step 1 — Classify the motion job

Name the job before choosing technology:

- Feedback: press, toggle, success, error, loading progress.
- Continuity: element moves/expands into its next state; shared-element transition; list reorder.
- Orientation: navigation direction, hierarchy depth, spatial model.
- Explanation: how a mechanism, algorithm, or process works over time.
- Data over time: change, trend, flow, accumulation, decay.
- Ambient/brand: background life, hero moment. Lowest priority, first to cut, strictest budget.
- Play/game feel: input response, physics, character life.

Write the job in one sentence. If you cannot, do not animate yet.

### Step 2 — Storyboard states, not vibes

Define start state, end state, intermediate key poses, what triggers it, what interrupts it, and what the reduced-motion equivalent is. Animation that cannot be interrupted, reversed, or skipped is a trap. Users click during transitions; design for it.

### Step 3 — Choose the cheapest renderer that does the job

Decision ladder, cheapest first:

1. CSS transitions/animations for DOM state changes (transform/opacity).
2. Web Animations API when JS needs control, sequencing, or dynamic values with compositor benefits.
3. SVG for resolution-independent vector shapes, icons, diagrams, path animation, with DOM accessibility.
4. Canvas 2D for many 2D marks, particles, custom drawing, games — accepting that you must rebuild accessibility and hit-testing yourself.
5. WebGL (often via Three.js or similar) for real 3D, heavy particle systems, shader effects.
6. WebGPU for compute-heavy work, large simulations, modern pipelines — with feature detection and a WebGL or static fallback, because availability varies.
7. Pre-rendered video/Lottie/Rive-style assets when authored character/brand animation is the content — with pause controls, reduced-motion stills, and file-size budgets.

Choosing WebGL to animate three divs, or CSS to fake a 10,000-particle simulation, are both seniority failures in opposite directions.

### Step 4 — Budget, then build, then measure

Set budgets before implementation (below). Measure on target hardware. "Smooth on my machine" is not evidence.

## Choreography rules

### Timing and duration

Duration communicates distance, mass, and importance. Starting ranges for UI, then tune by testing:

- Micro feedback (press, toggle, hover state): 80-180ms.
- Small component transitions (menu, tooltip, accordion): 150-300ms.
- View/navigation transitions, dialogs, drawers: 250-450ms.
- Large spatial/container transforms: 350-600ms.
- Explanatory/data animations: as long as comprehension needs, with pause/scrub/step controls. Never force users to watch at your speed.
- Ambient loops: slow, subtle, pausable, and off under reduced motion. If it loops forever next to text people must read, it is competing with reading.

Exits are usually faster than entrances: the user has already decided; get out of the way. Entrances may be slightly longer to establish where things came from. Nothing in routine UI should block input while it performs. If a user must wait for an animation to finish before acting, the animation is too long or wrongly placed.

Distance and duration scale together: an element traveling across the screen in 120ms looks teleporting; a 4px nudge over 600ms looks drunk. Large surfaces move slower than small controls.

### Easing — velocity is meaning

- Ease-out (fast start, gentle landing) for entrances and responses to user action: immediate acknowledgment, soft settle.
- Ease-in (slow start, fast exit) for elements leaving: they accelerate away.
- Ease-in-out for moves within the screen where both endpoints matter.
- Linear only for continuous mechanical motion: progress, rotation loaders, conveyor/data flow, scrubbed timelines where the user controls time. Linear UI transitions feel robotic because real objects accelerate.
- Springs for direct manipulation and playful/physical interfaces: parameterize by stiffness/damping or duration/bounce, ensure they settle, are interruptible, and do not overshoot for opacity/color (overshoot is for spatial properties; opacity cannot exceed 1 meaningfully).
- Overshoot/bounce is seasoning: small, rare, brand-appropriate. Bouncing dialogs in a banking app, bouncing errors, bouncing everything = slop.
- Define easing/duration tokens in the design system. Random cubic-beziers per component produce a drunk interface where every element obeys different physics.

### The twelve principles, translated for software

From Thomas and Johnston's *The Illusion of Life* (1981), via Lasseter's application to computer animation. Use them as a checklist, scaled to interface restraint:

1. Squash and stretch: deformation shows mass/flexibility; preserve volume. In UI, use sparingly (press states, playful icons). Never squash text people are reading.
2. Anticipation: a small preparatory move opposite the main action. In UI, subtle: button press depth, drawer edge hint. Long anticipation delays response; keep it near-invisible in tools.
3. Staging: one clear idea at a time, readable silhouette, attention directed. If three things animate at once in different corners, staging has failed.
4. Straight-ahead vs pose-to-pose: procedural/simulated motion vs keyframed states. Choose deliberately; hybridize for characters (key poses + procedural follow-through).
5. Follow-through and overlapping action: parts settle at different times; hair, cloth, secondary elements lag. In UI, staggered list entrances with tiny offsets — capped total stagger so the last item is not late to its own screen.
6. Slow in and slow out: easing. See above.
7. Arcs: natural motion follows arcs, not straight lines, for living/organic things. Mechanical UI may move straight; characters, cursors in demos, and thrown objects arc.
8. Secondary action: supporting motion that enriches without stealing focus (icon morphs while label changes). If secondary action is more noticeable than primary, demote it.
9. Timing: frames/duration define weight and mood. Same poses, different timing, different meaning.
10. Exaggeration: push clarity beyond realism for readability — then stop before cartoon in serious contexts.
11. Solid drawing / solid form: consistent volume, perspective, and construction. In 3D, correct normals, scale, and proportions; in 2D, no melting shapes unless melting is the point.
12. Appeal: design people want to watch and can read instantly. Appeal is clarity plus character, not cuteness sprayed on.

### Choreography composition rules

- One hero motion at a time; supporting motions are quieter, shorter, or delayed by 20-60ms offsets.
- Cause precedes effect visibly: press → response, drag → follow, submit → progress → result. Effect before cause reads as a bug.
- Spatial consistency: things exit the way they entered; forward navigation moves one direction, back reverses it; drawers come from their edge. Reversing spatial logic between screens destroys the user's mental map.
- Shared-element continuity: when an item becomes a detail view, animate the actual element (or a faithful stand-in) so identity is preserved. Crossfading everything is the lazy default; use fade-through when there is no spatial relationship, shared-axis/container transform when there is.
- Stagger with a cap: per-item delay small (20-50ms), total stagger under about 300ms for UI lists, and never stagger so much that content is unreadable while arriving.
- Interruptibility: new input retargets from current position/velocity. Springs and WAAPI/CSS with proper state handling beat keyframe sequences that restart from zero.
- Scroll-driven animation: tie progress to scroll only when the content is genuinely a sequence; never hijack scroll speed, never hide content until scrolled into a magic zone, provide the full content to reduced-motion and no-JS users. Parallax on text and large background panning are vestibular hazards.
- Loading motion tells truth: determinate progress when measurable, indeterminate only when unknown, skeleton only when layout is stable. Fake progress that stalls at 90% is lying with animation.

## Accessibility — hard rules

- Honor `prefers-reduced-motion: reduce` everywhere, including canvas/WebGL/shader loops, video, Lottie, and scroll effects — not only CSS. Reduced motion means: remove large translation, scaling/zooming, parallax, rotation, and auto-playing loops; replace with instant state change or gentle opacity crossfade; keep essential feedback. It does not require removing every fade, but when in doubt, remove movement.
- Provide an in-product motion toggle when motion is central (games, data playback, brand experiences), because OS settings are not discoverable for everyone. Persist the choice.
- Auto-moving content that starts automatically, lasts more than five seconds, and is presented in parallel with other content needs a pause, stop, or hide mechanism (WCAG 2.2.2, Level A), unless the movement is essential. Carousels, ambient loops, tickers, and background video are the usual failures. A control that only appears on hover does not count for touch and keyboard users.
- React to reduced-motion changes live, not only at page load: listen for media-query changes in JS-driven, canvas, and WebGL motion so toggling the OS setting mid-session calms the scene without a reload. The same applies to an in-product toggle: it takes effect immediately, including stopping loops already running.
- Flashing safety is a hard conformance rule, not a vibe: WCAG 2.3.1 (Level A) prohibits anything flashing more than three times in any one-second period unless the flash is below the general flash and red flash thresholds. The senior product rule is stricter and simpler: no strobe or flashing effects in product UI at all, and any flashing media is tested against the thresholds with a real tool, not eyeballed. Note the level distinction an AI often blurs: 2.3.1 is Level A, while disabling motion animation triggered by interaction (2.3.3) is Level AAA. Honoring reduced motion is required by this pack as a design rule regardless of level.
- Motion never gates information: anything revealed by hover, scroll animation, or playback is reachable by keyboard, touch, and reduced-motion paths, and exists in the accessibility tree in logical order.
- Animated content that updates (tickers, live charts, toasts) must not spam assistive tech: use appropriate live-region politeness, pause offscreen, and provide text summaries.
- Dragging, scrubbing, orbit controls, and gesture interactions have non-drag alternatives: buttons, sliders, keyboard controls, preset views. WCAG 2.2 dragging-movement criterion applies.
- Focus is visible and never animated away; focus does not jump because an animation finished. Dialog/drawer motion and focus management are designed together.
- Canvas/WebGL scenes that convey information provide a DOM/text alternative: description, data table, controls with labels, and keyboard operation. A beautiful inaccessible scene is an image with no alt text and a GPU bill.

## Performance budgets and measurement

Set budgets per surface; examples to adapt, not universal law:

- Frame time: 16.7ms at 60Hz, 8.3ms at 120Hz; keep your JS + style + layout + paint well inside, leaving browser/compositor headroom. Target no long frames during routine UI motion on a mid-range device.
- UI animation properties: `transform` and `opacity` by default because they can composite without layout/paint. Animating `width`, `height`, `top`, `left`, `margin`, or `font-size` per frame forces layout; animating large `box-shadow`, `filter: blur`, and `backdrop-filter` forces expensive paint. If layout must change, use FLIP (measure First/Last, Invert with transform, Play) so the visible motion is transform-only.
- `will-change` is a scalpel: apply shortly before animation to the few elements that need layer promotion, remove after. Blanket `will-change` or `translateZ(0)` on everything wastes GPU memory and can make performance worse.
- Layer/memory discipline: each promoted layer costs roughly width × height × pixel-ratio² × 4 bytes. Full-screen blurred translucent layers on mobile are a known frame-rate killer.
- Main-thread discipline: no layout thrash (interleaved DOM reads/writes), batch reads then writes, use `requestAnimationFrame` for JS-driven motion, passive listeners for scroll/touch where appropriate, and move heavy computation off the critical path (workers for simulation/physics where justified).
- Asset budgets: animation libraries, Lottie/Rive files, sprite sheets, models, textures, and videos each get size limits and lazy loading. A hero animation must not delay first meaningful paint of the actual content.
- Battery/thermal: pause rendering when tab hidden, scene offscreen, or user idle in ambient scenes; render on demand for mostly-static 3D (controls/inspection) instead of a permanent 60fps loop; cap pixel ratio (commonly at 2, lower on weak devices) and adapt quality dynamically.
- Measure with browser performance tools, frame timing, and real devices: record during animation, look for long tasks, layout/paint spikes, dropped frames; test with CPU throttling and on low-end Android. Ship a degraded mode and test it.

## 2D implementation rules

### CSS and Web Animations

- Transitions for state changes, keyframes for multi-step/looping sequences, WAAPI for programmatic control, sequencing, and dynamic values. Do not drive simple hover states with JS.
- Animate transform/opacity; use `translate`/`rotate`/`scale` individual properties or `transform` consistently with the codebase; set `transform-origin` deliberately (menus grow from their trigger, not from center by accident).
- Use CSS custom properties for duration/easing tokens; respect reduced motion at token level so one media query calms the system.
- `animation-fill-mode`, delays, and iteration counts are specified intentionally; infinite animations have pause conditions and reduced-motion removal.
- Scroll-driven animations (`animation-timeline`) are progressive enhancement with a static, readable fallback; check browser support at build time. Guard them with `@supports` and set the resting state outside the guard: in a browser without scroll timelines, an unguarded animation can run on the ordinary document timeline at load, leaving content faded, moved, or already finished. Content must be fully readable with the animation never running.
- View transitions (same-document `document.startViewTransition`, and cross-document `@view-transition` where supported) are for continuity between states or pages, not for decorating every navigation. Feature-detect and fall back to an instant update; keep names unique per element or the transition is skipped; honor reduced motion by skipping or crossfading; and never let the transition delay focus movement, title update, or the user's ability to act on the new view. Snapshot-based transitions can also capture sensitive or stale content, so exclude regions that must not be photographed into the transition.

### SVG

- Best for icons, diagrams, logos, path drawing (`stroke-dashoffset`), morphs between compatible paths, and resolution-independent illustration with accessible titles/descriptions.
- Animate transform/opacity on groups; path morphing requires matching point structure or a morphing library — do not hand-wave incompatible paths.
- Keep node counts sane; thousands of animated DOM SVG nodes will jank where Canvas would not. Inline SVG for styling/control, external for cacheable static art, with security awareness for user-supplied SVG (sanitize; SVG is code).

### Canvas 2D

- Handle devicePixelRatio scaling, resize, and context loss/restoration. Clear/redraw strategy is explicit: full redraw, dirty rectangles, or layered canvases (static background, dynamic foreground).
- Delta-time based updates, fixed timestep for simulation (below), object pooling for particles to avoid GC pauses, spatial partitioning when collision/neighbor checks grow.
- Text on canvas is your responsibility: font loading, wrapping, RTL, accessibility alternative. Prefer DOM text over canvas text for interface content.
- Hit testing, keyboard control, and screen-reader description are built, not assumed. Canvas is a bitmap; the browser owes you nothing semantic.

### Sprites and character 2D

- Sprite sheets/atlas with documented frame size, pivot, and timing; trim transparent waste; use texture compression where the pipeline supports it.
- Rigged vector animation (bones, IK, mesh deformation) needs pose libraries, easing per bone, and secondary motion; test extremes of joints for tearing/collapse.
- Frame-by-frame animation respects timing charts: holds are acting choices, not missing frames. Onion-skin and flip testing before polish.

### Data animation 2D

- Animate between data states with object constancy: same mark, same identity, moving to its new position, so users track change instead of re-reading. Enter/exit animations are quieter than update motion.
- Axis/scale changes animate honestly and are labeled; never animate a bar chart's baseline to exaggerate change.
- Playback controls for time data: play/pause, scrub, speed, step, and current time readout. Trails/ghosting show history where it aids reading, with fading that does not imply false precision.

## 3D implementation rules

### Scene, camera, renderer fundamentals

- Scene graph discipline: hierarchy reflects real relationships (vehicle → wheels, character → bones/attachments). Transforms compose down the tree; know local vs world space, units (meters is a sane default), up axis, and handedness for your engine/format. Document them in the project.
- Camera: field of view chosen for the subject (narrow for product/architectural, wider for immersive), near/far planes tight to the scene to preserve depth precision and avoid z-fighting, aspect updated on resize. Camera motion is choreographed: ease, collision avoidance, no sudden cuts unless cutting is the language, stable horizon where comfort matters.
- Renderer: color management correct end-to-end (sRGB output, tone mapping chosen deliberately, textures tagged with correct color space — color maps sRGB, data maps linear). Wrong color space is the most common "my 3D looks washed out" bug.
- Lighting: physically based materials (metallic-roughness) with environment lighting plus key/fill lights as needed; shadows budgeted (map size, frustum tightness, which objects cast/receive). One good environment beats five random point lights.
- Materials: reuse materials/geometries; every unique material may mean a shader program. Texture dimensions follow the actual API and format rules, not folklore: WebGL1 restricts non-power-of-two textures (clamp-to-edge wrapping, no mipmaps), while WebGL2 lifts those restrictions; block-compressed formats impose their own block-multiple dimensions. Use power-of-two sizes when tiling, mip quality, compression format, or a WebGL1 fallback requires them, compress textures (KTX2/Basis where supported), and keep them no larger than their screen footprint justifies.

### Assets pipeline

- glTF 2.0 (`.glb`) is the default delivery format for web 3D: PBR materials, animations, skins, morph targets in one runtime-friendly package. Validate assets, check scale/orientation/pivots, and optimize geometry (quantization, Draco/meshopt compression where decode cost is justified).
- Level of detail (LOD), instancing for repeated objects (`InstancedMesh` style), frustum/occlusion culling awareness, and merged static geometry where objects never move independently. Draw calls are a budget: count them (`renderer.info` or equivalent) before optimizing blindly.
- Loading: progressive/streamed where possible, honest progress, placeholder that preserves layout, error state with retry and static fallback image. Never block the whole page on a decorative model.
- Disposal is mandatory in SPAs: geometries, materials, textures, render targets, skeletons, controls, and post-processing passes have explicit `dispose()`-style cleanup in Three.js-like APIs because GPU resources are not garbage-collected by JS. Removing from scene is not disposal. Track shared resources so you do not dispose what others still use. Test scene mount/unmount cycles for memory growth.

### Animation in 3D

- Skeletal animation: clips named by action, blend trees/state machines for locomotion, additive layers for aim/look, IK for feet/hands contact, root motion decided explicitly (in-place vs traveling), foot sliding treated as a bug.
- Morph targets for facial/expression and shape change; blend weights animated with easing, not snapped.
- Procedural animation: look-at, breathing, cloth/hair secondary motion, vehicle suspension — layered under/over keyframed clips with weights, never fighting the clip.
- Camera animation and object animation are scored together; a great character animation ruined by a wandering camera is still ruined.
- Retargeting and rig conventions documented; T-pose/A-pose, bone naming, and units consistent across the asset library.

### Shaders

- Vertex shaders transform geometry; fragment shaders shade pixels; compute shaders (WebGPU/modern APIs) simulate/transform data in parallel. Know which stage your effect belongs in: per-vertex work is cheaper than per-pixel work; move computation to the earliest stage that preserves quality.
- Uniforms are the contract between CPU and GPU: time, resolution, mouse/pointer, textures, matrices, parameters. Name them consistently, update only what changes, and never allocate per frame in the render loop.
- Fragment-shader craft: signed distance fields for shapes, noise (value/gradient/cellular, fBm) for organic texture, shaping functions (`step`, `smoothstep`, easing curves) for control. Beware derivative/precision issues, banding (dither where needed), and aliasing (analytic AA via `fwidth` where available, MSAA/FXAA/TAA tradeoffs understood).
- Post-processing (bloom, depth of field, motion blur, color grading, vignette) is a budget line per pass at full resolution. Each pass must justify itself visually; bloom on everything is the 3D equivalent of gradient slop. Provide quality scaling that drops passes before dropping frame rate below usability.
- Shader code is code: version it, comment the math, provide fallbacks for precision/extensions, compile errors are caught and reported with a fallback material — never a black canvas as the error message.
- WebGL vs WebGPU: feature-detect, do not assume. Checking that `navigator.gpu` exists is not detection: WebGPU requires a secure context, `requestAdapter()` can resolve to null, `requestDevice()` can fail, and optional features and limits vary by browser, OS, and GPU. Detect in order (secure context, API present, adapter obtained, required features and limits present on the adapter, device created, device-lost handling installed) and fall back to WebGL or a static experience at any step. WebGPU offers compute and modern pipeline control with WGSL; WebGL2 is the compatibility floor for many audiences. Three.js and similar abstractions still require you to understand draw calls, buffers, and disposal underneath.

### Physics and simulation

- Fixed timestep with accumulator for simulation stability and determinism; render interpolation between physics states for smoothness. Variable delta straight into a physics solver causes tunneling, jitter, and refresh-rate-dependent behavior (60Hz vs 144Hz must play the same).
- Clamp frame time to avoid the spiral of death after tab-switch/hitches. Substep when fast objects tunnel; continuous collision detection where projectiles/thin geometry demand it.
- Collision shapes are simpler than render meshes (boxes, spheres, capsules, convex hulls). Layers/masks define what collides with what; sleeping bodies save CPU.
- Constraints/joints (hinge, slider, spring, rope/cloth approximations) tuned with stiffness/damping values recorded, not magic numbers. Solver iterations are a quality/performance knob.
- Determinism requirements stated: casual visual physics tolerates drift; multiplayer/replay/verification needs deterministic engines, seeded randomness, and identical step order. A fixed timestep alone does not guarantee cross-device determinism, because floating-point results and solver behavior can differ across CPUs, GPUs, compilers, and engine versions. Do not promise determinism your stack cannot deliver, and test replays on the actual device matrix.
- Particles: pooled, GPU-instanced or point sprites where possible, spawn rate/lifetime/size/color curves authored, overdraw counted (huge transparent particles are fill-rate poison). Particle count adapts to device quality tier.

## 4D — spatiotemporal design rules

Design time as a first-class control, not a play button glued to a chart.

- Temporal model first: is time continuous, stepped (days, versions, frames), branching, or cyclical? What is the temporal resolution and what interpolation between samples is honest vs invented? Interpolating between measured states must be visually distinguishable from measured states when precision matters (ghosting, dashed trails, "interpolated" labeling).
- Controls: play/pause, scrub timeline, step forward/back, speed, loop range, jump to event, and current timestamp always visible. Keyboard operable. Scrubbing updates all linked views (map, chart, 3D scene, table) from one time state — single source of truth for "now" in the visualization.
- Temporal encoding: trails with fading age, small multiples for comparison across time, difference views (then vs now), event markers on the timeline, before/after sliders for spatial change. Animation shows change; small multiples let users compare. Offer both when analysis matters, because animation is poor for precise comparison (change blindness is real).
- State constancy across time: objects keep identity, color, and position logic as time moves; entering/leaving objects animate in/out distinctly from moving objects.
- Scale honesty: playback speed relative to real time is stated ("1 second = 1 day"); time axes are labeled; gaps in data are shown as gaps, not smoothed over.
- Never interpolate categorical or identity state as if it were continuous: a region does not blend from one category, owner, diagnosis, or status to another through invented intermediate values. Step between measured states, mark the change point, and keep the timestamp of each measured state visible. Continuous quantities (position, temperature) may interpolate only when the underlying process is continuous and the interpolation is labeled.
- Timezone and calendar honesty: timestamps carry their timezone, day boundaries follow the data's locale rather than the viewer's by accident, daylight-saving transitions do not create phantom hours or duplicated days in playback, and irregular sampling is shown as irregular instead of being resampled into false regularity.
- 3D + time (true spatiotemporal): camera control and time control are separate and both operable; do not force users to fight orbit controls while scrubbing. Preset views + timeline bookmarks for known events.
- Performance for time data: precompute/cache frames or states, stream tiles/frames progressively, downsample for overview with detail on zoom, and never re-fetch the whole dataset per scrub tick.
- Accessibility for time: text summary of what changed over the period, data table, event list, reduced-motion mode that steps between key states instead of continuous playback.

## Interaction motion rules

- Direct manipulation follows the pointer/finger 1:1 with minimal latency; release velocity carries into momentum/spring settle. Latency above roughly 100ms breaks the illusion of touch; optimize input-to-photon path for drag/orbit/scrub.
- Hover motion is enhancement only; touch and keyboard get equivalent state clarity. Cursor changes, focus rings, and pressed states are part of motion design.
- Gesture conflicts resolved: scroll vs drag vs orbit vs pinch each have clear territories and `touch-action` handling. Page scroll must remain possible around embedded 3D/canvas.
- Haptics/sound, where used, are synchronized, subtle, mutable, and never the only feedback channel.

## Fallbacks and resilience

- No WebGL/WebGPU, context loss, shader compile failure, asset 404, low memory: each has a designed fallback — static image/poster, 2D version, simplified scene, or honest message with retry. Context-loss handlers restore or degrade gracefully; a frozen canvas is a bug report waiting to happen.
- Reduced data / save-data and slow networks: poster first, animation/model loads on intent or after critical content.
- Quality tiers: detect device capability (GPU, memory, pixel ratio, frame timing) and scale resolution, shadows, post-processing, particle counts, and texture sizes. Auto-degrade before users suffer; expose a quality setting for power users.
- Pause when hidden/offscreen; resume without time jumps (clamp delta). Respect battery: ambient scenes do not run at full rate forever.

## Anti-patterns — animation slop

- Animating everything on page load: staggered fade-up on every section, heading, card, and paragraph. Content arriving late to its own page.
- Infinite floating/bobbing/glowing decorations, rotating gradient blobs, particle backgrounds behind text, cursor trails, magnetic buttons that fight the pointer.
- Scroll-jacking, horizontal scroll surprises, parallax text, zooming hero text, pinned sections that trap scrolling.
- Bounce/elastic easing on serious actions; spinning loaders with no progress honesty; skeleton screens that shimmer forever.
- 3D for its own sake: rotating product with no inspection value, WebGL hero that delays content, model viewer with no labels, controls, or fallback.
- Shader soup: noise + bloom + chromatic aberration + grain + vignette on every surface because each effect was available.
- Camera moves that induce motion sickness: rapid FOV changes, roll, acceleration without user control, no stable horizon in immersive views.
- Data animation that lies: baseline tricks, interpolated values presented as measured, cherry-picked time ranges with dramatic playback.
- "4D" used as hype with no temporal model, controls, or honesty about projection/interpolation.

## Review gates — fail the animation if any is true

1. Purpose cannot be stated in one sentence (feedback/continuity/orientation/explanation/data/play).
2. Reduced-motion path missing or still contains large movement/loops.
3. Essential information or actions gated behind animation, hover, drag, or playback.
4. Routine UI animation blocks input, cannot be interrupted, or exceeds duration ranges without reason.
5. Layout/paint properties animated per frame without FLIP or justification; frame budget unmeasured on target hardware.
6. 3D scene lacks disposal/cleanup, draw-call awareness, color-space correctness, loading/error/fallback states.
7. Physics uses raw variable delta, tunnels, or behaves differently at different refresh rates.
8. Flashing, strobing, or vestibular hazards present; auto-moving content cannot be paused.
9. Time-based visualization lacks scrub/step/timestamp, hides data gaps, or presents interpolation as measurement.
10. "4D" claimed without temporal model and controls, or as fake spatial dimensionality.
11. Ambient/decorative motion competes with reading or runs offscreen/hidden.
12. No fallback for no-GPU, context loss, asset failure, or low-end device.

## Worked examples

Example A — list reorder in a task app.
Bad: items fade out, layout jumps, new order fades in; user loses track.
Good: FLIP animation, each item transforms from old to new position in 250ms ease-in-out, moved item briefly highlighted with background fade, focus and screen-reader order updated, reduced-motion swaps instantly with highlight only.

Example B — product 3D viewer for a chair.
Bad: auto-rotating model, bloom, gradient background, no controls, 8MB textures, page blocked until loaded.
Good: poster image first, model loads progressively, orbit with damping plus keyboard/buttons for preset views (front/side/detail), dimension labels toggle, materials in correct color space, pixel ratio capped, static fallback with photos if WebGL unavailable, reduced-motion disables auto-rotate (which is off by default anyway).

Example C — city traffic over 24 hours (4D).
Bad: autoplay looping heatmap, no timestamp, smoothed invented data, rainbow scale.
Good: map + timeline scrubber + play/pause/step/speed, timestamp and speed ratio stated, measured hourly states with interpolation visually marked, small-multiples comparison for rush hours, event markers (match, road closure), data table and summary text, reduced-motion steps hour to hour.

Example D — shader hero background.
Bad: full-screen animated noise/aurora behind headline, text contrast varies per frame, GPU fan spins, no pause.
Good: mostly static derived-from-brand background, subtle slow movement only in a non-text region or none at all, contrast tested at worst frame, pauses offscreen/hidden, reduced-motion still image, frame cost measured on low-end device. Or the senior answer: no shader; typography carries the hero.

## Final checklist before shipping

- [ ] Motion job stated; storyboard states, triggers, interruption, reduced-motion equivalent defined.
- [ ] Duration/easing tokens used; choreography staging, spatial consistency, stagger caps checked.
- [ ] Reduced motion, flashing safety, keyboard/touch alternatives, focus behavior verified.
- [ ] Renderer chosen as cheapest sufficient; budgets set and measured on target hardware.
- [ ] Transform/opacity discipline or FLIP; `will-change` justified and temporary.
- [ ] 2D: DPR/resize/context handling, canvas accessibility alternative, pooling where needed.
- [ ] 3D: scene graph/units documented, camera planes tight, color management correct, draw calls counted, LOD/instancing where needed, assets validated/optimized, disposal tested over mount/unmount cycles.
- [ ] Shaders: stage choice justified, uniforms contract clean, compile-failure fallback, post-processing passes budgeted.
- [ ] Physics: fixed timestep + interpolation, tunneling handled, determinism claims honest.
- [ ] 4D/time: temporal model, controls, timestamp, interpolation honesty, gaps shown, summary/table alternative.
- [ ] Fallbacks: no-GPU, context loss, asset failure, save-data, quality tiers, pause when hidden/offscreen.
- [ ] Anti-slop and review gates passed; exceptions justified in writing.

## Sources and further reading

Synthesized in original words from, among others: Thomas and Johnston, *The Illusion of Life* (1981) and Lasseter (1987) on applying traditional principles to computer animation; Material Design 3 motion guidance; Apple Human Interface Guidelines motion principles; MDN on `prefers-reduced-motion`, CSS animations, and Web Animations; web.dev high-performance CSS animations guidance; W3C WCAG 2.2 (motion, dragging, flashing criteria); Three.js manual and examples (scene graph, disposal, instancing); Khronos glTF 2.0 and WebGL specifications; W3C WebGPU/WGSL specifications; Gonzalez Vivo and Lowe, *The Book of Shaders*; Akenine-Möller et al., *Real-Time Rendering*; Cleveland and McGill (1984) and Heer and Bostock (2010) on graphical perception and animated transitions. Full URLs and notes are in `../../research/frontend-design-animation.md` in this repository. Verify current API support and standards before shipping; GPU APIs evolve.
