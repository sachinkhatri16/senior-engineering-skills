# Example: No-AI-slop landing page

**Illustrative example.** The product below is invented to show the reasoning.
No numbers here are measurements, and no customer is being quoted.

Skills applied: `frontend-visual-design`, `frontend-engineering`,
`accessibility-and-web-performance`, `core-senior-engineering`.

## The brief

A small tool for independent repair shops. It tracks jobs from drop-off to
pickup: what came in, who is fixing it, which parts were ordered, and whether
the customer has been told it is ready. Sold as a monthly subscription per
shop. The owner is usually the person answering the phone, so the page has
one job: convince a busy shop owner, in under a minute, that this replaces
the paper job cards and the whiteboard without adding computer work.

Constraints that matter:

- Readers are on phones between customers, often in bright workshops.
- The audience distrusts software sales language; they have been burned by
  tools that promised to "streamline" and added data entry instead.
- There are no customer logos, testimonials, or usage numbers available, and
  none may be invented.
- One primary action: start a free trial. Pricing must be visible without a
  sales call.

## Before: the default AI version

> **Unlock Seamless Workflow Synergy for Modern Repair Teams**
>
> Leverage our cutting-edge, AI-powered platform to supercharge productivity,
> delight customers, and take your business to the next level.
>
> [Get Started] [Learn More]
>
> Trusted by thousands of forward-thinking shops
>
> - **Powerful Analytics** - Gain deep insights with real-time dashboards.
> - **Seamless Integration** - Connect your favorite tools effortlessly.
> - **World-Class Support** - We are here for you 24/7, every step of the way.

Visual treatment, as usually generated: a purple-to-blue gradient hero, white
text, three glassy rounded cards with emoji icons, a stock photo of people
pointing at a laptop, and a logo strip of companies that have never heard of
this product.

Why it fails, rule by rule:

- **The headline says nothing.** Swap in any other product and it still
  "works", which means it describes none of them. A shop owner cannot tell
  what this is.
- **Every claim is unverifiable.** "Thousands of shops", "24/7 support",
  "AI-powered" - none of it is in the brief, so all of it is invented.
- **The features are categories, not capabilities.** Analytics, integration,
  and support could be pasted onto any landing page on the internet.
- **Color is decoration, not information.** The gradient exists because
  generated pages have gradients. It also puts white text on a mid-tone
  background, which is exactly where contrast goes to die in bright light.
- **Two competing actions, neither specific.** "Get Started" and "Learn
  More" ask for commitment without saying what happens next.
- **The composition is a template.** Hero, logo strip, three cards. Nothing
  in the layout came from repair shops, job cards, or the actual content.

## After: the same page, designed from the brief

> **Know where every job stands, without the whiteboard.**
>
> Job cards for repair shops: what came in, who has it, which parts are on
> order, and whether the customer knows it is ready. If you can fill in a
> paper card, you can use this.
>
> [Start a free 14-day trial] - No card required. Set up in about ten minutes.
>
> **From drop-off to pickup**
> Write the job once. The board shows what is waiting on parts, what is on
> the bench, and what is ready, so the person answering the phone can answer
> "is it done yet?" without walking to the back.
>
> **Parts without the sticky notes**
> Order a part from the job it belongs to. When it arrives, the job moves
> back to the bench list on its own. Nothing sits finished-but-forgotten
> because a note fell off the monitor.
>
> **Customers hear it from you first**
> One tap sends the pickup text. No account for the customer, no app to
> install, and the message says your shop's name, not ours.
>
> **Pricing**
> One price per shop, not per person: the amount is stated on the page, with
> what is included and what is not. Cancel from the settings page, without
> calling anyone.

Note what is absent: no logo strip, no testimonials, no statistics. When
real ones exist, they can be added with names and permission. Until then,
specificity carries the page.

### Palette reasoning

Color was derived from the workplace and the job, not from a trend:

- **Base:** warm off-white background and near-black text. Workshops are
  bright; dark hero sections with thin white text fail there and on cheap
  phone screens. High contrast is the aesthetic.
- **One working color:** a deep workshop green, used only for the primary
  action and for "ready" states. When green appears, it means *act* or
  *done*. It is never a background wash.
- **State colors with jobs:** amber means waiting on parts, red means
  overdue, and both always appear with a text label, never as color alone,
  so the board still reads for color-blind users and in grayscale printouts.
- **No gradient.** A flat surface prints well, loads instantly, and does not
  fight the photography of actual benches and job cards that the page uses
  instead of stock imagery.
- Every text and background pairing is checked against WCAG 2.2 AA contrast
  before it ships, including the amber and red labels at small sizes.

### Typography and layout reasoning

- One sturdy sans-serif with large x-height, set at a comfortable size with
  generous line spacing. The reader is standing up, holding a phone, possibly
  with gloves nearby. Delicate type is a usability bug here.
- Hierarchy in grayscale first: headline, one supporting sentence, action,
  then three sections in the order a job actually moves through the shop.
  The page structure mirrors the workflow it sells.
- Sections are separated by space and a rule line, not by floating cards.
  Cards are for things you can pick up and act on, like a job on the board;
  marketing paragraphs are not cards.
- The trial button repeats once, after pricing, with the same words. Same
  action, same label, everywhere.

### Copy rules used

- Name the reader's objects: whiteboard, paper card, sticky note, bench.
  Specific nouns prove the writer knows the work.
- Every sentence answers "what happens" or "what do I do next". Adjectives
  that cannot be checked were deleted.
- State the costs of saying yes: trial length, no card, setup time, price,
  how to cancel. Hiding them reads as a trap to this audience.
- One action per view, labeled with its outcome, not "Get Started".

## Checklist used for this page

- [ ] Could this headline belong to a different product? If yes, rewrite it.
- [ ] Is every claim in the brief, or sourced? Delete anything invented.
- [ ] Does each section describe a capability, not a category?
- [ ] Does every color have a job: action, state, data, or identity?
- [ ] Is hierarchy clear in grayscale, before color is added?
- [ ] Do all text pairings pass WCAG 2.2 AA contrast, checked, not eyeballed?
- [ ] Is state ever shown by color alone? Add a label.
- [ ] Is there one primary action, labeled with what happens next?
- [ ] Are price, trial terms, and cancellation visible without a sales call?
- [ ] Does the layout come from the content, or from a template?
- [ ] Would it still work on a cheap phone, in bright light, one-handed?
- [ ] Are images real and relevant, with alt text that says something?
