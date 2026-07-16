# UI and interaction direction

## Contents

1. Design thesis
2. Token system
3. Interaction states
4. AI appearance checklist
5. Redesign workflow

## Design thesis

Define:

- Platform character: native, editorial, dense utility, media-first, calm dashboard, or another explicit direction.
- Information density appropriate to the task.
- One accent strategy.
- One surface hierarchy.
- Motion purpose.

Borrow principles from references, not their decoration.

## Token system

Define before broad page work:

- 4–6 spacing values.
- 3–5 text styles.
- 3–4 radii.
- 3 surface levels.
- Semantic colors for accent, success, warning, danger, focus, and disabled.
- Standard control heights.
- Motion durations and easing.

Hardcoded values are allowed only for genuine component geometry. Repeated values must become tokens.

## Interaction states

Verify:

- First run and onboarding.
- Empty, loading, partial, error, offline, expired authentication.
- Long names, large lists, narrow windows, high DPI, and localization.
- Keyboard navigation, visible focus, screen reader labels, contrast, reduced motion.
- Destructive confirmation, progress, cancellation, retry, and rollback.

## AI appearance checklist

Remove or justify:

- Welcome hero plus generic metric cards.
- Cards nested inside cards.
- Decorative gradients, glows, blur, and oversized rounding.
- Excess badges and explanatory microcopy.
- Every page using a different spacing scale.
- Settings exposing implementation details rather than user decisions.
- Empty states that only say “No data.”
- Visual changes implemented through repeated `!important` and pixel patches.

Use real content and representative worst-case data when reviewing screenshots.

## Redesign workflow

1. Record current screenshots and behavior.
2. Identify the primary task and remove secondary competition.
3. Create tokens and primitives.
4. Redesign one complete flow.
5. Compare before/after at all relevant sizes.
6. Test keyboard and error states.
7. Diff against upstream and classify inherited versus new behavior.
8. Expand only after the representative flow is accepted.
