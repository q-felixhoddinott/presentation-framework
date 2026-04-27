# Presentations

Markdown-to-HTML presentation generator with Claude Code skills.

## Quick Start

```
/new-presentation my-presentation    # Create new presentation
/render my-presentation              # Generate HTML
```

## Structure

```
├── shared/                        # Shared resources
│   ├── rendering-instructions.md  # Generic rendering rules
│   ├── brand-reference.md         # Colors, typography, components
│   └── assets/
│       └── q_lettermark.png       # Logo for embedding
│
├── <presentation>/                # One folder per presentation
│   ├── <name>.md                  # Content and formatting spec
│   ├── <name>.html                # Generated HTML (tracked)
│   └── reference/                 # Source materials (gitignored)
│
└── .claude/commands/              # Project skills
```

## Workflow

1. `/new-presentation <name>` - Create structure
2. Add reference materials to `<name>/reference/`
3. Edit `<name>/<name>.md`
4. `/render <name>` - Generate HTML, commit, push
5. Open `<name>/<name>.html` in browser

## Git Tracking

**Tracked:** `shared/`, `<name>.md`, `<name>.html`

**Ignored:** `*/reference/`, large files (*.pptx, *.csv, etc.)
