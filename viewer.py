"""Document viewer using tkinterweb for HTML rendering."""

import webbrowser
import tkinter as tk

from tkinterweb import HtmlFrame


class DocumentViewer:
    def __init__(self, parent, on_navigate=None):
        """Create the document viewer.

        Args:
            parent: Parent tkinter widget.
            on_navigate: Callback(filename) when a local .md link is clicked.
        """
        self.on_navigate = on_navigate

        self.container = tk.Frame(parent)
        self.html_frame = HtmlFrame(
            self.container,
            messages_enabled=False,
            on_link_click=self._handle_link,
        )

        self.html_frame.pack(fill=tk.BOTH, expand=True)

    def pack(self, **kwargs):
        self.container.pack(**kwargs)

    def set_html(self, html):
        """Display HTML content."""
        self.html_frame.load_html(html)

    def clear(self):
        """Show empty state."""
        self.html_frame.load_html(
            "<html><body style='display:flex;align-items:center;"
            "justify-content:center;height:90vh;color:#999;font-size:18px;"
            "font-family:sans-serif;'>Open a Markdown file or folder to begin</body></html>"
        )

    def _handle_link(self, url):
        """Handle link clicks in the document."""
        if url.endswith((".md", ".markdown", ".mdown", ".mkd", ".mkdn")):
            if self.on_navigate:
                self.on_navigate(url)
        else:
            webbrowser.open(url)

    def get_widget(self):
        return self.container
