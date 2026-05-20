"""
HTML to PPTX Converter.

Parses rendered HTML presentations and converts them to PowerPoint format,
ensuring visual parity between HTML and PPTX outputs.

Usage:
    from shared.pptx.html_converter import HTMLToPPTX

    converter = HTMLToPPTX("template.pptx")
    converter.convert("presentation.html", "output.pptx")
"""

import re
from pathlib import Path
from dataclasses import dataclass, field
from bs4 import BeautifulSoup, Tag

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml

NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass
class CSSStyles:
    """Extracted CSS variables and computed styles."""
    colors: dict = field(default_factory=dict)
    fonts: dict = field(default_factory=dict)


class HTMLToPPTX:
    """Converts HTML presentations to PowerPoint format."""

    # Slide dimensions (standard 16:9)
    SLIDE_WIDTH = Inches(13.333)
    SLIDE_HEIGHT = Inches(7.5)

    # Layout constants
    MARGIN_LEFT = Inches(0.6)
    MARGIN_RIGHT = Inches(0.6)
    MARGIN_TOP = Inches(0.35)
    CONTENT_WIDTH = Inches(12.1)

    def __init__(self, template_path: str | Path):
        """Initialize with a PowerPoint template."""
        self.template_path = Path(template_path)
        self.prs = None
        self.styles = CSSStyles()
        self._blank_layout = None

    def convert(self, html_path: str | Path, output_path: str | Path):
        """Convert HTML file to PPTX."""
        html_path = Path(html_path)
        output_path = Path(output_path)

        # Load template
        self.prs = Presentation(str(self.template_path))
        self._clear_slides()
        self._blank_layout = self._find_blank_layout()

        # Parse HTML
        soup = BeautifulSoup(html_path.read_text(), "html.parser")

        # Extract CSS variables
        self._extract_css_variables(soup)

        # Process each section as a slide
        for section in soup.find_all("section"):
            self._render_section(section)

        # Save
        self.prs.save(str(output_path))
        print(f"Created {output_path} with {len(self.prs.slides)} slides")

    def _clear_slides(self):
        """Remove all existing slides from template."""
        while len(self.prs.slides) > 0:
            rId = self.prs.slides._sldIdLst[0].rId
            self.prs.part.drop_rel(rId)
            del self.prs.slides._sldIdLst[0]

    def _find_blank_layout(self):
        """Find a blank or minimal layout."""
        for layout in self.prs.slide_layouts:
            name = layout.name.lower()
            if "blank" in name and "completely" in name:
                return layout
            if name == "blank":
                return layout
        return self.prs.slide_layouts[-1]

    def _extract_css_variables(self, soup: BeautifulSoup):
        """Extract CSS variables from style tag."""
        style_tag = soup.find("style")
        if not style_tag:
            return

        css_text = style_tag.string or ""

        # Extract :root variables
        root_match = re.search(r':root\s*\{([^}]+)\}', css_text)
        if root_match:
            vars_text = root_match.group(1)
            for match in re.finditer(r'--([a-zA-Z-]+):\s*([^;]+);', vars_text):
                name = match.group(1).replace('-', '_')
                value = match.group(2).strip()
                self.styles.colors[name] = value

        # Extract background from body
        body_match = re.search(r'body\s*\{[^}]*background:\s*([^;]+);', css_text)
        if body_match:
            bg = body_match.group(1).strip()
            # Check if it's a gradient or solid color
            if 'linear-gradient' in bg:
                # Extract first color from gradient for PPTX (doesn't support gradients easily)
                color_match = re.search(r'var\(--([a-zA-Z-]+)\)', bg)
                if color_match:
                    self.styles.colors['background'] = self.styles.colors.get(
                        color_match.group(1).replace('-', '_'), '#210C33'
                    )
            elif bg.startswith('var('):
                var_name = re.search(r'var\(--([a-zA-Z-]+)\)', bg)
                if var_name:
                    self.styles.colors['background'] = self.styles.colors.get(
                        var_name.group(1).replace('-', '_'), '#210C33'
                    )
            else:
                self.styles.colors['background'] = bg

    def _get_color(self, name: str) -> RGBColor:
        """Get color by name, converting hex to RGBColor."""
        hex_color = self.styles.colors.get(name, '#FFFFFF')
        if hex_color.startswith('var('):
            var_name = re.search(r'var\(--([a-zA-Z-]+)\)', hex_color)
            if var_name:
                hex_color = self.styles.colors.get(var_name.group(1).replace('-', '_'), '#FFFFFF')
        hex_color = hex_color.lstrip('#')
        if len(hex_color) == 6:
            return RGBColor(
                int(hex_color[0:2], 16),
                int(hex_color[2:4], 16),
                int(hex_color[4:6], 16)
            )
        return RGBColor(255, 255, 255)

    def _set_background(self, slide, color_name: str = 'deep_purple'):
        """Set slide background color."""
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = self._get_color(color_name)

    def _make_transparent(self, shape):
        """Make a shape's fill transparent (no background)."""
        shape.fill.background()
        if hasattr(shape, 'line'):
            shape.line.fill.background()

    def _render_section(self, section: Tag):
        """Render an HTML section as a PPTX slide."""
        slide = self.prs.slides.add_slide(self._blank_layout)
        self._set_background(slide, 'deep_purple')

        slide_id = section.get('id', '')
        current_top = self.MARGIN_TOP

        # Check for special slide types
        has_matrix = section.find(class_='matrix') is not None
        has_benefits = section.find(class_='benefits-grid') is not None

        # Process children in order
        for child in section.children:
            if not isinstance(child, Tag):
                continue

            classes = child.get('class', [])
            if isinstance(classes, str):
                classes = [classes]

            # North star quote
            if 'north-star' in classes:
                current_top = self._render_north_star(slide, child, current_top)

            # Section tag
            elif 'section-tag' in classes:
                current_top = self._render_section_tag(slide, child, current_top)

            # Introduction text
            elif 'introduction' in classes:
                current_top = self._render_intro_text(slide, child, current_top)

            # Context paragraph
            elif 'context' in classes:
                current_top = self._render_context(slide, child, current_top)

            # Slide header (contains h2 and description)
            elif 'slide-header' in classes:
                current_top = self._render_slide_header(slide, child, current_top)

            # Headings
            elif child.name == 'h1':
                current_top = self._render_h1(slide, child, current_top)
            elif child.name == 'h2':
                current_top = self._render_h2(slide, child, current_top)

            # Description
            elif 'description' in classes:
                current_top = self._render_description(slide, child, current_top)

            # Matrix container
            elif 'matrix-container' in classes:
                current_top = self._render_matrix_container(slide, child, current_top)

            # Cards grid
            elif 'cards-grid' in classes:
                current_top = self._render_cards_grid(slide, child, current_top, classes)

            # Benefits grid
            elif 'benefits-grid' in classes:
                current_top = self._render_benefits_grid(slide, child, current_top)

            # Table container (for objective tables)
            elif 'table-container' in classes:
                current_top = self._render_table_container(slide, child, current_top)

            # Cards container (stacked cards)
            elif 'cards-container' in classes:
                current_top = self._render_cards_container(slide, child, current_top)

    def _render_section_tag(self, slide, element: Tag, top: float) -> float:
        """Render section tag (e.g., 'R&D Innovation')."""
        text = element.get_text(strip=True)

        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            self.MARGIN_LEFT, top, Inches(2.5), Inches(0.35)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(26, 226, 191)  # Teal
        shape.fill.fore_color.brightness = 0.85  # 15% opacity effect
        shape.line.fill.background()
        shape.adjustments[0] = 0.15

        tf = shape.text_frame
        tf.word_wrap = False
        tf.margin_left = Inches(0.1)
        tf.margin_right = Inches(0.1)
        tf.margin_top = Inches(0.05)
        tf.margin_bottom = Inches(0.05)

        p = tf.paragraphs[0]
        p.text = text.upper()
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = self._get_color('teal')
        p.alignment = PP_ALIGN.LEFT

        return top + Inches(0.5)

    def _render_h1(self, slide, element: Tag, top: float) -> float:
        """Render h1 heading."""
        text = element.get_text(strip=True)

        shape = slide.shapes.add_textbox(
            self.MARGIN_LEFT, top, self.CONTENT_WIDTH, Inches(0.7)
        )
        self._make_transparent(shape)
        tf = shape.text_frame
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = "Arial"
        p.font.size = Pt(40)
        p.font.bold = True
        p.font.color.rgb = self._get_color('white')
        p.alignment = PP_ALIGN.CENTER

        return top + Inches(0.8)

    def _render_h2(self, slide, element: Tag, top: float) -> float:
        """Render h2 heading."""
        text = element.get_text(strip=True)

        shape = slide.shapes.add_textbox(
            self.MARGIN_LEFT, top, self.CONTENT_WIDTH, Inches(0.6)
        )
        self._make_transparent(shape)
        tf = shape.text_frame
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = "Arial"
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = self._get_color('white')
        p.alignment = PP_ALIGN.LEFT

        return top + Inches(0.7)

    def _render_description(self, slide, element: Tag, top: float) -> float:
        """Render description paragraph."""
        text = element.get_text(strip=True)

        shape = slide.shapes.add_textbox(
            self.MARGIN_LEFT, top, Inches(8), Inches(0.5)
        )
        self._make_transparent(shape)
        tf = shape.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = "Arial"
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(180, 180, 200)  # Light gray
        p.alignment = PP_ALIGN.LEFT

        return top + Inches(0.6)

    def _render_slide_header(self, slide, element: Tag, top: float) -> float:
        """Render slide header block (section tag + h2 + description)."""
        for child in element.children:
            if not isinstance(child, Tag):
                continue

            classes = child.get('class', [])
            if 'section-tag' in classes:
                top = self._render_section_tag(slide, child, top)
            elif child.name == 'h2':
                top = self._render_h2(slide, child, top)
            elif child.name == 'p':
                top = self._render_description(slide, child, top)

        return top + Inches(0.2)

    def _render_north_star(self, slide, element: Tag, top: float) -> float:
        """Render north star quote block."""
        text = element.get_text(strip=True)

        # Quote box with left border effect
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            self.MARGIN_LEFT, top, Inches(10), Inches(0.8)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(26, 226, 191)
        shape.fill.fore_color.brightness = 0.92  # Very light teal
        shape.line.fill.background()
        shape.adjustments[0] = 0.05

        # Left border accent
        border = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            self.MARGIN_LEFT, top, Inches(0.06), Inches(0.8)
        )
        border.fill.solid()
        border.fill.fore_color.rgb = self._get_color('teal')
        border.line.fill.background()

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_right = Inches(0.2)
        tf.margin_top = Inches(0.15)
        tf.margin_bottom = Inches(0.15)

        p = tf.paragraphs[0]
        p.text = text
        p.font.name = "Arial"
        p.font.size = Pt(14)
        p.font.italic = True
        p.font.color.rgb = RGBColor(230, 230, 240)
        p.alignment = PP_ALIGN.LEFT

        return top + Inches(1.0)

    def _render_intro_text(self, slide, element: Tag, top: float) -> float:
        """Render introduction text."""
        text = element.get_text(strip=True)

        shape = slide.shapes.add_textbox(
            Inches(1.5), top, Inches(10), Inches(0.6)
        )
        self._make_transparent(shape)
        tf = shape.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = "Arial"
        p.font.size = Pt(15)
        p.font.color.rgb = RGBColor(200, 200, 210)
        p.alignment = PP_ALIGN.CENTER

        return top + Inches(0.8)

    def _render_context(self, slide, element: Tag, top: float) -> float:
        """Render context paragraph."""
        text = element.get_text(strip=True)

        shape = slide.shapes.add_textbox(
            self.MARGIN_LEFT, top, Inches(11), Inches(0.8)
        )
        self._make_transparent(shape)
        tf = shape.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(180, 180, 190)
        p.alignment = PP_ALIGN.LEFT

        return top + Inches(0.9)

    def _render_matrix_container(self, slide, element: Tag, top: float) -> float:
        """Render matrix grid (2x2 with headers)."""
        matrix = element.find(class_='matrix')
        if not matrix:
            return top

        # Layout for 3-column grid: [row header] [cell] [cell]
        col_header_width = Inches(4.5)
        row_header_width = Inches(2.0)
        cell_height = Inches(1.8)
        header_height = Inches(0.5)
        gap = Inches(0.08)

        start_left = Inches(1.5)
        current_top = top

        # Find headers and cells
        col_headers = matrix.find_all(class_='matrix-col-header')
        row_headers = matrix.find_all(class_='matrix-row-header')
        cells = matrix.find_all(class_='matrix-cell')

        # Render column headers
        for i, header in enumerate(col_headers):
            text = header.get_text(strip=True).replace('?', '').strip()
            left = start_left + row_header_width + gap + i * (col_header_width + gap)

            shape = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                left, current_top, col_header_width, header_height
            )
            shape.fill.solid()
            shape.fill.fore_color.rgb = self._get_color('teal')
            shape.line.fill.background()
            shape.adjustments[0] = 0.3

            tf = shape.text_frame
            tf.word_wrap = False
            p = tf.paragraphs[0]
            p.text = text
            p.font.name = "Arial"
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = self._get_color('deep_purple')
            p.alignment = PP_ALIGN.CENTER

        current_top += header_height + gap

        # Render rows (2 rows x 2 cells each)
        for row_idx in range(2):
            row_top = current_top + row_idx * (cell_height + gap)

            # Row header
            if row_idx < len(row_headers):
                header = row_headers[row_idx]
                text = header.get_text(strip=True).replace('?', '').strip()

                shape = slide.shapes.add_shape(
                    MSO_SHAPE.ROUNDED_RECTANGLE,
                    start_left, row_top, row_header_width, cell_height
                )
                shape.fill.solid()
                shape.fill.fore_color.rgb = self._get_color('mid_purple')
                shape.line.fill.background()
                shape.adjustments[0] = 0.1

                tf = shape.text_frame
                tf.word_wrap = True
                tf.margin_left = Inches(0.1)
                tf.margin_right = Inches(0.1)
                p = tf.paragraphs[0]
                p.text = text
                p.font.name = "Arial"
                p.font.size = Pt(14)
                p.font.bold = True
                p.font.color.rgb = self._get_color('white')
                p.alignment = PP_ALIGN.CENTER

            # Cells (2 per row)
            for col_idx in range(2):
                cell_idx = row_idx * 2 + col_idx
                if cell_idx >= len(cells):
                    continue

                cell = cells[cell_idx]
                left = start_left + row_header_width + gap + col_idx * (col_header_width + gap)

                self._render_matrix_cell(slide, cell, left, row_top, col_header_width, cell_height)

        return current_top + 2 * (cell_height + gap) + Inches(0.3)

    def _render_matrix_cell(self, slide, cell: Tag, left, top, width, height):
        """Render a single matrix cell."""
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            left, top, width, height
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(255, 255, 255)
        shape.fill.fore_color.brightness = 0.94  # Very transparent white
        shape.line.fill.background()
        shape.adjustments[0] = 0.08

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_right = Inches(0.2)
        tf.margin_top = Inches(0.15)
        tf.margin_bottom = Inches(0.15)

        # Check for status badge
        status_badge = cell.find(class_='status-badge')
        if status_badge:
            badge_text = status_badge.get_text(strip=True).upper()
            badge_classes = status_badge.get('class', [])

            p = tf.paragraphs[0]
            p.text = f"[{badge_text}]"
            p.font.name = "Arial"
            p.font.size = Pt(10)
            p.font.bold = True

            if 'green' in badge_classes:
                p.font.color.rgb = self._get_color('teal')
            elif 'amber' in badge_classes:
                p.font.color.rgb = RGBColor(255, 192, 0)
            elif 'red' in badge_classes:
                p.font.color.rgb = RGBColor(232, 90, 90)
            else:
                p.font.color.rgb = self._get_color('teal')

            p.space_after = Pt(6)

        # Title
        h3 = cell.find('h3')
        if h3:
            title_text = h3.get_text(strip=True)
            if status_badge:
                p = tf.add_paragraph()
            else:
                p = tf.paragraphs[0]
            p.text = title_text
            p.font.name = "Arial"
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = self._get_color('teal')
            p.space_after = Pt(6)

        # Description
        desc = cell.find('p')
        if desc:
            desc_text = desc.get_text(strip=True)
            p = tf.add_paragraph()
            p.text = desc_text
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.color.rgb = RGBColor(180, 180, 190)

    def _render_cards_grid(self, slide, element: Tag, top: float, classes: list) -> float:
        """Render a grid of cards (2-col or 3-col)."""
        cards = element.find_all(class_='card', recursive=False)
        num_cards = len(cards)

        # Determine layout
        if 'cols-3' in classes:
            num_cols = 3
            card_width = Inches(3.8)
        else:
            num_cols = 2
            card_width = Inches(5.7)

        # For dense slides (6+ cards), use compact sizing
        is_dense = num_cards >= 6
        gap = Inches(0.2) if is_dense else Inches(0.25)
        start_left = self.MARGIN_LEFT
        has_flow = 'flow' in classes

        row_heights = []
        current_row_cards = []

        for i, card in enumerate(cards):
            col = i % num_cols
            row = i // num_cols

            left = start_left + col * (card_width + gap)

            # Estimate card height based on content - compact for dense slides
            bullets = card.find_all('li')
            if is_dense:
                base_height = 0.9
                bullet_height = len(bullets) * 0.22
                card_height = Inches(max(base_height + bullet_height, 1.1))
            else:
                base_height = 1.2
                bullet_height = len(bullets) * 0.28
                card_height = Inches(max(base_height + bullet_height, 1.5))

            # Track row heights
            if col == 0:
                if current_row_cards:
                    row_heights.append(max(current_row_cards))
                current_row_cards = [card_height]
            else:
                current_row_cards.append(card_height)

            # Calculate top position
            card_top = top
            for rh in row_heights:
                card_top += rh + gap

            self._render_card(slide, card, left, card_top, card_width, card_height, compact=is_dense)

            # Flow arrow
            if has_flow and col < num_cols - 1 and i < len(cards) - 1:
                arrow_left = left + card_width + Inches(0.02)
                arrow_shape = slide.shapes.add_textbox(
                    arrow_left, card_top + card_height / 2 - Inches(0.15),
                    Inches(0.18), Inches(0.3)
                )
                self._make_transparent(arrow_shape)
                p = arrow_shape.text_frame.paragraphs[0]
                p.text = "→"
                p.font.size = Pt(18)
                p.font.color.rgb = self._get_color('teal')
                p.font.bold = True

        # Add last row height
        if current_row_cards:
            row_heights.append(max(current_row_cards))

        total_height = sum(row_heights) + len(row_heights) * gap
        return top + total_height + Inches(0.2)

    def _render_card(self, slide, card: Tag, left, top, width, height, compact: bool = False):
        """Render a single card."""
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            left, top, width, height
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(60, 30, 90)  # Semi-transparent purple effect
        shape.line.color.rgb = RGBColor(80, 80, 100)
        shape.line.width = Pt(1)
        shape.adjustments[0] = 0.08

        padding = Inches(0.12) if compact else Inches(0.2)
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = padding
        tf.margin_right = padding
        tf.margin_top = Inches(0.1) if compact else Inches(0.15)
        tf.margin_bottom = Inches(0.1) if compact else Inches(0.15)

        # Title
        h3 = card.find('h3')
        if h3:
            title_text = h3.get_text(strip=True).replace('?', '').strip()
            p = tf.paragraphs[0]
            p.text = title_text
            p.font.name = "Arial"
            p.font.size = Pt(13) if compact else Pt(16)
            p.font.bold = True
            p.font.color.rgb = self._get_color('teal')
            p.space_after = Pt(4) if compact else Pt(8)

        # Bullets
        ul = card.find('ul')
        if ul:
            bullet_size = 10 if compact else 12
            for li in ul.find_all('li'):
                bullet_text = li.get_text(strip=True).replace('?', '').strip()
                self._add_bullet(tf, bullet_text, font_size=bullet_size)

    def _add_bullet(self, tf, text: str, font_size: int = 12, color: RGBColor = None):
        """Add a bullet point to text frame."""
        if color is None:
            color = RGBColor(220, 220, 230)

        p = tf.add_paragraph()
        p.text = text
        p.font.name = "Arial"
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.space_before = Pt(2) if font_size <= 10 else Pt(4)
        p.alignment = PP_ALIGN.LEFT

        # Hanging indent
        margin_emu = int(Inches(0.2))
        p._pPr.set('marL', str(margin_emu))
        p._pPr.set('indent', str(-margin_emu))

        # Bullet
        buFont = parse_xml(f'<a:buFont xmlns:a="{NS_A}" typeface="Arial"/>')
        buChar = parse_xml(f'<a:buChar xmlns:a="{NS_A}" char="•  "/>')
        buClr = parse_xml(f'<a:buClr xmlns:a="{NS_A}"><a:srgbClr val="1AE2BF"/></a:buClr>')
        p._pPr.insert(0, buClr)
        p._pPr.insert(1, buFont)
        p._pPr.insert(2, buChar)

        return p

    def _render_benefits_grid(self, slide, element: Tag, top: float) -> float:
        """Render benefits grid (3-col small cards)."""
        cards = element.find_all(class_='benefit-card')

        num_cols = 3
        card_width = Inches(3.8)
        card_height = Inches(1.3)
        gap = Inches(0.2)
        start_left = Inches(1.0)

        for i, card in enumerate(cards):
            col = i % num_cols
            row = i // num_cols

            left = start_left + col * (card_width + gap)
            card_top = top + row * (card_height + gap)

            shape = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                left, card_top, card_width, card_height
            )
            shape.fill.solid()
            shape.fill.fore_color.rgb = RGBColor(50, 25, 75)
            shape.line.color.rgb = RGBColor(80, 80, 100)
            shape.line.width = Pt(1)
            shape.adjustments[0] = 0.1

            tf = shape.text_frame
            tf.word_wrap = True
            tf.margin_left = Inches(0.15)
            tf.margin_right = Inches(0.15)
            tf.margin_top = Inches(0.1)
            tf.margin_bottom = Inches(0.1)

            # Title
            h3 = card.find('h3')
            if h3:
                p = tf.paragraphs[0]
                p.text = h3.get_text(strip=True)
                p.font.name = "Arial"
                p.font.size = Pt(13)
                p.font.bold = True
                p.font.color.rgb = self._get_color('teal')
                p.alignment = PP_ALIGN.CENTER
                p.space_after = Pt(6)

            # Description
            desc = card.find('p')
            if desc:
                p = tf.add_paragraph()
                p.text = desc.get_text(strip=True)
                p.font.name = "Arial"
                p.font.size = Pt(11)
                p.font.color.rgb = RGBColor(180, 180, 190)
                p.alignment = PP_ALIGN.CENTER

        num_rows = (len(cards) + num_cols - 1) // num_cols
        return top + num_rows * (card_height + gap) + Inches(0.2)

    def _render_table_container(self, slide, element: Tag, top: float) -> float:
        """Render objectives table (3-column cards like AOP)."""
        table = element.find(class_='objectives-table')
        if not table:
            return top

        cards = table.find_all(class_='objective-card')

        num_cols = min(len(cards), 3)
        card_width = Inches(3.9)
        card_height = Inches(4.0)
        gap = Inches(0.2)
        start_left = Inches(0.5)

        for i, card in enumerate(cards):
            col = i % num_cols
            left = start_left + col * (card_width + gap)

            self._render_objective_card(slide, card, left, top, card_width, card_height)

        return top + card_height + Inches(0.3)

    def _render_objective_card(self, slide, card: Tag, left, top, width, height):
        """Render an objective card (title, description, approach bullets)."""
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            left, top, width, height
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(60, 30, 90)
        shape.line.color.rgb = RGBColor(80, 80, 100)
        shape.line.width = Pt(1)
        shape.adjustments[0] = 0.08

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_right = Inches(0.2)
        tf.margin_top = Inches(0.2)
        tf.margin_bottom = Inches(0.2)

        # Title
        h3 = card.find('h3')
        if h3:
            p = tf.paragraphs[0]
            p.text = h3.get_text(strip=True)
            p.font.name = "Arial"
            p.font.size = Pt(16)
            p.font.bold = True
            p.font.color.rgb = self._get_color('teal')
            p.space_after = Pt(10)

        # Description
        desc = card.find(class_='description')
        if desc:
            p = tf.add_paragraph()
            p.text = desc.get_text(strip=True)
            p.font.name = "Arial"
            p.font.size = Pt(13)
            p.font.color.rgb = RGBColor(200, 200, 210)
            p.space_after = Pt(12)

        # Approach label
        approach_label = card.find(class_='approach-label')
        if approach_label:
            p = tf.add_paragraph()
            p.text = approach_label.get_text(strip=True).upper()
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = self._get_color('accent_purple')
            p.space_after = Pt(8)

        # Bullets
        ul = card.find('ul')
        if ul:
            for li in ul.find_all('li'):
                self._add_bullet(tf, li.get_text(strip=True), font_size=12)

    def _render_cards_container(self, slide, element: Tag, top: float) -> float:
        """Render stacked cards container."""
        cards = element.find_all(class_='card', recursive=False)

        card_width = Inches(11)
        gap = Inches(0.2)
        start_left = Inches(1.0)
        current_top = top

        for card in cards:
            # Estimate height
            bullets = card.find_all('li')
            considerations = card.find(class_='considerations')
            consideration_bullets = considerations.find_all('li') if considerations else []

            base_height = 1.0
            bullet_height = len(bullets) * 0.3
            consideration_height = (0.4 + len(consideration_bullets) * 0.25) if considerations else 0
            card_height = Inches(max(base_height + bullet_height + consideration_height, 1.2))

            self._render_stacked_card(slide, card, start_left, current_top, card_width, card_height)
            current_top += card_height + gap

        return current_top + Inches(0.2)

    def _render_stacked_card(self, slide, card: Tag, left, top, width, height):
        """Render a stacked/full-width card with optional considerations."""
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            left, top, width, height
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(60, 30, 90)
        shape.line.color.rgb = RGBColor(80, 80, 100)
        shape.line.width = Pt(1)
        shape.adjustments[0] = 0.05

        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.2)
        tf.margin_bottom = Inches(0.2)

        # Title
        h3 = card.find('h3')
        if h3:
            p = tf.paragraphs[0]
            p.text = h3.get_text(strip=True)
            p.font.name = "Arial"
            p.font.size = Pt(18)
            p.font.bold = True
            p.font.color.rgb = self._get_color('teal')
            p.space_after = Pt(8)

        # Description (card-description or just p)
        desc = card.find(class_='card-description')
        if desc:
            p = tf.add_paragraph()
            p.text = desc.get_text(strip=True)
            p.font.name = "Arial"
            p.font.size = Pt(14)
            p.font.color.rgb = RGBColor(200, 200, 210)
            p.space_after = Pt(10)

        # Main bullets
        ul = card.find('ul', recursive=False)
        if not ul:
            # Try to find ul not in considerations
            considerations = card.find(class_='considerations')
            for potential_ul in card.find_all('ul'):
                if considerations and potential_ul in considerations.descendants:
                    continue
                ul = potential_ul
                break

        if ul:
            for li in ul.find_all('li', recursive=False):
                self._add_bullet(tf, li.get_text(strip=True), font_size=13)

        # Considerations section
        considerations = card.find(class_='considerations')
        if considerations:
            # Considerations header
            p = tf.add_paragraph()
            p.text = ""
            p.space_before = Pt(8)

            p = tf.add_paragraph()
            p.text = "CONSIDERATIONS"
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = self._get_color('accent_purple')
            p.space_after = Pt(6)

            # Consideration bullets
            cons_ul = considerations.find('ul')
            if cons_ul:
                for li in cons_ul.find_all('li'):
                    self._add_bullet(
                        tf, li.get_text(strip=True),
                        font_size=11,
                        color=RGBColor(160, 160, 170)
                    )
