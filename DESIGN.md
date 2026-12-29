---
name: Маршрут
description: Wayfinding signs and one line that runs through every page.
colors:
  sign-green: "#0b4a3b"
  sign-green-raised: "#0f5d4a"
  sign-green-hover: "#13705a"
  route-yellow: "#ffcb2e"
  route-yellow-hover: "#ffd95f"
  white: "#ffffff"
  mist: "#e9f2ee"
  mint: "#cfe6dc"
  ink: "#0c241d"
  ink-soft: "#41594f"
typography:
  display:
    fontFamily: "Golos Text, sans-serif"
    fontSize: "clamp(2.05rem, 11.4vw, 5.25rem)"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.03em"
  display-long:
    fontFamily: "Golos Text, sans-serif"
    fontSize: "clamp(1.85rem, 9.6vw, 4.125rem)"
    fontWeight: 800
    lineHeight: 1.04
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Golos Text, sans-serif"
    fontSize: "clamp(1.9rem, 1.4rem + 2.2vw, 2.75rem)"
    fontWeight: 800
    lineHeight: 1.08
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Golos Text, sans-serif"
    fontSize: "1.3125rem"
    fontWeight: 700
    lineHeight: 1.25
  body:
    fontFamily: "Golos Text, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Golos Text, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
rounded:
  chip: "4px"
  switch: "6px"
  button: "8px"
  sign: "10px"
  diagram: "12px"
spacing:
  section: "72px"
  section-narrow: "54px"
  content-start: "160px"
  content-start-narrow: "54px"
components:
  sign:
    backgroundColor: "{colors.sign-green-raised}"
    textColor: "{colors.white}"
    padding: "17px 22px"
  sign-hover:
    backgroundColor: "{colors.sign-green-hover}"
  sign-main:
    backgroundColor: "{colors.route-yellow}"
    textColor: "{colors.ink}"
    padding: "17px 22px"
  sign-main-hover:
    backgroundColor: "{colors.route-yellow-hover}"
  button-main:
    backgroundColor: "{colors.route-yellow}"
    textColor: "{colors.ink}"
    rounded: "{rounded.button}"
    padding: "15px 24px"
  button-outline:
    textColor: "{colors.white}"
    rounded: "{rounded.button}"
    padding: "15px 24px"
  years-chip:
    backgroundColor: "{colors.mist}"
    textColor: "{colors.ink}"
    rounded: "{rounded.chip}"
    padding: "1px 7px"
---

# Design System: Маршрут

Written from the site as built in Milestone 2. The CSS lives in `web/src/styles/global.css` and in the components under `web/src/components/`; if this file and the CSS disagree, the CSS is right.

## Overview

**Creative North Star: "The route"**

The page reads like the signs in a well-run station. A visitor with one minute sees who this is, where to go and which sign leads to the CV. One yellow line starts at the name, passes every section and ends at the contact stop, so the page always shows that it goes somewhere.

The look is flat, large and plain. Colour marks function: green is a sign, yellow is the route or the one main action, white is where the reading happens. There is no decoration beside the line and its stops.

**Key Characteristics:**

- One continuous line down the left side of every page
- Green fields at the start and the end, white between them
- Heavy, tight headings and quiet body text in one family
- Links that matter look like signs, with a drawn arrow
- One light theme; no JavaScript

## Colors

Deep green and signal yellow, with greens in every neutral.

### Primary

- **Sign Green** (`sign-green`): hero, header, footer and diagram fields.
- **Raised Sign Green** (`sign-green-raised`): signs on a green field; `sign-green-hover` when pointed at.

### Secondary

- **Route Yellow** (`route-yellow`): the line, the halts, the role under the name, the one main action. Always with ink text on it.

### Neutral

- **White** and **Ink**: the reading surface and its text.
- **Soft Ink** (`ink-soft`): notes, dates and technologies on white.
- **Mint** (`mint`): secondary text on green.
- **Mist** (`mist`): dividers, code and the chips with years.

### Named Rules

**The One Yellow Action Rule.** A group of links has at most one yellow link. On the home page it is the CV.

**The Tinted Quiet Text Rule.** Secondary text is mint on green and soft ink on white, never grey and never transparent.

## Typography

**Font:** Golos Text, a variable font drawn for Russian and Latin, self-hosted as one 48 KB WOFF2 file and preloaded. A metric-adjusted Arial stands in while it loads. Numbers are tabular.

### Hierarchy

- **Display** (800): the name on the home page and short page titles. The role follows at half the size, in yellow, inside the same h1.
- **Display long** (800, at most 14ch): titles of case studies.
- **Headline** (800): one per stop.
- **Title** (700): projects, jobs and skill groups.
- **Body** (400, at most 66ch).
- **Label** (400, 16px): notes and dates. Nothing in the page body is smaller than 16px; the exceptions are on narrow screens: the demo link in the header (15px), table headings (14px) and the words in diagrams, which scale with the drawing.

## Layout

One column in a centred container of at most 1280px. Content starts 160px from the left edge and ends 56px from the right; the line runs at 76px and is 12px wide. Up to 760px wide the values are 54px, 18px, 16px and 8px.

Three breakpoints: 761px (line and padding, skills in two columns, years beside jobs, the portrait beside both hero paragraphs), 961px (header in one row, projects in three columns, the wide diagrams) and 1200px (hero in two columns, once the longest name fits beside the signs). Sections are separated by 72px, or 54px on narrow screens. Everything holds from 320 to 2560px.

## Elevation & Depth

No shadows. Depth is tone only: raised green on green. The ring around a stop on a green field is drawn with a solid `box-shadow` (`0 0 0 5px`) in yellow; it is a line, not a shadow.

## Shapes

Circles belong to stops and to nothing else. Signs and buttons have small corners (8 to 10px); a stack of signs is rounded as one board, with 2px gaps inside. Icons are drawn arrows with a 5px stroke on a 40px grid and square ends.

## Components

### Route line, stop and halt

`.wrap` draws the line. `.stop` on a heading adds a ring centred on the line (40px, or 28px on narrow screens). `.halt` on a list entry adds a short tick. On load, the first part of the line is drawn downwards once (700ms); with reduced motion it is simply there.

### Signs

Full-width links with an arrow, a name and a short note. Down means further on this page, right means another page, down onto a bar means a file. Focus is an outline inside the sign.

### Portrait

Home page only: beside the hero text, 208px wide, or 116px beside the availability line on narrow screens. Small corners like a sign (10px), never a circle. It must not push the signs off the first screen of a phone.

### Buttons

Yellow for the main action, a 2px white outline for the other one. Used in the footer, on the about page and for a project's code.

### Header

Name, demo link, three pages and the language switch. The current page is underlined and has `aria-current`. The switch leads to the same page and is written in the language it leads to.

### Diagrams

Architecture drawn as a route on a green field: stops are parts, arrows show direction, a dashed line is a side connection or a part that does not work. Each has a wide and a tall drawing with the same words from `docs/content`, and a text alternative.

### Years

A skill followed by a mist chip with the number of years.

## Do's and Don'ts

### Do:

- **Do** start every section with a `.stop` heading, so the line has a reason to pass it.
- **Do** keep focus visible: a 3px outline, ink on white and white on green.
- **Do** check new Russian words at 320px; they are longer than the English ones.
- **Do** take texts from `docs/content`, including the words in diagrams.

### Don't:

- **Don't** put a second yellow action in one group.
- **Don't** break the line with a full-width block; only diagrams on narrow screens may cover it.
- **Don't** add inline styles or scripts: the content security policy blocks them.
- **Don't** use skill bars, rings or percentages. Years are numbers from the CV.
- **Don't** load anything from another site.
