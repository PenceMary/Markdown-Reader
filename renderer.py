"""Markdown to HTML rendering pipeline."""

import os
import re

import markdown


class MarkdownRenderer:
    def __init__(self, theme_manager):
        self.theme_manager = theme_manager

    def render(self, text, base_path=""):
        """Convert markdown text to a complete themed HTML document.

        Args:
            text: Markdown source text.
            base_path: Directory of the markdown file, used to resolve
                       relative image paths.
        Returns:
            Complete HTML string with embedded CSS.
        """
        pygments_style = self.theme_manager.get_pygments_style()

        md = markdown.Markdown(
            extensions=[
                "tables",
                "fenced_code",
                "codehilite",
                "toc",
                "nl2br",
            ],
            extension_configs={
                "codehilite": {
                    "noclasses": True,
                    "pygments_style": pygments_style,
                    "guess_lang": True,
                    "linenums": False,
                },
            },
        )

        html_body = md.convert(text)

        # Fix relative image paths to absolute file:/// URIs
        if base_path:
            html_body = self._resolve_image_paths(html_body, base_path)

        css = self.theme_manager.get_css()

        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>{css}</style>
</head>
<body>
{html_body}
</body>
</html>"""

    def _resolve_image_paths(self, html, base_path):
        """Convert relative image src to absolute file:/// URIs."""
        base_path = base_path.replace("\\", "/")
        if not base_path.endswith("/"):
            base_path += "/"

        def replace_src(match):
            src = match.group(1)
            if src.startswith(("http://", "https://", "file:///", "data:")):
                return match.group(0)
            abs_path = os.path.normpath(os.path.join(base_path, src))
            abs_path = abs_path.replace("\\", "/")
            return f'src="file:///{abs_path}"'

        return re.sub(r'src="([^"]*)"', replace_src, html)
