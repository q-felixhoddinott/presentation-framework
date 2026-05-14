# Presentation Rendering Instructions

Generic rules for generating HTML presentations from markdown source files.

---

## RENDERING INSTRUCTIONS

Follow these rules exactly when generating HTML from a presentation markdown file:

### Order
1. Render slides in the exact order they appear in the document (SLIDE 1, SLIDE 2, etc.)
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
- Apply styles from the FORMATTING SPECIFICATION section in the presentation markdown exactly as defined
- Do not invent new styles or modify existing ones
- Use the exact color hex codes, font sizes, spacing values specified
- Reference `shared/brand-reference.md` for brand colors and typography

### Inline Styling
- `[teal: text]` renders text in Teal (#1AE2BF)
- `[purple: text]` renders text in Accent Purple (#9A58DA)
- `[bold: text]` renders text in bold (weight 600)
- Styles can combine: `[teal bold: text]` for teal bold text

### Navigation
- No header bar or navigation UI — scroll-only navigation
- No navigation text, links, dots, or indicators of any kind
- Matrix cells link to their "Links To" slide ID (internal anchor links only)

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
- HTML is regenerated only when explicitly prompted by the user (e.g., "regenerate", "render now", or via `/render` skill)
- Do not regenerate after markdown edits unless explicitly asked
- The presentation markdown is the single source of truth; always follow it exactly
- If existing HTML differs from current markdown, the markdown is correct — regenerate from markdown, do not preserve old HTML behavior
- Do not manually edit the HTML file directly; all changes flow from the markdown

### Proofreading
- When regenerating, automatically fix typos and basic wording improvements in the markdown (e.g., spelling errors, missing words, awkward phrasing)
- Apply these fixes directly without asking for confirmation
- For significant content changes (new ideas, restructuring, removing content), query the user before making changes
- Update the markdown file with fixes before generating HTML

### Logo Embedding
- Read the logo PNG from `shared/assets/q_lettermark.png`
- Convert to base64 and embed directly in the HTML as a data URI
- This ensures the HTML is standalone and portable
