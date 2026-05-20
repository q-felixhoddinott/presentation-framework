"""
PPTX generation package with battle-tested components.

Usage (HTML conversion - recommended):
    from shared.pptx import HTMLToPPTX

    converter = HTMLToPPTX("template.pptx")
    converter.convert("presentation.html", "output.pptx")

Usage (legacy manual approach):
    from shared.pptx import PPTXRenderer, SlideData, SlideCard

    renderer = PPTXRenderer("template.pptx")
    renderer.add_slide(SlideData(...))
    renderer.save("output.pptx")
"""

from .renderer import PPTXRenderer, SlideData, SlideCard
from .html_converter import HTMLToPPTX
from . import components

__all__ = ["PPTXRenderer", "SlideData", "SlideCard", "HTMLToPPTX", "components"]
