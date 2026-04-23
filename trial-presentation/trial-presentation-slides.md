# Trial Presentation Slides

Source document for HTML presentation generation.
See `shared/rendering-instructions.md` for rendering rules.

---

## Metadata

- **Title:** Trial Presentation
- **Date:** April 2026
- **Version:** 1.0

---

## Navigation Labels

| Slide ID | Nav Label |
|----------|-----------|
| intro | Introduction |
| effective-presentations | Effective Presentations |
| quantexa-visuals | Quantexa Visuals |

================================================================================
## SLIDE 1: intro
================================================================================

- **Section Tag:** Introduction
- **Title:** Trial Presentation
- **Description:** A template presentation to get started
- **Layout:** 2 columns

### Context

This is a trial presentation mainly to see if this approach works. There are a few general requirements.

### Card: User Experience
- It should be really nice to work with the md file as a user to manually edit a presentation
- Re-rendering should be entirely automatic, earlier feedback should be well remembered
- Automated generation of content in the markdown should also be easy

### Card: Great Presentations
- The output needs to look great by default
- It should be very easy to give feedback or make manual updates 

================================================================================
## SLIDE 2: effective-presentations
================================================================================

- **Section Tag:** Best Practices
- **Title:** Keys to Effective Presentations
- **Description:** Principles that make presentations memorable and impactful
- **Layout:** 3 columns

### Context

Great presentations balance clarity, engagement, and purpose. These principles apply whether presenting to executives, clients, or technical teams.

### Card: Clear Structure
- Lead with your key message upfront
- Use the rule of three for memorable points
- End with a clear call to action

### Card: Visual Impact
- One idea per slide keeps focus sharp
- Use whitespace generously
- Charts and visuals beat bullet points

### Card: Audience Connection
- Know your audience's priorities
- Tell stories to make data memorable
- Anticipate questions and objections

================================================================================
## SLIDE 3: quantexa-visuals
================================================================================

- **Section Tag:** Platform
- **Title:** Quantexa Visual Identity
- **Description:** Sample imagery from the Quantexa Decision Intelligence Platform
- **Layout:** 2 columns

### Context

These images showcase Quantexa's platform capabilities and brand aesthetic, featuring data visualization, collaborative decision-making, and the unified platform architecture.

### Card: Platform Architecture
![Quantexa Markitecture](https://a-us.storyblok.com/f/1012896/1928x729/1dbff45fb9/markitecture.svg)

### Card: Data Visualization
![Person viewing flowchart](https://a-us.storyblok.com/f/1012896/1920x1080/76072c94b2/man-computer-visualisation.jpg)

### Card: Collaborative Decisions
![Decision augmentation](https://a-us.storyblok.com/f/1012896/1920x1080/4e8cbf4b94/decision-augmentation.jpeg)

### Card: AI-Ready Data
![Q on data](https://a-us.storyblok.com/f/1012896/480x788/eb6c044102/q-on-data.jpg)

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
| Deep Purple | #210C33 | Primary background, darkest shade |
| Brand Purple | #30124B | Headers, nav backgrounds |
| Mid Purple | #571E8D | Gradients, secondary elements |
| Accent Purple | #9A58DA | Interactive elements, highlights |
| Light Purple | #C9A0F0 | Light accents |
| Teal | #1AE2BF | Primary accent, CTAs, success states (status: green) |
| Teal Dark | #15B89C | Teal hover states |
| Amber | #FFC000 | Warnings, attention (status: amber) |
| Status Red | #E85A5A | Status indicator for early/planned items |
| White | #FFFFFF | Text on dark backgrounds |
| Off White | #F7F5FA | Alt backgrounds |
| Light Gray | #E8E4ED | Borders, dividers |

---

### Typography

- **Font Family:** Inter (Google Fonts), fallback to system sans-serif
- **Hero Title:** clamp(32px, 4vw, 48px), weight 800, letter-spacing -1px
- **Section Title (h2):** clamp(28px, 3vw, 40px), weight 700, letter-spacing -0.5px
- **Card Title (h3):** 18px, weight 700, color Teal
- **Body Text:** 14px, weight 400, color white at 80% opacity
- **Italic text (*text*):** Teal color, italic style
- **Bold text (**text**):** Accent Purple color, weight 600
- **Section Tag:** 11px, weight 700, uppercase, letter-spacing 2px, color Teal
- **Tooltip:** 12px, weight 400, normal case

---

### Layout

- **Page Background:** Fixed gradient from Deep Purple (0%) to Brand Purple (40%) to Mid Purple (100%), angle 160deg
- **Ambient Overlay:** Two radial gradients - Teal at 30% 70% position, Accent Purple at 70% 30% position, both at low opacity
- **Navigation Bar:** Fixed top, height 64px, background Deep Purple at 95% opacity with 20px blur backdrop
- **Slide Padding:** 100px top, 60px sides, 60px bottom
- **Slide Behavior:** Scroll snap mandatory on Y axis

---

### Detail Slides

- **Section Tag:** Teal text, Teal background at 15% opacity, 6px 14px padding, 4px border radius
- **Header Alignment:** Center
- **Description:** 16px, white at 70% opacity, max-width 600px, centered

---

### Cards

- **Background:** White at 6% opacity
- **Border:** White at 10% opacity, 1px solid
- **Border Radius:** 16px
- **Padding:** 32px
- **Hover Border:** Teal
- **Hover Background:** White at 10% opacity
- **Card Title:** Teal, 18px, weight 700, margin-bottom 16px

---

### Bullet Lists

- **Bullet:** 8px circle, Teal fill
- **Text:** 14px, white at 80% opacity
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

### Benefits Cards

- **Layout:** 3 column grid, 20px gap, max-width 1000px
- **Card Padding:** 24px
- **Border Radius:** 12px
- **Title:** 14px, weight 700, Teal
- **Description:** 13px, white at 70% opacity
- **Alignment:** Center text

---

### Navigation

- **Logo Mark:** 36px square, Teal-to-Purple gradient, 8px border radius, "Q" in white 800 weight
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
| ≤ 900px | 2-col and 3-col grids become 1 column |
| ≤ 768px | Slide padding reduces to 80px 24px 40px; Nav links hidden; Slide indicator hidden |
| ≤ 600px | Benefits grid becomes 1 column |

---

### Interactive Behavior (JavaScript)

#### Scroll Tracking
- Use IntersectionObserver with 50% threshold to detect which slide is in view
- When a slide becomes visible:
  - Add `active` class to corresponding nav link (matches `href="#slide-id"`)
  - Add `active` class to corresponding slide indicator dot
  - Show/hide home button based on whether current slide is first slide

#### Navigation
- All nav links and slide dots navigate via anchor links
- Smooth scroll behavior enabled via CSS `scroll-behavior: smooth`
- Logo mark links to first slide
