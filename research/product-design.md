# Product Design and UX Research — Research Notes

Date researched: 2026-12-26. Skill text is original synthesis. No book or article text was copied. Load-bearing claims rest on the primary and authoritative pages opened below; secondary search results were used only as leads for bibliographic details and are flagged as such.

## Method

Searched for authoritative sources across product discovery, UX research methods and ethics, information architecture, interaction and service design, experimentation validity, inclusive research, content design, metrics, and dark patterns. Opened and verified the key primary pages listed first. Checked the existing pack for sibling skill names and ownership conventions so this skill owns problem, evidence, and flow while `frontend-visual-design` owns look, color, and type.

## Primary sources opened and verified

- Nielsen Norman Group, "When to Use Which User-Experience Research Methods" — attitudinal versus behavioral, qualitative versus quantitative, context of use, and generative/formative/summative phases. This is the basis for the method-selection rules. https://www.nngroup.com/articles/which-ux-research-methods/
- Product Talk, "Opportunity Solution Tree" — desired outcome, opportunity space, solution space, and assumption tests. Basis for separating outcome, opportunity, solution, and test. https://www.producttalk.org/glossary-discovery-opportunity-solution-tree/
- GOV.UK Service Manual, "User research for government services: an introduction" — inclusive research throughout, end-to-end journeys including non-digital channels, small continuous batches, and research as a team activity. https://www.gov.uk/service-manual/user-research/how-user-research-improves-service-design
- GOV.UK Service Manual, "Making your service accessible: an introduction" — WCAG 2.2 AA minimum for UK government services, including disabled people in research, budgeting for accessibility, and non-digital accessibility. Jurisdiction-specific duties must be re-verified elsewhere. https://www.gov.uk/service-manual/helping-people-to-use-your-service/making-your-service-accessible-an-introduction
- Microsoft Research, "Patterns of Trustworthy Experimentation: Pre-Experiment Stage" — falsifiable hypothesis, metric families including guardrails and data quality, power, randomization unit, network effects, pre-experiment bias, counterfactual logging, and sample ratio mismatch. https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/
- Nielsen Norman Group, "UX Mapping Methods Compared: A Cheat Sheet" — empathy maps, customer journey maps, experience maps, and service blueprints, including blueprint lanes and current-versus-future and hypothesis-versus-research map choices. https://www.nngroup.com/articles/ux-mapping-cheat-sheet/
- Nielsen Norman Group, "Card Sorting: Uncover Users' Mental Models" — open, closed, and hybrid sorting, card counts, participant guidance, and analysis. Participant numbers in the skill are framed as guidance tied to purpose, not laws. https://www.nngroup.com/articles/card-sorting-definition/
- Nielsen Norman Group, "Obtaining Consent for User Research" — informed consent as an exchange, voluntary participation, modular consent for recording, data handling, compensation, and extra care for vulnerable participants. https://www.nngroup.com/articles/informed-consent/
- Nielsen Norman Group, "UX Prototypes: Low Fidelity vs. High Fidelity" — fidelity varying by interactivity, visuals, and content/commands, plus benefits and risks at each end. Basis for fidelity dials. https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/
- U.S. Federal Trade Commission, "FTC Report Shows Rise in Sophisticated Dark Patterns Designed to Trick and Trap Consumers" — disguised ads, difficult cancellation, buried terms and fees, and steering people to share data. Basis for the anti-dark-pattern section. This is U.S. enforcement context, not universal legal advice. https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers

## Papers, books, and bibliographic sources

Concepts were synthesized in original wording. Bibliographic details below were checked through search results from publisher, university, or index pages; full copyrighted texts were not reproduced.

- Teresa Torres, *Continuous Discovery Habits* (Product Talk LLC, 2021). Weekly customer contact by the team building the product, opportunity solution trees, assumption testing. Publisher and ISBN details surfaced via Google Books and retailer records in search.
- Clayton M. Christensen, Taddy Hall, Karen Dillon, and David S. Duncan, *Competing Against Luck* (2016). Jobs to be done as progress in a circumstance, with functional, emotional, and social dimensions. Used as a framing lens, with the caution that a job statement is a hypothesis until real switching behavior supports it.
- Ron Kohavi, Diane Tang, and Ya Xu, *Trustworthy Online Controlled Experiments* (Cambridge University Press, 2020). Overall evaluation criterion, guardrails, power, peeking, sample ratio mismatch, and interpretation pitfalls. Publisher page: https://www.cambridge.org/core/books/abs/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/BFFD7CC0B7325B5DCEEFFB1DD9401F7E
- Kerry Rodden, Hilary Hutchinson, and Xin Fu, "Measuring the User Experience on a Large Scale: User-Centered Metrics for Web Applications" (CHI 2010). HEART categories and goals-signals-metrics process. Author version surfaced in search: http://static.googleusercontent.com/media/research.google.com/de//pubs/archive/36299.pdf
- ISO 9241-210:2019, human-centred design for interactive systems. Six principles and four repeating activities were checked through secondary summaries because the standard text is paywalled. The skill applies the principles without quoting the standard.
- Pew Research Center questionnaire guidance, checked through secondary summaries of Pew material in search: one idea per question, neutral wording, balanced options, order effects, and acquiescence bias. Primary Pew pages should be re-opened before citing specific percentages.
- ONS and UK Home Office content guidance surfaced in search for plain language, front-loading, and readability. Used as supporting practice for content design, subordinate to the opened GOV.UK Service Manual pages. Examples: https://service-manual.ons.gov.uk/content/writing-for-users/plain-language and https://design.homeoffice.gov.uk/accessibility/written-content/readability

## GitHub projects checked

- GOV.UK Design System and Frontend repositories under the alphagov organization were surfaced in search as examples of research-backed, accessible service patterns in the open. Repository URL seen in search results: https://github.com/alphagov/govuk-design-system — verify current structure and license before linking in published docs.
- SageSELab/AidUI, replication package for an ICSE 2023 dark-pattern recognition paper, including a unified taxonomy fusing prior taxonomies. Useful as evidence that dark-pattern categories are contested and evolving. https://github.com/sageselab/aidui
- Other dark-pattern detector repositories surfaced in search were student or new projects with unclear maintenance and were not used as authority.

## Synthesis decisions

- Ownership boundary: this skill owns problem, evidence, information architecture, flow, states, content meaning, prototype questions, experiments, and metrics. `frontend-visual-design` owns look, color, type, and composition. `accessibility-and-web-performance` owns normative thresholds. This prevents two skills from issuing conflicting visual or accessibility rules.
- Personas are treated as evidence summaries, never as evidence. This is stricter than common practice and is intentional for an AI pack, because language models readily invent plausible people.
- Sample-size guidance is framed by purpose. Small qualitative rounds find problems; they do not estimate population rates. Benchmarks and surveys need larger, defined samples with uncertainty reported.
- Experiment guidance separates assumption tests, prototype tests, pilots, A/B tests, and holdouts so directional signals are not dressed as statistical proof.
- Dark patterns are judged by effect on autonomy, with symmetry and daylight tests, rather than by designer intent.
- No-AI-slop copy rules are enforced through a specificity test and a ban on invented proof, matching the visual design skill's stance on color and composition.

## Gaps and re-verification list

- ISO 9241-210 full text is paywalled; principles were checked via secondary summaries. Re-verify against the standard before compliance use.
- Pew Research Center primary questionnaire pages were not opened directly in this pass; do not cite specific Pew percentages from this file without opening the primary source.
- Legal duties for accessibility, consent, privacy, subscriptions, and dark patterns vary by jurisdiction and change. The FTC and GOV.UK material is context, not legal advice. Verify current law for the product's markets.
- Jobs-to-be-done and continuous discovery are practitioner frameworks with strong adoption but contested academic status. The skill treats their artifacts as hypotheses and decision aids, not proof.
- HEART is a category menu from 2010 large-scale web products. The skill requires goals-signals-metrics reasoning and guardrails rather than applying all five categories by default.
- No spreadsheet sources were relevant. No live product, survey, or experiment was run; this is guidance, not tested code.
- AI-specific product research, such as evaluating model output quality with users, is covered only through prototype fidelity, trust, and guardrail rules. A future pass could add dedicated guidance if the pack's ai-ml-engineering skill does not already own it.
