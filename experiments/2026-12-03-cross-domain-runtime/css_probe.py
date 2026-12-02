"""Check one authored box model fixture with the WeasyPrint layout engine."""

import json
from importlib.metadata import version

from weasyprint import HTML


def geometry(sizing, font_unit):
    html = f"""<!doctype html>
    <style>
      html {{ font-size: 18px }}
      #outer {{ display: block; font-size: 12px; box-sizing: {sizing};
                width: 10{font_unit}; padding: 0 1{font_unit}; border: 0 }}
      #inner {{ display: block; width: 100%; height: 1px }}
    </style>
    <div id="outer"><div id="inner"></div></div>
    """
    page, = HTML(string=html).render().pages
    # Private inspection API, used only with the pinned engine release.
    boxes = {box.element.get("id"): box for box in page._page_box.descendants()
             if box.element is not None and box.element.get("id") is not None}
    parent, child = boxes["outer"], boxes["inner"]
    return {
        "border_box_css_px": parent.border_width(),
        "parent_content_css_px": parent.width,
        "child_content_css_px": child.width,
        "horizontal_padding_css_px": [parent.padding_left, parent.padding_right],
    }


if __name__ == "__main__":
    data = {}
    for name, sizing, unit, expected in [
        ("target", "border-box", "rem", (180, 144, 18)),
        ("content_box_control", "content-box", "rem", (216, 180, 18)),
        ("local_font_control", "border-box", "em", (120, 96, 12)),
    ]:
        outer, content, pad = expected
        actual = geometry(sizing, unit)
        assert actual == {
            "border_box_css_px": outer, "parent_content_css_px": content,
            "child_content_css_px": content, "horizontal_padding_css_px": [pad, pad],
        }, (name, actual)
        data[name] = actual
    print(json.dumps({
        "engine": "WeasyPrint", "version": version("WeasyPrint"),
        "geometry": data,
    }, indent=2))
