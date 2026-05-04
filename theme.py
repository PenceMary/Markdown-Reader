"""Theme management for mdReader."""

from config import THEMES, DEFAULT_THEME


class ThemeManager:
    def __init__(self):
        self.current = DEFAULT_THEME

    def get_colors(self):
        return THEMES[self.current]

    def get_pygments_style(self):
        return THEMES[self.current]["pygments_style"]

    def get_css(self):
        c = THEMES[self.current]
        return f"""
        body {{
            background: {c['bg']};
            color: {c['fg']};
            font-family: 'Segoe UI', 'Microsoft YaHei', Arial, sans-serif;
            font-size: 15px;
            line-height: 1.7;
            margin: 0;
            padding: 24px 32px;
        }}
        h1, h2, h3, h4, h5, h6 {{
            color: {c['heading_color']};
            margin-top: 1.4em;
            margin-bottom: 0.5em;
            font-weight: 600;
        }}
        h1 {{ font-size: 2em; border-bottom: 1px solid {c['border_color']}; padding-bottom: 0.3em; }}
        h2 {{ font-size: 1.5em; border-bottom: 1px solid {c['border_color']}; padding-bottom: 0.3em; }}
        h3 {{ font-size: 1.25em; }}
        h4 {{ font-size: 1em; }}
        a {{
            color: {c['link_color']};
            text-decoration: none;
        }}
        a:hover {{
            text-decoration: underline;
        }}
        code {{
            background: {c['code_bg']};
            color: {c['code_fg']};
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 0.9em;
        }}
        pre {{
            background: {c['code_bg']};
            border: 1px solid {c['code_border']};
            border-radius: 5px;
            padding: 12px 16px;
            overflow-x: auto;
            line-height: 1.5;
        }}
        pre code {{
            background: transparent;
            color: inherit;
            padding: 0;
            border-radius: 0;
            font-size: 0.9em;
        }}
        blockquote {{
            border-left: 4px solid {c['blockquote_border']};
            background: {c['blockquote_bg']};
            margin: 1em 0;
            padding: 0.5em 1em;
            color: {c['fg']};
        }}
        blockquote p {{
            margin: 0;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 1em 0;
        }}
        th, td {{
            border: 1px solid {c['table_border']};
            padding: 8px 12px;
            text-align: left;
        }}
        th {{
            background: {c['code_bg']};
            font-weight: 600;
        }}
        tr:nth-child(even) {{
            background: {c['table_stripe']};
        }}
        img {{
            max-width: 100%;
            height: auto;
            border-radius: 4px;
        }}
        hr {{
            border: none;
            border-top: 1px solid {c['border_color']};
            margin: 2em 0;
        }}
        ul, ol {{
            padding-left: 2em;
        }}
        li {{
            margin-bottom: 0.25em;
        }}
        p {{
            margin: 0.6em 0;
        }}
        """

    def get_widget_colors(self):
        c = THEMES[self.current]
        return {
            "bg": c["bg"],
            "fg": c["fg"],
            "widget_bg": c["widget_bg"],
            "widget_fg": c["widget_fg"],
            "toolbar_bg": c["toolbar_bg"],
            "toolbar_fg": c["toolbar_fg"],
            "status_bg": c["status_bg"],
            "status_fg": c["status_fg"],
            "tree_bg": c["tree_bg"],
            "tree_fg": c["tree_fg"],
            "tree_selected_bg": c["tree_selected_bg"],
            "tree_selected_fg": c["tree_selected_fg"],
            "btn_bg": c["btn_bg"],
            "btn_fg": c["btn_fg"],
        }

    def toggle(self):
        self.current = "dark" if self.current == "light" else "light"
        return self.current
