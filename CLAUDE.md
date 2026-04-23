# Presentations

Presentation automation with Playwright for browser control.

## Structure
- `src/` - Python scripts and modules
- `notebooks/` - Jupyter notebooks
- `data/` - Raw data files
- `output/` - Generated results (screenshots, recordings)

## Key Files
- `src/main.py` - Entry point
- `notebooks/analysis.ipynb` - Main analysis
- `data/analytical-vision.md` - High-level vision: North Star and Two Pillars
- `data/sandpit-vision.md` - Detailed Sandpit/analytical layer vision
- `data/quantexa-brand-reference.md` - Brand guidelines (colors, typography, components)

## Presentation Workflow
1. Edit content in `data/analytical-vision.md` (markdown source)
2. Generate HTML using brand reference for styling
3. Output to `output/` directory

## Playwright
After setup, install browsers with:
```bash
uv run playwright install chromium
```

## Notes
Project-specific considerations.
