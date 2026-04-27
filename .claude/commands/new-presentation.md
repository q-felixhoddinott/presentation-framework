# Create New Presentation

Create a new presentation folder with the standard structure.

## Usage

```
/new-presentation <name>
```

Where `<name>` is the presentation identifier (e.g., `product-roadmap`, `quarterly-review`).

## Instructions

When this skill is invoked:

1. **Create folder structure:**
   ```
   <name>/
   ├── <name>.md           # Main content file (HTML generated alongside)
   └── reference/          # For source materials (gitignored)
   ```

2. **Create the slides markdown file** (`<name>.md`) with:
   - Header referencing `shared/rendering-instructions.md`
   - Metadata section (title, date, version)
   - Navigation Labels table (empty template)
   - One example slide template
   - FORMATTING SPECIFICATION section (copy from `analytical-vision/analytical-vision-slides.md` or customize)

3. **Set as current presentation:**
   - Write `<name>` to `.current-presentation` file in project root
   - This becomes the default for `/render`

4. **Confirm to user:**
   - Show the created structure
   - Note that this is now the current presentation
   - Remind them to add reference materials to `<name>/reference/`
   - Remind them to use `/render` to generate HTML

## Template for slides markdown

```markdown
# <Title> Slides

Source document for HTML presentation generation.
See `shared/rendering-instructions.md` for rendering rules.

---

## Metadata

- **Title:** <Title>
- **Date:** <Current Month Year>
- **Version:** 1.0

---

## Navigation Labels

| Slide ID | Nav Label |
|----------|-----------|
| intro | Introduction |

================================================================================
## SLIDE 1: intro
================================================================================

- **Section Tag:** Introduction
- **Title:** <Title>
- **Description:** <Description>
- **Layout:** 2 columns

### Context

<Add context here>

### Card: First Topic
- Point one
- Point two

================================================================================
================================================================================
## FORMATTING SPECIFICATION
================================================================================
================================================================================

<Copy from analytical-vision or customize>
```
