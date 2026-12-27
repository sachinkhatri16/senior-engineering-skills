# Trigger prompts

Should-trigger and should-not-trigger prompts per skill area. Run them as
described in [the evals README](README.md): fresh session per prompt, paste
the prompt exactly, never name the skill.

Areas are named by topic. Map each area to the matching folder under
`skills/`; if an area has no skill yet, its prompts are the specification for
the skill that should be added, and a miss is expected rather than a failure.

A should-not-trigger prompt may still legitimately load a different skill.
It fails only if the area under test loads, or the answer drags in that
area's concerns unprompted.

## Core senior engineering

Should trigger:

- "Add a settings page to this app. Read the existing code first and match how the other pages are built."
- "This function has grown to 400 lines and nobody wants to touch it. What would you do, step by step?"
- "Review this AI-generated patch before I merge it. It passes the tests but I do not trust it."

Should not trigger:

- "Write a haiku about autumn rain." (No engineering task at all.)
- "What is the capital of Nepal?" (General knowledge, not software work.)

## Architecture and refactoring

Should trigger:

- "We are splitting a monolith into services because deployments keep colliding. Where would you draw the boundaries?"
- "This legacy module has no tests and every change breaks something else. How do we refactor it safely?"
- "Should we use an event-driven design here or direct calls? Give me the trade-offs for our case."

Should not trigger:

- "Rename this variable to something clearer." (Core engineering; no boundary or pattern decision.)
- "What does the repository pattern mean in one sentence?" (Definition lookup; a short answer, not an architecture engagement.)

## Frontend visual design

Should trigger:

- "Design a landing page for a dental clinic. It must not look like every AI-generated site with a purple gradient and three cards."
- "Our dashboard looks cluttered and cheap. Redesign the visual hierarchy, color, and typography."
- "Write the headline and section copy for this pricing page. No buzzwords, no invented numbers."

Should not trigger:

- "Fix the bug where the submit button fires twice." (Frontend engineering and testing, not visual design.)
- "What is our brand color in hex?" (A lookup in existing tokens, not a design task.)

## Frontend engineering

Should trigger:

- "Build this form in React with validation, error summary, and a loading state that cannot double-submit."
- "Should this marketing site be SSR, SSG, or client-rendered? It has a logged-in dashboard attached."
- "Our component state is a mess: server data, URL filters, and form state are all in one store. Untangle it."

Should not trigger:

- "Make the hero section feel more premium and less generic." (Visual design, not implementation.)
- "Design the database schema for orders and payments." (Databases and backend, not frontend.)

## Animation, 2D, 3D, and 4D

Should trigger:

- "Animate this list reordering so items slide to their new positions instead of jumping. It must respect reduced-motion settings."
- "Add a Three.js product viewer with orbit controls that still runs smoothly on a mid-range phone."
- "Show how this city's traffic changed over 24 hours as an animated map I can scrub through time."

Should not trigger:

- "Make the button blue and a bit bigger." (Static visual change, no motion.)
- "Render this video file to MP4 with subtitles." (Media processing, not interface animation.)

## Accessibility and web performance

Should trigger:

- "Audit this checkout flow for keyboard use and screen readers. The modal traps focus badly."
- "Our LCP is 4.8 seconds on mobile and CLS jumps when banners load. Where do we start?"
- "Is this color palette accessible for body text and for chart series?"

Should not trigger:

- "Write the marketing copy for the accessibility features page." (Copywriting; no audit or measurement.)
- "Speed up this SQL query that scans the orders table." (Database performance, not web performance.)

## Backend engineering

Should trigger:

- "Design the API for recording payments, including retries, errors, and what happens when the provider times out."
- "Our webhook handler sometimes processes the same event twice. How should it be built?"
- "Review this service for production readiness: auth, rate limits, timeouts, and failure modes."

Should not trigger:

- "Style the admin panel's table so long names do not break the layout." (Frontend work.)
- "Explain what an API is to a non-technical founder." (General explanation, not engineering design.)

## Databases and data engineering

Should trigger:

- "Model subscriptions, invoices, and payments so we can answer revenue questions without rewriting history."
- "This query got slow after the table passed ten million rows. Here is the query plan; what index or rewrite fixes it?"
- "Plan a zero-downtime migration that renames a column every service reads."

Should not trigger:

- "Draw an entity-relationship diagram for a school assignment, no implementation needed." (Homework diagram; no production data decisions.)
- "Why is the page slow to first paint?" (Web performance until proven otherwise.)

## System design

Should trigger:

- "Design a notification system for ten million users with email, push, and in-app delivery. Start with requirements and capacity."
- "We need to decide between strong and eventual consistency for inventory counts across regions. Walk me through it."
- "Review this architecture for single points of failure and what breaks first at ten times the load."

Should not trigger:

- "Pick a name for this microservice." (Naming, not system design.)
- "Implement a binary search in Python." (Algorithms; no distributed system.)

## Algorithms and data structures

Should trigger:

- "Given up to a million intervals, find all overlaps efficiently and prove the complexity."
- "Which data structure should back this autocomplete so prefix lookups stay fast as it grows?"
- "This report generation is quadratic and timing out. Find the algorithmic fix before we buy bigger machines."

Should not trigger:

- "Sort this list of five names alphabetically." (Trivial; no selection or proof needed.)
- "Design the overall architecture for a chat product." (System design, not algorithm choice.)

## Testing, debugging, and quality

Should trigger:

- "This test fails one run in twenty in CI and passes locally. How do we hunt it down?"
- "What test strategy fits a payment service: what belongs in unit, contract, and end-to-end tests?"
- "Users report intermittent wrong totals. Here are the logs; help me reproduce and isolate the cause."

Should not trigger:

- "Write release notes for version 2.0." (Documentation, not testing.)
- "Is our pricing page persuasive?" (Product and copy judgment, not quality engineering.)

## Security and privacy

Should trigger:

- "Threat-model this file-upload feature before we build it."
- "Review our session handling: tokens in local storage, no expiry, password reset by email link."
- "We are adding analytics that track user behavior. What personal data should we avoid collecting, and how long should we keep it?"

Should not trigger:

- "Add a lock icon next to the checkout button." (Visual detail, not a security design.)
- "Write a blog post about why security matters." (Content writing, not security engineering.)

## DevOps, SRE, and observability

Should trigger:

- "Set up CI and a deployment pipeline with rollback for this service."
- "Our alerts fire all night and nobody trusts them. Redesign them around SLOs."
- "Write the incident runbook and postmortem template for database failover."

Should not trigger:

- "Fix the typo in the deployment guide." (Documentation edit, not delivery engineering.)
- "Which cloud provider has the nicest logo?" (Not an engineering decision.)

## Git, code review, and documentation

Should trigger:

- "Review this pull request the way a senior reviewer would: correctness, risk, and what is missing."
- "Our commit history is unreadable and reviews take days. Fix the workflow."
- "Write the README and an architecture decision record for this service."

Should not trigger:

- "What does git stand for?" (Trivia, not workflow.)
- "Implement the feature described in this ticket." (Core engineering first; review comes after.)

## Mobile engineering

Should trigger:

- "Build this app for iOS and Android: should we go native, cross-platform, or web, given offline use and push notifications?"
- "The app drains battery and gets killed in the background on Android. Diagnose the likely causes."
- "Design the offline sync for field workers who lose connection for hours, then reconnect."

Should not trigger:

- "Make the website responsive on phones." (Frontend engineering and visual design, not native mobile.)
- "Write the app-store description copy." (Marketing copy, not mobile engineering.)

## AI and machine learning engineering

Should trigger:

- "Add a support chatbot over our documentation. How do we evaluate answer quality and stop it inventing policy?"
- "We want to fine-tune versus use retrieval for this task. Give me the decision criteria and the evaluation plan."
- "The model's accuracy dropped after last week's data change. How do we detect, diagnose, and roll back safely?"

Should not trigger:

- "Use AI to write a poem for our team offsite." (Content generation, not ML engineering.)
- "Add a button that calls our existing prediction API and shows the result." (Ordinary frontend and backend integration until model behavior is in question.)

## Product design

Should trigger:

- "Plan the discovery work for onboarding: what do we need to learn from users before designing screens?"
- "Our activation drops at the invite step. Design an experiment to find out why, and what would count as success."
- "Turn these interview notes into a problem statement, target user, and the smallest testable version of the feature."

Should not trigger:

- "Pick a color palette and typeface for the landing page." (Visual design execution, not product discovery.)
- "Implement the onboarding screens from this finished design." (Frontend engineering; the product decisions are already made.)
