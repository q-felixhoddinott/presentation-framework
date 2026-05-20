"""
PPTX Renderer - generates PowerPoint from parsed slide data.

This renderer uses the component library to ensure consistent, validated
formatting across all presentations.
"""

from pptx import Presentation
from pathlib import Path
from dataclasses import dataclass, field

from . import components


@dataclass
class SlideCard:
    """A card within a slide."""
    title: str
    description: str = ""
    body: str = ""
    bullets: list[str] = field(default_factory=list)
    considerations: list[str] = field(default_factory=list)


@dataclass
class SlideData:
    """Parsed slide data."""
    id: str
    section_tag: str
    title: str
    description: str
    layout: str  # "3col", "stacked", "1col"
    cards: list[SlideCard] = field(default_factory=list)


class PPTXRenderer:
    """
    Renders slides to PowerPoint using the component library.

    Usage:
        renderer = PPTXRenderer(template_path, background="deep_purple")
        renderer.add_slide(slide_data)
        renderer.save(output_path)
    """

    def __init__(self, template_path: str | Path, background: str = None):
        """
        Initialize renderer with a template.

        Args:
            template_path: Path to .pptx template file
            background: Background color name from styles (e.g., "deep_purple")
        """
        self.prs = Presentation(str(template_path))
        self.background = background
        self._clear_slides()
        self._blank_layout = self._find_blank_layout()

    def _clear_slides(self):
        """Remove all existing slides from template."""
        while len(self.prs.slides) > 0:
            rId = self.prs.slides._sldIdLst[0].rId
            self.prs.part.drop_rel(rId)
            del self.prs.slides._sldIdLst[0]

    def _find_blank_layout(self):
        """Find a blank or minimal layout."""
        # Try to find "Completely blank" or similar
        for i, layout in enumerate(self.prs.slide_layouts):
            name = layout.name.lower()
            if "blank" in name and "completely" in name:
                return layout
            if name == "blank":
                return layout
        # Fallback to last layout (often blank)
        return self.prs.slide_layouts[-1]

    def add_slide(self, data: SlideData):
        """
        Add a slide based on parsed data.

        Args:
            data: SlideData object with slide content
        """
        slide = self.prs.slides.add_slide(self._blank_layout)

        # Add header (with background if set at renderer level)
        components.add_slide_header(
            slide,
            section_tag=data.section_tag,
            title=data.title,
            description=data.description,
            background=self.background
        )

        # Render based on layout type
        if data.layout == "3col":
            self._render_3col(slide, data.cards)
        elif data.layout == "2col":
            self._render_2col(slide, data.cards)
        elif data.layout == "stacked" or data.layout == "1col":
            self._render_stacked(slide, data.cards)
        else:
            # Default to stacked
            self._render_stacked(slide, data.cards)

    def _render_3col(self, slide, cards: list[SlideCard]):
        """Render cards in 3-column layout."""
        col_width = 3.9
        col_height = 4.2
        col_top = 2.0
        gap = 0.2
        start_left = 0.45

        for i, card in enumerate(cards[:3]):  # Max 3 columns
            components.add_card_3col(
                slide,
                title=card.title,
                description=card.description,
                bullets=card.bullets,
                left=start_left + i * (col_width + gap),
                top=col_top,
                width=col_width,
                height=col_height
            )

    def _render_2col(self, slide, cards: list[SlideCard]):
        """Render cards in 2-column grid layout."""
        col_width = 6.0
        row_height = 2.3
        start_left = 0.45
        start_top = 2.0
        h_gap = 0.25
        v_gap = 0.2

        for i, card in enumerate(cards):
            col = i % 2
            row = i // 2
            left = start_left + col * (col_width + h_gap)
            top = start_top + row * (row_height + v_gap)

            components.add_card_stacked(
                slide,
                title=card.title,
                body=card.body or card.description,
                bullets=card.bullets,
                considerations=card.considerations,
                left=left,
                top=top,
                width=col_width,
                height=row_height
            )

    def _render_stacked(self, slide, cards: list[SlideCard]):
        """Render cards in stacked/vertical layout."""
        card_width = 12.0
        start_left = 0.45
        current_top = 2.0
        gap = 0.25

        for card in cards:
            # Estimate height based on content
            base_height = 1.2
            bullet_height = len(card.bullets) * 0.25
            consideration_height = len(card.considerations) * 0.2 if card.considerations else 0
            height = max(base_height + bullet_height + consideration_height, 1.4)

            components.add_card_stacked(
                slide,
                title=card.title,
                body=card.body or card.description,
                bullets=card.bullets,
                considerations=card.considerations,
                left=start_left,
                top=current_top,
                width=card_width,
                height=height
            )

            current_top += height + gap

    def save(self, output_path: str | Path):
        """
        Save the presentation.

        Args:
            output_path: Path for output .pptx file
        """
        self.prs.save(str(output_path))
        print(f"Created {output_path} with {len(self.prs.slides)} slides")

    @property
    def slide_count(self) -> int:
        """Number of slides in presentation."""
        return len(self.prs.slides)
