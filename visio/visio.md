# Vision Slides

Source document for HTML presentation generation.
See `shared/rendering-instructions.md` for rendering rules.

---

## Metadata

- **Title:** Product Vision
- **Date:** Q2 2026
- **Version:** 1.0

---

## Navigation Labels

| Slide ID | Nav Label |
|----------|-----------|
| intro | Introduction |
| pillars | Strategic Pillars |
| roadmap | Roadmap |

================================================================================
## SLIDE 1: intro
================================================================================

- **Section Tag:** Overview
- **Title:** Product Vision
- **Description:** Our direction for the next year

### Context

This slide introduces the vision and sets the stage for the strategic discussion.

### Card: Mission
Our mission is to deliver exceptional value through innovation and execution.

- Clear objectives
- Measurable outcomes
- Customer focus

### Card: Scope
This vision covers the next 12 months of product development.

- Core platform enhancements
- New feature launches
- Integration expansions

================================================================================
## SLIDE 2: pillars
================================================================================

- **Section Tag:** Strategy
- **Title:** Strategic Pillars
- **Description:** Three pillars driving our roadmap
- **Layout:** 3 columns

| Pillar | Focus | Outcomes |
|--------|-------|----------|
| Innovation | Lead with new capabilities that differentiate us in the market | • 3 new features per quarter<br>• Patent applications<br>• Customer co-development |
| Quality | Ensure reliability and performance at scale | • 99.9% uptime<br>• Sub-second response times<br>• Zero critical bugs |
| Growth | Expand reach and adoption | • 50% YoY user growth<br>• New market segments<br>• Partner ecosystem |

================================================================================
## SLIDE 3: roadmap
================================================================================

- **Section Tag:** Execution
- **Title:** Roadmap Overview
- **Description:** Key milestones and deliverables
- **Layout:** 1 column

### Card: Q1 - Foundation
Establish core capabilities and infrastructure improvements.

- Platform stability enhancements
- Developer experience improvements
- Security hardening

> **Considerations**
> - Team capacity constraints in January
> - Dependencies on external vendors
> - Compliance requirements

### Card: Q2 - Launch
Deliver flagship features and expand integrations.

- Major feature release
- API v2 general availability
- Partner integrations

================================================================================
================================================================================
## FORMATTING SPECIFICATION
================================================================================
================================================================================

Do not modify this section unless changing the visual design.

---

### Color Palette

| Name | Hex | Usage |
|------|-----|-------|
| Black | #000000 | — |
| Deep Purple | #210C33 | Nav backgrounds, tooltips |
| Brand Purple | #30124B | Headers, nav backgrounds |
| Mid Purple | #571E8D | Gradients, secondary elements |
| Accent Purple | #9A58DA | Interactive elements, highlights |
| Light Purple | #C9A0F0 | Light accents |
| Teal | #1AE2BF | Primary accent, CTAs, success states |
| Teal Dark | #15B89C | Teal hover states |
| Amber | #FFC000 | Warnings, attention |
| White | #FFFFFF | Text on dark backgrounds |
| Off White | #F7F5FA | Alt backgrounds |
| Light Gray | #E8E4ED | Borders, dividers |

---

### Typography

- **Font Family:** Inter (Google Fonts), fallback to system sans-serif
- **Hero Title:** clamp(32px, 4vw, 48px), weight 800, letter-spacing -1px
- **Section Title (h2):** clamp(28px, 3vw, 40px), weight 700, letter-spacing -0.5px
- **Card Title (h3):** 18px, weight 700, color Teal
- **Body Text:** 16px, weight 400, color white at 80% opacity
- **Italic text (*text*):** Teal color, italic style
- **Bold text (**text**):** Accent Purple color, weight 600
- **Section Tag:** 11px, weight 700, uppercase, letter-spacing 2px, color Teal
- **Tooltip:** 12px, weight 400, normal case

---

### Layout

- **Page Background:** Brand Purple (#30124B)
- **Ambient Overlay:** Radial gradient from Mid Purple at 30% opacity
- **Navigation Bar:** Fixed top, height 64px, background Brand Purple at 95% opacity with 20px blur backdrop
- **Slide Padding:** 100px top, 60px sides, 60px bottom
- **Slide Behavior:** Scroll snap mandatory on Y axis

---

### Detail Slides

- **Section Tag:** Teal text, Teal background at 15% opacity, 6px 14px padding, 4px border radius
- **Header Alignment:** Left
- **Header Margin:** 24px bottom
- **Description:** 16px, white at 70% opacity, max-width 600px, left-aligned

---

### Cards

- **Background:** Accent Purple at 15% opacity
- **Border:** White at 10% opacity, 1px solid
- **Border Radius:** 16px
- **Padding:** 32px
- **Hover Border:** Teal
- **Hover Background:** Accent Purple at 22% opacity
- **Card Title:** Teal, 18px, weight 700, margin-bottom 16px

---

### Bullet Lists

- **Bullet:** 8px circle, Teal fill
- **Text:** 16px, white at 80% opacity
- **Spacing:** 12px between items
- **Bullet Position:** Flex start with 12px gap, bullet margin-top 6px

---

### Inline Tooltips

- **Syntax:** `[tip: tooltip text]` at end of bullet item
- **Icon:** 14px circle, Teal at 20% background, "?" in Teal, 6px left margin
- **Popup:** Deep Purple background, white text, 12px font, 220px width
- **Border:** Teal at 30% opacity
- **Position:** Above icon, centered, with arrow pointing down
- **Trigger:** Hover

---

### Navigation

- **Logo Mark:** 32px height, links to first slide
- **Nav Title:** 16px, weight 600, white
- **Nav Links:** 12px, weight 500, white at 70% opacity, 8px 12px padding
- **Active/Hover:** White text, Purple background at 20% opacity

---

### Slide Indicator Dots

- **Position:** Fixed right 24px, vertically centered
- **Dot Size:** 10px circle
- **Default:** White at 30% opacity
- **Active:** Teal, scale 1.3
- **Hover:** White at 60% opacity

---

### Home Button

- **Position:** Fixed bottom 32px, right 32px
- **Size:** 56px circle
- **Background:** Teal-to-Purple gradient
- **Icon:** White home icon, 24px (SVG path: `M10 20v-6h4v6h5v-8h3L12 3 2 12h3v8z`)
- **Shadow:** Teal glow, 4px blur 20px spread at 30% opacity
- **Visibility:** Hidden on first slide, visible on all others
- **Hover:** Scale 1.1, increased shadow

---

### Responsive Breakpoints

| Breakpoint | Changes |
|------------|---------|
| <= 900px | 2-col and 3-col grids become 1 column |
| <= 768px | Slide padding reduces to 80px 24px 40px; Nav links hidden; Slide indicator hidden |

---

### Interactive Behavior (JavaScript)

#### Scroll Tracking
- Use IntersectionObserver with 50% threshold to detect which slide is in view
- When a slide becomes visible:
  - Add `active` class to corresponding nav link (matches `href="#slide-id"`)
  - Add `active` class to corresponding slide indicator dot
  - Show/hide home button based on whether current slide is first

#### Navigation
- All nav links and slide dots navigate via anchor links
- Smooth scroll behavior enabled via CSS `scroll-behavior: smooth`
- Logo mark links to first slide
