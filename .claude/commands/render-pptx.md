# Render PowerPoint

Generate PPTX from a presentation's markdown source using the shared component library.

## Usage

```
/render-pptx [name]
```

Where `[name]` is optional - if omitted, uses the current working presentation.

## Instructions

When this skill is invoked:

1. **Identify the presentation:**
   - If `<name>` provided, use that
   - Otherwise read `.current-presentation` file
   - If no current set and no name provided, ask which presentation

2. **Check for template:**
   - Look for a `.pptx` file in `<name>/reference/` to use as template
   - If multiple found, ask which to use
   - If none found, ask user to provide a template

3. **Check for existing script:**
   - If `<name>/generate_pptx.py` exists, run it: `uv run python <name>/generate_pptx.py`
   - If not, create one (see below)

4. **Create generate_pptx.py if missing:**
   - Read `<name>/<name>.md` to extract:
     - Slide structure (section tags, titles, descriptions)
     - Layout type (3col vs stacked based on markdown structure)
     - Card content (titles, bodies, bullets, considerations)
     - Background color from FORMATTING SPECIFICATION
   - Generate script using shared library:
     ```python
     from shared.pptx import PPTXRenderer, SlideData, SlideCard
     
     renderer = PPTXRenderer(TEMPLATE, background="<color>")
     renderer.add_slide(SlideData(...))
     renderer.save(OUTPUT)
     ```

5. **Run generation:**
   - Execute: `uv run python <name>/generate_pptx.py`
   - Open result: `open <name>/<name>.pptx`

6. **Review gate:**
   - Ask user to review the PPTX
   - If issues reported, fix `shared/pptx/components.py` or the script
   - Re-run until approved

7. **On approval:**
   - Stage and commit both `generate_pptx.py` and `<name>.pptx`
   - Push to remote

## Extracting Content from Markdown

Parse the slide markdown looking for:

- `## SLIDE N: <id>` - slide boundaries
- `- **Section Tag:**` - section tag text
- `- **Title:**` - slide title
- `- **Description:**` - slide description  
- `- **Layout:**` - "3 columns" → 3col, otherwise stacked
- `### Card: <title>` - card start
- `| Objective | Description | Approach |` - table format → 3col cards
- Bullet lists under cards → card bullets
- `> **Considerations**` - considerations section

## Background Color Mapping

From FORMATTING SPECIFICATION, map `Page Background` color name to styles.yaml:
- "Deep Purple" → "deep_purple"
- "Brand Purple" → "brand_purple"
