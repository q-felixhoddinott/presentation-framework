# Presentation Framework

Markdown-to-HTML and PPTX presentation generator with Claude Code skills.

## Quick Start

```
/new-presentation my-presentation    # Create new presentation
/render my-presentation              # Generate HTML
/render-pptx my-presentation         # Generate PowerPoint
```

## Structure

```
├── shared/                          # Shared resources
│   ├── rendering-instructions.md    # Generic HTML rendering rules
│   ├── brand-reference.md           # Colors, typography, components
│   ├── assets/
│   │   └── q_lettermark.png         # Logo for embedding
│   └── pptx/                        # PPTX component library
│       ├── styles.yaml              # Colors, fonts, spacing config
│       ├── components.py            # Battle-tested components
│       └── renderer.py              # PPTXRenderer class
│
├── visio/                           # Example presentation (rename/replace)
│   ├── visio.md                     # Content and formatting spec
│   └── reference/                   # Source materials (gitignored)
│
└── .claude/commands/                # Project skills
```

## Workflow

1. `/new-presentation <name>` - Create structure
2. Add reference materials to `<name>/reference/` (include a .pptx template for PPTX generation)
3. Edit `<name>/<name>.md`
4. `/render <name>` - Generate HTML
5. `/render-pptx <name>` - Generate PowerPoint (when ready)
6. Open outputs in browser/PowerPoint to review

## PPTX Component Library

The `shared/pptx/` library provides battle-tested PowerPoint components:

```python
from shared.pptx import PPTXRenderer, SlideData, SlideCard

renderer = PPTXRenderer("template.pptx", background="brand_purple")
renderer.add_slide(SlideData(
    id="intro",
    section_tag="Overview",
    title="Introduction", 
    description="Getting started",
    layout="3col",  # or "stacked"
    cards=[SlideCard(title="Card", body="Details", bullets=["Item 1"])]
))
renderer.save("output.pptx")
```

**Available layouts:**
- `3col` - Three side-by-side cards (good for comparisons)
- `stacked` - Full-width cards stacked vertically (good for detailed content)

**When fixing PPTX formatting issues:** Update `shared/pptx/components.py` so all presentations benefit from the fix.

## Git Tracking

**Tracked:** `shared/`, `<name>.md`, `<name>.html`, `<name>.pptx`, `generate_pptx.py`

**Ignored:** `*/reference/`, template files (large .pptx in reference/)

## Getting Started

1. Clone this repo or use it as a template
2. Update `shared/brand-reference.md` with your brand colors/typography
3. Replace `shared/assets/q_lettermark.png` with your logo
4. Create your first presentation with `/new-presentation <name>`
