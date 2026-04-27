# Presentations

Markdown-to-HTML presentation generator with Claude Code skills.

## Structure
- `shared/` - Shared resources (brand, rendering rules, assets)
- `<presentation>/` - One folder per presentation
  - `<name>.md` - Content and formatting spec
  - `<name>.html` - Generated HTML (tracked)
  - `reference/` - Source materials (gitignored)

## Skills

### /new-presentation <name>
Create a new presentation folder with template structure.

### /render [name]
Regenerate HTML from markdown source. Embeds logo as base64, applies proofreading, commits changes.

## Key Files
- `shared/rendering-instructions.md` - Generic rendering rules for all presentations
- `shared/brand-reference.md` - Quantexa brand colors, typography, components
- `shared/assets/q_lettermark.png` - Logo for embedding

## Presentation Workflow
1. `/new-presentation <name>` - Create structure
2. Add reference materials to `<name>/reference/`
3. Edit `<name>/<name>-slides.md`
4. `/render <name>` - Generate HTML, commit, push
