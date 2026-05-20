# Presentation Framework

Markdown-to-HTML and PPTX presentation generator with Claude Code skills.

## Structure
- `shared/` - Shared resources (brand, rendering rules, assets)
  - `pptx/` - PPTX component library (see below)
- `<presentation>/` - One folder per presentation
  - `<name>.md` - Content and formatting spec
  - `<name>.html` - Generated HTML (tracked)
  - `<name>.pptx` - Generated PowerPoint (tracked)
  - `generate_pptx.py` - PPTX generation script (uses shared library)
  - `reference/` - Source materials (gitignored)

## Skills

### /new-presentation <name>
Create a new presentation folder with template structure.

### /render [name]
Regenerate HTML from markdown source. Embeds logo as base64, applies proofreading, commits changes.

### /render-pptx [name]
Generate PowerPoint from markdown source using the shared component library. Creates `generate_pptx.py` if missing, runs it, opens for review, then commits on approval.

## Key Files
- `shared/rendering-instructions.md` - Generic rendering rules for all presentations
- `shared/brand-reference.md` - Brand colors, typography, components
- `shared/assets/q_lettermark.png` - Logo for embedding

## PPTX Component Library

Battle-tested PowerPoint components in `shared/pptx/`:

- `styles.yaml` - Colors, fonts, spacing (single source of truth)
- `components.py` - Reusable components (cards, bullets, headers)
- `renderer.py` - Renders SlideData objects to PPTX

**Usage pattern:**
```python
from shared.pptx import PPTXRenderer, SlideData, SlideCard

# background should match the presentation's HTML (from markdown formatting spec)
renderer = PPTXRenderer("template.pptx", background="brand_purple")
renderer.add_slide(SlideData(
    id="slide-id",
    section_tag="Category",
    title="Slide Title",
    description="Subtitle text",
    layout="3col",  # or "stacked"
    cards=[SlideCard(title="Card", body="Text", bullets=["Item"])]
))
renderer.save("output.pptx")
```

**When fixing PPTX issues:** Update `shared/pptx/components.py` so all presentations benefit.

## Active Presentation
Check `.current-presentation` file for the currently active presentation name. When the user refers to "the presentation" without specifying which one, use this.

## Presentation Workflow
1. `/new-presentation <name>` - Create structure
2. Add reference materials to `<name>/reference/` (include .pptx template for PPTX)
3. Edit `<name>/<name>.md`
4. `/render <name>` - Generate HTML, commit, push
5. `/render-pptx <name>` - Generate PowerPoint (when ready)
