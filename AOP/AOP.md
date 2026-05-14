# AOP Slides

Source document for HTML presentation generation.
See `shared/rendering-instructions.md` for rendering rules.

## Rendering Overrides
- **Logo:** Skip logo embedding for this presentation (no logo in nav bar)
- **Tooltips:** Do not use inline tooltips for this presentation

---

## Metadata

- **Title:** AOP
- **Date:** May 2026
- **Version:** 1.0

---

================================================================================
## SLIDE 1: new-innovation
================================================================================

- **Section Tag:** R&D Innovation
- **Title:** New Innovation
- **Description:** Building a unified innovation strategy across Product & R&D
- **Layout:** 3 columns

| Objective | Description | Approach |
|-----------|-------------|----------|
| Unified Innovation Strategy | Align innovation planning across Product & R&D under the new Head of Innovation. Move from ad-hoc experiments to a structured programme driving innovation to GA Products |• Better alignment between innovation and roadmap within Product teams<br>• Product team coverage across all innovation initiatives <br>• Extension of Q-Labs |
| Innovation-to-Customer Pipeline | Establish a clear path from private preview to mature, tested, GA products. Remove blockers that prevent validation and enable co-development of new capabilities with suitable clients. |•  Create pipeline of manageable numbers of suitable customers for components in private and public preview<br>• Suitable interaction with GTM teams on all preview stages  |
| Deliver Innovation Experiments | Deliver at least 5 innovations that result in value|  • Not all experiments will make it to product but we must always aim for value such as new product components, patent applications, or marketable papers (white papers or academic). <br> • Example initiatives: Context Graphs, Scoring Lab, NextGen ER, Applied AI Accelerators & Expert AI Co-Pilots|



================================================================================
## SLIDE 2: innovation-rd
================================================================================

- **Section Tag:** R&D Innovation
- **Title:** A Culture of Innovation in R&D
- **Description:** Embedding innovation practices throughout all R&D teams
- **Layout:** 1 column

### Card: AI-First Product Design
Make AI a default consideration in all new component design (i.e. embedded in our product, not only used in the build of it).

- Consider a full range of AI methods from generative AI to ML to graph intelligence
- Deliverables include AI Accelerators and Expert AI Co-Pilots

> **Considerations**
> - Investors and clients increasingly expect responsible AI adoption as essential to remain competitive. 
> - Some organisations will lag. We may need higher TCO options (e.g. manual config if Agent is rejected, or maintaining an older component)
> - Proving and documenting AI component efficacy will be essential
> - AI-first does not mean using AI where there is no advantage

### Card: Broaden Innovation Days
Scale innovation days consistently across all R&D teams, targeting 75% participation. Build on successes in Parsers and DevEx teams; track conversion to roadmap items.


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

### Navigation

- **Logo Mark:** None (no logo for this presentation)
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
