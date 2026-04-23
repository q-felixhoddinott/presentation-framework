# Analytical Vision Slides

Source document for HTML presentation generation.

---

## RENDERING INSTRUCTIONS

Follow these rules exactly when generating HTML from this document:

### Order
1. Render slides in the exact order they appear in this document (SLIDE 1, SLIDE 2, etc.)
2. Within each slide, render elements in the exact order they appear under that slide heading
3. Never reorder elements for aesthetic reasons

### Content Mapping
- Each `## SLIDE N: id` block becomes a `<section id="id">` element
- Each `### Card: Title` becomes a card with that title and the bullet list below it
- Each `### Benefit: Title` becomes a benefit card with the paragraph below as description
- Bullet items with `→` render as feature → benefit (arrow preserved in output)
- Bullet items with `[tip: text]` render with a tooltip icon showing text on hover
- Tables define structured data (matrix cells, vision pillars) - preserve row order
- Cards can have varying numbers of items - don't pad to force consistency

### Formatting
- Apply styles from the FORMATTING SPECIFICATION section exactly as defined
- Do not invent new styles or modify existing ones
- Use the exact color hex codes, font sizes, spacing values specified

### Inline Styling
- `[teal: text]` renders text in Teal (#1AE2BF)
- `[purple: text]` renders text in Accent Purple (#9A58DA)
- `[bold: text]` renders text in bold (weight 600)
- Styles can combine: `[teal bold: text]` for teal bold text

### Navigation
- Regenerate navigation elements from current document on each render:
  - Nav bar links: One link per slide, using Navigation Labels table for text (or slide title if no label defined)
  - Slide indicator dots: One dot per slide, in document order
- All slides must appear in both nav links and slide dots
- Matrix cells link to their "Links To" slide ID

### Comments
- Single line: `// comment text`
- Multi-line/section: `<!-- comment text -->`
- Both are ignored during rendering
- Use for notes, TODOs, or explanations that should not appear in HTML

### Formatting Hints
- `[click-hint: text]` renders as a small hint at bottom-right of element (10px uppercase, 40% opacity)
- `[tip: text]` renders as a tooltip icon with hover popup
- `[full-width]` on a card makes it span all columns in the grid
- To use literal brackets, escape with backslash: `\[not a hint\]`

### Card Layout
- In 2-column layouts: even number of cards renders as grid (e.g., 4 cards = 2×2); odd number makes final card span full width
- Use `[full-width]` to force any card to span all columns regardless of position
- Use `[flow]` on a slide to add arrows (→) between cards in a row, indicating sequential process

### Clickable Links
- Markdown links `[text](url)` render as styled anchor elements
- Internal links use `#slide-id` format (e.g., `[Next →](#dev-use-capabilities)`)
- Continuation hints (e.g., `Next: [What We Provide →](#dev-use-capabilities)`) render as navigation prompts

### Consistency
- If regenerating, produce identical HTML for identical markdown input
- Only change HTML output when markdown content or formatting spec changes

### Regeneration
- HTML is regenerated only when explicitly prompted by the user (e.g., "regenerate", "render now")
- Do not regenerate after markdown edits unless explicitly asked
- This markdown is the single source of truth; always follow it exactly
- If existing HTML differs from current markdown, the markdown is correct — regenerate from markdown, do not preserve old HTML behavior
- Do not manually edit the HTML file directly; all changes flow from this markdown
- When regenerating:
  1. Run `git diff` on this file to identify changes since last commit
  2. Ensure all changes are reflected in regenerated HTML
  3. Commit both markdown and HTML changes together
  4. Push to remote

### Proofreading
- When regenerating, automatically fix typos and basic wording improvements in the markdown (e.g., spelling errors, missing words, awkward phrasing)
- Apply these fixes directly without asking for confirmation
- For significant content changes (new ideas, restructuring, removing content), query the user before making changes
- Update the markdown file with fixes before generating HTML

---

## Metadata

- **Title:** Analytics Vision
- **Subtitle:** Analytical Vision
- **Date:** April 2026
- **Version:** 1.2

---

## Navigation Labels

| Slide ID | Nav Label |
|----------|-----------|
| matrix | Overview |
| dev-create | Dev: Create |
| prod-create | Prod: Create |
| dev-use-workflow | Dev: Use I |
| dev-use-capabilities | Dev: Use II |
| prod-use | Prod: Use |
| benefits | Benefits |
| status | Roadmap |


================================================================================
## SLIDE 1: matrix
================================================================================

### North Star


> [teal: Quantexa North Star:] To empower organizations to drive confident decision-making with trusted, context-driven data and AI. 

### Introduction

Analytics must enable the North Star throughout both the [teal bold: data lifecycle] and the [purple bold: development lifecycle], optimising decision intelligence in terms of both quality and efficiency.

### Matrix Column Headers

| Column | Label | Tooltip |
|--------|-------|---------|
| Left | Create Context | Transform raw data into Quantexa context. Customer configured out-of-the-box logic to create the entities, graphs, scores and derived characteristics that inform decision-making.  |
| Right | Use Context | Facilitate customer USPs through custom contextual decisions. |

### Matrix Row Headers

| Row | Label | Tooltip |
|-----|-------|---------|
| Top | Development | Configure the platform and the logic it serves. Tune, test, and validate before deploying to production. |
| Bottom | Production | Run logic at scale with operational reliability. |
// Real-time decisions, monitoring, and continuous improvement. 

### Matrix Cells

| Row | Column | Title | Summary | Links To |
|-----|--------|-------|---------|----------|
| Development | Create Context | Configure & Build | Efficient platform configuration maximising quality of context [click-hint: Click to explore →] | dev-create |
| Development | Use Context | Discover & Develop | Designing decision logic using breadth of approaches: rules, to ML, to AI, to decision processes [click-hint: Click to explore →] | dev-use |
| Production | Create Context | Enrich & Connect | Transforming raw data into actionable intelligence at scale [click-hint: Click to explore →] | prod-create |
| Production | Use Context | Decide, Act & Measure | Reliable execution of timely decisions at scale [click-hint: Click to explore →] | prod-use |

### Mini Matrix Definition

The mini matrix appears on slides 2-6 as a compact navigation reference. Define once here; each detail slide references it.

| Row | Column | Short Title | Links To |
|-----|--------|-------------|----------|
| Dev | Create | Configure & Build | dev-create |
| Dev | Use | Discover & Develop | dev-use-workflow |
| Prod | Create | Enrich & Connect | prod-create |
| Prod | Use | Decide & Act | prod-use |


================================================================================
## SLIDE 2: dev-create
================================================================================

- **Section Tag:** Development × Create Context
- **Title:** Configure & Build
- **Description:** Accelerate platform configuration and improve quality of output
- **Layout:** 2 columns
- **Mini Matrix:** dev-create [active]

### Context

Analytics as an accelerator for Quantexa 3.0 initiatives (reduced TCO, faster time to value, fewer specialist skills required, etc.). Additionally, certain R&D functionality might be more easily developed at high quality through models rather than code. Example functionality available, planned or discussed:

### Card: Automated Development [tip: AI-assisted rather than pure analytics]
- AI-based ETL generation
- Schema inference improving efficiency and quality

### Card: Quality Measurement
- Objective measurement of feature quality to prioritise effort based on impact (e.g. entity Quality)
- Performance monitoring to prove ongoing efficacy, identify issues early, and ease governance

### Card: Models to Replace Code
- Single/few-shot models define deterministic logic from data examples rather than exhaustive code (e.g. advanced parsers)

### Card: Iterative Development and Tuning
- Rapid feedback cycles enabling faster convergence
- Temporal data for more robust and accurate measurement
- A/B testing for confident configuration choices

================================================================================
## SLIDE 3: prod-create
================================================================================

- **Section Tag:** Production × Create Context
- **Title:** Enrich & Connect
- **Description:** Transform raw data into actionable intelligence at scale
- **Layout:** 2 columns
- **Mini Matrix:** prod-create [active]

### Context
Production features using analytics to increase the value of the platform. Development in this space is about maintaining competitive advantages rather than new strategic direction. All features should represent Quantexa USPs; commodity capabilities should be incorporated through open APIs. 


### Card: Data Ingestion
- Text-to-networks transformation
- Intelligent parsing and extraction
// - Multi-format handling at scale

### Card: Entity Resolution
- Fuzzy matching algorithms
- Probabilistic linkage
- Hedgehog linking
// - Identity unification across sources

### Card: Graphs
- Relationship groups (households, hierarchies)
- Influence networks (pagerank)

### Card: Contextual Enrichment
- OOTB scoring and Feature generation
- Prebuilt reusable models (SMEs, Shells )
- Behavioral pattern detection (graph anomalies etc)


 

================================================================================
## SLIDE 4: dev-use-workflow
================================================================================

- **Section Tag:** Development × Use Context
- **Title:** What we enable
- **Description:** Supporting the analytical lifecycle for  contextual analytics and decisioning.
- **Layout:** 3 columns [flow]
- **Mini Matrix:** dev-use-workflow [active]

### Context
Enable our customers in their development of contextual decisions. Supporting all users from business users configuring predesigned logic, to full range of Data Science methods.

### Card: Discovery
- Identify relevant context
- Data-driven discovery of decision strategies
- Rapid prototyping against real data

### Card: Develop
- Tune out-of-the-box decision logic
- Agile development and tuning of rules, models and decision flows
- Accessible tools, Python, notebooks, ML frameworks

### Card: Evaluate & Document
- Validate against historical data
- Compare approaches systematically
- Record objectively measured performance and development decisions. 

### Continuation Hint
Next: [What We Provide →](#dev-use-capabilities)

================================================================================
## SLIDE 5: dev-use-capabilities
================================================================================

- **Section Tag:** Development × Use Context
- **Title:** What We Provide
- **Description:** Sandpit capabilities enabling the analytical lifecycle
- **Layout:** 2 columns
- **Mini Matrix:** dev-use-workflow [active]

### Context
Introduce a development area which allows our customers to prototype, evaluate and validate different decision logic. Focus on serving third party tools with appropriate interfaces to the contextual data uniquely provided by Quantexa.

### Card: Temporal Data Views
- Historical context over multiple points in time, efficiently calculated.
- What-if analysis and backtesting for decisions made at multiple points-in-time
- Unlocks Machine Learning based on contextual data

### Card: Security & Access
- IT-managed 'good enough' security [tip: Pragmatic security provides fewer capabilities than dynamic but overcomes the open door approach]
- Masking / censorship capabilities (PII)
- Role-based access to sensitive data

### Card: Catalog & Semantic Layer
- Unified view of entities, graphs, scores
- Feature store for reusable artifacts
- Data simplification for development

### Card: Analytical Tooling
- Open interfaces to native Data Science capabilities
- Proprietary tools where USP exists, e.g. Graph tooling, sampling strategies

### Card: Enterprise-Quality Decisions
- Model monitoring approaches
- Capture of development decision points to efficiently generate model documentation  

### Card: Deployment
- Effective deployment of rapid prototypes to production.
- Address use cases such as streaming through AI development. 

================================================================================
## SLIDE 6: prod-use
================================================================================

- **Section Tag:** Production × Use Context
- **Title:** Decide & Act
- **Description:** Execute decisions with confidence at scale
- **Layout:** 2 columns
- **Mini Matrix:** prod-use [active]

### Context
Production is where decision logic is operationalized at scale. This includes efficient operationalisation of complex analytical capabilities. Analytics further supports by capturing decision traces for governance and learning, and monitoring ongoing effectiveness to trigger retraining when needed.

### Card: Decision Execution
- Run decision logic against live contextual data at scale in a timely manner
- Efficient deployment of expensive algorithms in appropriate architectures

### Card: Decision Tracing
- Capture decision points, rationale, and contributing factors
- Audit trail for governance and explainability
- Outcome linkage for feedback loops

### Card: Model Monitoring
- Drift detection across features and predictions
- Accuracy degradation tracking and alerting
- Identify retraining requirements before impact

### Card: Continuous Improvement
- Outcome-driven model refinement
- Automated retraining triggers
- A/B testing in production


================================================================================
## SLIDE 7: status and next steps
================================================================================

- **Section Tag:** Roadmap
- **Title:** Current status and next steps
- **Description:** Existing and planned functionality

### Context
There is incomplete inclusion of this functionality in existing roadmap.  

### Matrix

| Row | Column | Title | Summary | Status | Links To |
|-----|--------|-------|---------|--------|----------|
| Development | Create Context | Configure & Build | Key focus for Q3, need to expand analytical functionality to support | amber | dev-create |
| Development | Use Context | Discover & Develop | Complex new functionality is required which has incomplete roadmap support (but aligns well to data products) | red | dev-use |
| Production | Create Context | Enrich & Connect | Well covered by existing roadmap | green | prod-create |
| Production | Use Context | Decide, Act & Measure | Incomplete but ongoing focus for areas such as detection packs | amber | prod-use |


================================================================================
## SLIDE 8: benefits
================================================================================

- **Section Tag:** Value Proposition
- **Title:** Strategic Benefits
- **Description:** Analytics-driven uplift across the platform
- **Layout:** 3 columns grid

### Benefit: Validated Decisions
Validated, documented logic enables efficient governance and faster deployment of enterprise-ready AI

### Benefit: Reduced TCO
Automation and model-based approaches reduce specialist skill requirements and manual effort

### Benefit: Faster Time to Value
Rapid feedback cycles and temporal data accelerate convergence from prototype to production

### Benefit: Data Scientist Empowerment
Native Python/ML tooling turns DS teams into advocates, not detractors

### Benefit: Customer-Led AI
Lower barriers for customers to build their own AI solutions on Quantexa context

### Benefit: Point Solution Platform
Foundation for repeatable analytical applications (AML Optimization, Shell Risk, Credit Risk)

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

### Matrix Slide

- **Matrix Grid:** 3 columns (160px, 1fr, 1fr), gap 4px
- **Column Headers:** Teal gradient background, Deep Purple text, rounded top corners (12px); tooltip via info icon
- **Row Headers:** Purple gradient background, white text, rounded left corners (12px); tooltip via info icon
- **Header Info Icons:** Small "?" circle next to label; hover shows styled tooltip with description (instant, not native title delay); column tooltips appear below, row tooltips appear to the right
- **Matrix Cells:** Semi-transparent white background (6%), 2px transparent border, 32px padding
- **Cell Hover:** Teal tinted background (15%), Teal border, slight scale (1.02)
- **Cell Title:** Teal color, 16px, weight 700
- **Cell Summary:** White at 70% opacity, 13px
- **Click Hint:** Bottom right, 10px uppercase, white at 40% opacity

---

### Status Matrix (Slide 7)

- **Layout:** Same grid as main matrix, but with status-colored borders
- **Status Colors:** Applied as left border (4px solid) on each cell
  - `green`: Teal (#1AE2BF) - production ready
  - `amber`: Amber (#FFC000) - in progress
  - `red`: Status Red (#E85A5A) - scoping/needs roadmap
- **Status Indicator:** Small colored dot (8px) next to cell title, matching border color
- **Cell Background:** Subtle tint of status color at 8% opacity

---

### Detail Slides

- **Section Tag:** Teal text, Teal background at 15% opacity, 6px 14px padding, 4px border radius
- **Header Alignment:** Center
- **Description:** 16px, white at 70% opacity, max-width 600px, centered

---

### Mini Matrix Navigation

- **Position:** Top right of slides 2-6, 80px from top, 60px from right
- **Grid:** 3 columns (60px, 80px, 80px), gap 2px
- **Opacity:** 0.7 default, 1.0 on hover
- **Headers:** Same gradient as main matrix, 8px font, 6px padding (use "Create" / "Use" for columns, "Dev" / "Prod" for rows)
- **Cells:** White 10% background, 7px font, 8px padding, 2px transparent border; use Short Title from Mini Matrix Definition
- **Active Cell:** Teal 25% background, Teal border, Teal text; determined by `[active]` marker on slide metadata
- **Clickable:** All cells navigate to their Links To target from Mini Matrix Definition
- **Hidden:** Below 900px viewport width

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

### Vision Cards

- **Layout:** 4 column grid, 20px gap, max-width 900px
- **Background:** White at 4% opacity
- **Border:** White at 8% opacity
- **Padding:** 24px 16px
- **Title:** 16px, weight 700, Teal
- **Description:** 13px, white at 70% opacity

---

### Closing Statement Box

- **Background:** Gradient from Teal 10% to Accent Purple 10%
- **Border:** Teal at 20% opacity, 1px solid
- **Border Radius:** 12px
- **Padding:** 24px 32px
- **Text:** 15px, italic, white
- **Max Width:** 800px, centered

---

### North Star Quote

- **Position:** Top of matrix slide, before introduction
- **Background:** Teal at 8% opacity
- **Border Left:** 4px solid Teal
- **Border Radius:** 0 12px 12px 0
- **Padding:** 24px 32px
- **Margin:** 0 0 32px 0 (bottom margin only)
- **Quote Text:** 16px, italic, white at 90% opacity
- **Citation:** 12px, Teal, normal style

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
- **Visibility:** Hidden on matrix slide, visible on all others
- **Hover:** Scale 1.1, increased shadow

---

### Scroll Hint (Matrix Slide Only)

- **Position:** Absolute bottom 32px, centered
- **Text:** "Scroll to explore", 12px, white at 50% opacity
- **Icon:** Down chevron, 24px (SVG path: `M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z`)
- **Animation:** Bounce, 2s infinite

---

### Responsive Breakpoints

| Breakpoint | Changes |
|------------|---------|
| ≤ 900px | 2-col and 3-col grids become 1 column |
| ≤ 800px | Vision grid becomes 2 columns |
| ≤ 768px | Slide padding reduces to 80px 24px 40px; Matrix column 1 shrinks to 100px; Nav links hidden; Slide indicator hidden |
| ≤ 600px | Benefits grid becomes 1 column |

---

### Interactive Behavior (JavaScript)

#### Scroll Tracking
- Use IntersectionObserver with 50% threshold to detect which slide is in view
- When a slide becomes visible:
  - Add `active` class to corresponding nav link (matches `href="#slide-id"`)
  - Add `active` class to corresponding slide indicator dot
  - Show/hide home button based on whether current slide is `matrix`

#### Navigation
- All nav links, slide dots, matrix cells, and mini-matrix cells navigate via anchor links
- Smooth scroll behavior enabled via CSS `scroll-behavior: smooth`
- Logo mark links to `#matrix`
