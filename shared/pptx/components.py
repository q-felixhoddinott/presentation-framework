"""
Reusable PPTX components with battle-tested formatting.

These components encapsulate PowerPoint formatting that has been validated
to render correctly. When issues are found, fix them here so all presentations
benefit.
"""

from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pathlib import Path
import yaml

NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"

# Load styles
_styles_path = Path(__file__).parent / "styles.yaml"
with open(_styles_path) as f:
    STYLES = yaml.safe_load(f)


def hex_to_rgb(hex_color: str) -> RGBColor:
    """Convert hex string to RGBColor."""
    hex_color = hex_color.lstrip('#')
    return RGBColor(
        int(hex_color[0:2], 16),
        int(hex_color[2:4], 16),
        int(hex_color[4:6], 16)
    )


def get_color(name: str) -> RGBColor:
    """Get color by name from styles."""
    return hex_to_rgb(STYLES["colors"][name])


def add_section_tag(slide, text: str, left: float, top: float):
    """
    Add a section tag (e.g., 'R&D Innovation').

    Args:
        slide: PowerPoint slide object
        text: Tag text (usually uppercase category)
        left: Left position in inches
        top: Top position in inches
    """
    shape = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(2), Inches(0.3)
    )
    tf = shape.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = text
    p.font.name = STYLES["fonts"]["primary"]
    p.font.size = Pt(STYLES["font_sizes"]["section_tag"])
    p.font.color.rgb = get_color("teal")
    p.font.bold = True


def add_title(slide, text: str, left: float, top: float, width: float = 8):
    """
    Add a slide title.

    Args:
        slide: PowerPoint slide object
        text: Title text
        left: Left position in inches
        top: Top position in inches
        width: Width in inches
    """
    shape = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(width), Inches(0.6)
    )
    tf = shape.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = text
    p.font.name = STYLES["fonts"]["primary"]
    p.font.size = Pt(STYLES["font_sizes"]["title"])
    p.font.color.rgb = get_color("white")
    p.font.bold = True


def add_description(slide, text: str, left: float, top: float, width: float = 8):
    """
    Add a slide description/subtitle.

    Args:
        slide: PowerPoint slide object
        text: Description text
        left: Left position in inches
        top: Top position in inches
        width: Width in inches
    """
    shape = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(width), Inches(0.4)
    )
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.name = STYLES["fonts"]["primary"]
    p.font.size = Pt(STYLES["font_sizes"]["description"])
    p.font.color.rgb = get_color("light_gray")


def _add_bullet_paragraph(tf, text: str, font_size: int, color: RGBColor,
                          bullet_color_hex: str, space_before: int = 3):
    """
    Add a bullet paragraph with proper hanging indent.

    IMPORTANT: marL and indent must be plain attributes, NOT namespaced.
    Using qn('a:marL') incorrectly adds namespace prefix which PowerPoint ignores.
    """
    p = tf.add_paragraph()
    p.text = text
    p.font.name = STYLES["fonts"]["primary"]
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.space_before = Pt(space_before)
    p.alignment = PP_ALIGN.LEFT

    # Hanging indent - these MUST be plain attributes
    margin_emu = int(Inches(STYLES["layout"]["bullet_margin"]))
    p._pPr.set('marL', str(margin_emu))
    p._pPr.set('indent', str(-margin_emu))

    # Bullet with spacing (include spaces in char for visual separation)
    buFont = parse_xml(f'<a:buFont xmlns:a="{NS_A}" typeface="{STYLES["fonts"]["bullet"]}"/>')
    buChar = parse_xml(f'<a:buChar xmlns:a="{NS_A}" char="•  "/>')
    buClr = parse_xml(f'<a:buClr xmlns:a="{NS_A}"><a:srgbClr val="{bullet_color_hex}"/></a:buClr>')
    p._pPr.insert(0, buClr)
    p._pPr.insert(1, buFont)
    p._pPr.insert(2, buChar)

    return p


def add_card_3col(slide, title: str, description: str, bullets: list[str],
                  left: float, top: float, width: float, height: float):
    """
    Add a 3-column style card with title, description, subheading, and bullets.

    Used for side-by-side comparison cards (e.g., Objective | Description | Approach).

    Args:
        slide: PowerPoint slide object
        title: Card title (teal)
        description: Description text (gray)
        bullets: List of bullet points
        left, top, width, height: Position and size in inches
    """
    padding = STYLES["layout"]["card_padding"]

    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = get_color("card_bg")
    shape.line.color.rgb = get_color("mid_purple")
    shape.line.width = Pt(STYLES["layout"]["card_border_width"])
    shape.adjustments[0] = STYLES["layout"]["card_corner_radius"]

    tf = shape.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.margin_left = Inches(padding)
    tf.margin_right = Inches(padding)
    tf.margin_top = Inches(padding)
    tf.margin_bottom = Inches(padding)

    # Title
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = STYLES["fonts"]["primary"]
    p.font.size = Pt(STYLES["font_sizes"]["card_title"])
    p.font.color.rgb = get_color("teal")
    p.font.bold = True
    p.alignment = PP_ALIGN.LEFT
    p.space_after = Pt(STYLES["spacing"]["title_after"])

    # Description
    p = tf.add_paragraph()
    p.text = description
    p.font.name = STYLES["fonts"]["primary"]
    p.font.size = Pt(STYLES["font_sizes"]["card_description"])
    p.font.color.rgb = get_color("light_gray")
    p.alignment = PP_ALIGN.LEFT
    p.space_after = Pt(STYLES["spacing"]["description_after"])

    # Approach subheading
    p = tf.add_paragraph()
    p.text = "Approach"
    p.font.name = STYLES["fonts"]["primary"]
    p.font.size = Pt(STYLES["font_sizes"]["subheading"])
    p.font.color.rgb = get_color("accent_purple")
    p.font.bold = True
    p.alignment = PP_ALIGN.LEFT
    p.space_after = Pt(STYLES["spacing"]["subheading_after"])

    # Bullets
    for bullet in bullets:
        _add_bullet_paragraph(
            tf, bullet,
            font_size=STYLES["font_sizes"]["bullet"],
            color=get_color("white"),
            bullet_color_hex=STYLES["colors"]["teal"],
            space_before=STYLES["spacing"]["bullet_before"]
        )


def add_card_stacked(slide, title: str, body: str, bullets: list[str],
                     considerations: list[str], left: float, top: float,
                     width: float, height: float):
    """
    Add a stacked/full-width card with title, body, bullets, and optional considerations.

    Used for detailed content cards that span full width.

    Args:
        slide: PowerPoint slide object
        title: Card title (teal)
        body: Body paragraph text
        bullets: List of bullet points
        considerations: List of consideration bullet points (gray, smaller)
        left, top, width, height: Position and size in inches
    """
    padding = STYLES["layout"]["card_padding_large"]

    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = get_color("card_bg")
    shape.line.color.rgb = get_color("mid_purple")
    shape.line.width = Pt(STYLES["layout"]["card_border_width"])
    shape.adjustments[0] = STYLES["layout"]["card_corner_radius_small"]

    tf = shape.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.margin_left = Inches(padding)
    tf.margin_right = Inches(padding)
    tf.margin_top = Inches(padding)
    tf.margin_bottom = Inches(padding)

    # Title
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = STYLES["fonts"]["primary"]
    p.font.size = Pt(STYLES["font_sizes"]["card_title_large"])
    p.font.color.rgb = get_color("teal")
    p.font.bold = True
    p.alignment = PP_ALIGN.LEFT
    p.space_after = Pt(STYLES["spacing"]["title_after"])

    # Body
    p = tf.add_paragraph()
    p.text = body
    p.font.name = STYLES["fonts"]["primary"]
    p.font.size = Pt(STYLES["font_sizes"]["card_body"])
    p.font.color.rgb = get_color("white")
    p.alignment = PP_ALIGN.LEFT
    p.space_after = Pt(8)

    # Bullets
    for bullet in bullets:
        _add_bullet_paragraph(
            tf, bullet,
            font_size=STYLES["font_sizes"]["bullet_large"],
            color=get_color("white"),
            bullet_color_hex=STYLES["colors"]["teal"],
            space_before=STYLES["spacing"]["bullet_before"]
        )

    # Considerations section
    if considerations:
        # Spacer
        p = tf.add_paragraph()
        p.text = ""
        p.space_before = Pt(10)

        # Considerations header
        p = tf.add_paragraph()
        p.text = "Considerations"
        p.font.name = STYLES["fonts"]["primary"]
        p.font.size = Pt(STYLES["font_sizes"]["subheading"])
        p.font.color.rgb = get_color("teal")
        p.font.bold = True
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(STYLES["spacing"]["subheading_after"])

        # Consideration bullets
        for c in considerations:
            _add_bullet_paragraph(
                tf, c,
                font_size=STYLES["font_sizes"]["consideration"],
                color=get_color("light_gray"),
                bullet_color_hex=STYLES["colors"]["light_gray"],
                space_before=STYLES["spacing"]["consideration_before"]
            )


def set_slide_background(slide, color_name: str = "deep_purple"):
    """
    Set the slide background color.

    Args:
        slide: PowerPoint slide object
        color_name: Color name from styles (default: deep_purple)
    """
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = get_color(color_name)


def add_slide_header(slide, section_tag: str, title: str, description: str,
                     left: float = None, top: float = None, background: str = None):
    """
    Add a complete slide header with section tag, title, and description.

    Args:
        slide: PowerPoint slide object
        section_tag: Category tag (e.g., "R&D Innovation")
        title: Slide title
        description: Slide description
        left: Left margin (defaults to style)
        top: Top margin (defaults to style)
        background: Background color name (if set, overrides slide background)
    """
    left = left or STYLES["layout"]["slide_margin_left"]
    top = top or STYLES["layout"]["slide_margin_top"]

    if background:
        set_slide_background(slide, background)

    add_section_tag(slide, section_tag, left, top)
    add_title(slide, title, left, top + 0.3)
    add_description(slide, description, left, top + 0.9, width=10)
