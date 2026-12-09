# O.C.C Engineering — Professional App Design System

This document is the visual and interaction foundation for the O.C.C Engineering Android app. It is based on the official Obaid Construction Company logo supplied by the owner.

## Brand rules

- Preserve the official O.C.C logo artwork and proportions. Do not redraw, recolor, stretch, crop, or place it inside an unrelated badge.
- Use the logo's sampled core colors:
  - Deep navy: `#14344A`
  - Construction blue: `#0097E1`
  - White: `#FFFFFF`
  - Cool steel gray: `#E4E9ED`
- Do not introduce yellow or unrelated accent colors.
- Use navy for structure and text, blue for primary actions and active states, white/steel gray for surfaces.
- Keep the interface clean, high-contrast, professional, and comfortable on small Android screens.

## Product structure

Keep four primary destinations:
1. Home
2. Tools
3. Academy
4. Profile

Do not add a separate Projects tab. Project estimation and site reporting belong inside Tools.

## Home dashboard

- Header with the official logo, O.C.C Engineering name, language control, and appearance control.
- A concise welcome area and a clear search entry point.
- Large, readable quick-action cards for calculators, measurement, CAD/design, cost estimation, and AI assistance.
- A compact “recent tools” area and a helpful engineering tip.
- Avoid overcrowding the first screen; show the most-used tools first.

## Tools information architecture

Group tools into clear categories:
- Construction calculators: concrete, cement/sand/aggregate, bricks/blocks, steel weight, plaster, tiles, excavation.
- General engineering: area, volume, unit conversion, percentage, scientific calculator, formulas.
- Drawing and design: 2D/3D design, drawing viewer, PDF export.
- Measurement: camera-assisted approximate measurement with an explicit accuracy disclaimer.
- Project management: BOQ, cost estimate, budget, daily site report, materials reference.
- Structural calculations: beam, column, slab, and foundation tools, only with documented assumptions, units, applicable standards, and engineering review warnings.

## Academy

- Course categories, lesson progress, saved lessons, and short quizzes.
- Pashto and English content support.
- Keep learning content separate from calculation results.

## Visual components

- Rounded cards with restrained elevation and consistent spacing.
- Clear hierarchy: page title, section title, tool title, supporting description.
- Use consistent line icons; avoid mixing emoji and unrelated icon styles.
- Buttons must have clear primary/secondary hierarchy and accessible touch targets.
- Show units beside every engineering input and result.
- Include empty, loading, validation, and error states; never show fabricated calculation results.

## Themes and localization

- Light theme: white and cool-gray surfaces, navy text, blue primary actions.
- Dark theme: deep navy surfaces, light text, blue highlights; preserve contrast.
- Persist the user's selected theme and language.
- Support right-to-left layout for Pashto and left-to-right layout for English, including navigation, form fields, numbers, and icons where direction matters.

## Quality and safety requirements

- Core calculators should work offline.
- Validate inputs and reject impossible or incomplete values.
- Display the formula, units, assumptions, and result together.
- Clearly distinguish approximate camera measurements from survey-grade measurements.
- Structural outputs are preliminary engineering aids, not construction approval.
- Test on narrow Android screens and common screen densities before release.
