# Render Presentation

Regenerate HTML from a presentation's markdown source.

## Usage

```
/render [name]
```

Where `[name]` is optional - if omitted, uses the current working presentation or prompts.

## Instructions

When this skill is invoked:

1. **Identify the presentation:**
   - Read `.current-presentation` file to get the default
   - If `<name>` provided and differs from current:
     - Render the specified presentation
     - Ask: "Set `<name>` as current presentation?"
     - If yes, update `.current-presentation`
   - If `<name>` omitted, use the current presentation from `.current-presentation`
   - If no current set and no name provided, ask which presentation

2. **Read required files:**
   - `shared/rendering-instructions.md` - Generic rendering rules
   - `shared/brand-reference.md` - Brand colors, typography, components
   - `shared/assets/q_lettermark.png` - Logo (convert to base64 for embedding)
   - `<name>/<name>.md` - Presentation content and formatting spec

3. **Check for changes:**
   - Run `git diff` on the slides markdown to identify changes since last commit
   - Report what changed

4. **Apply proofreading:**
   - Fix typos and basic wording improvements directly
   - For significant content changes, ask user first

5. **Generate HTML:**
   - Follow all rules in `shared/rendering-instructions.md`
   - Apply styles from the FORMATTING SPECIFICATION in the slides markdown
   - Use colors/typography from `shared/brand-reference.md`
   - Embed logo as base64 data URI
   - Output to `<name>/<name>.html`

6. **Commit changes:**
   - Stage both the markdown (if changed) and HTML
   - Commit with descriptive message
   - Push to remote

7. **Report completion:**
   - Summarize what was rendered
   - Note any proofreading fixes applied
   - Confirm files committed

## Logo Embedding

Read `shared/assets/q_lettermark.png` and convert to base64:
```
data:image/png;base64,<base64-encoded-content>
```

Embed in the logo-mark img src attribute.
