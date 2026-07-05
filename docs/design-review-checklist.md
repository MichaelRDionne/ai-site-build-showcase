# Design Review Checklist — Healthcare Landing Pages

A short, opinionated checklist for reviewing AI-generated healthcare landing pages before they ship. The goal is workflow fit and honest scope first, visual polish second. Most AI drafts fail on the claims, not the layout.

## 1. Claims and Safety

- [ ] No guaranteed outcomes (no "get certified in weeks", "advance your career", implied results).
- [ ] Availability is stated honestly (pre-launch, waitlist, and enrollment states are not blurred together).
- [ ] No implied clinical placement, licensure, or accreditation the offer cannot back.
- [ ] Urgency language ("secure your spot", "act now") is removed unless the constraint is real.
- [ ] Scope of the offer is concrete and legible above the fold.

## 2. Audience and Decision

- [ ] The first screen answers "what is this and is it for me?" without scrolling.
- [ ] The primary call to action matches the reader's actual next step (learn more vs. join vs. contact).
- [ ] Trust signals appear before the call to action, not after.
- [ ] Copy uses plain language, not marketing filler or clinical jargon.

## 3. Structure and Hierarchy

- [ ] Page hierarchy was drafted before styling; visual weight follows importance.
- [ ] One primary action per screen; secondary actions are visibly secondary.
- [ ] Sections are scannable — headings carry meaning on their own.
- [ ] Content order supports the decision, not the sales funnel.

## 4. Accessibility and Robustness

- [ ] Semantic headings (`h1` → `h2` …) in order, one `h1` per page.
- [ ] Color contrast meets WCAG AA for body and interactive text.
- [ ] Interactive elements are keyboard reachable and have visible focus.
- [ ] Images and icons have meaningful `alt` text or are marked decorative.
- [ ] Layout holds up at 320px width and reflows without horizontal scroll.

## 5. Data and Privacy

- [ ] No real patient data, business data, or production screenshots.
- [ ] Any sample data is clearly synthetic.
- [ ] Forms collect only what the stated next step requires.

## How to Use

Run the checklist against the first AI draft, note which items fail, and record the fix in the case study's Before / After Iteration section. The failures are the interesting part — they show where the naive prompt optimized for the wrong thing.
