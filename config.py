"""Constants and default settings for mdReader."""

# Window
WINDOW_TITLE = "mdReader"
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
SIDEBAR_MIN_WIDTH = 150
SIDEBAR_DEFAULT_WIDTH = 250

# File extensions
SUPPORTED_EXTENSIONS = {".md", ".markdown", ".mdown", ".mkd", ".mkdn"}

# Directories to skip when scanning
SKIP_DIRS = {
    ".git", ".svn", ".hg", "node_modules", "__pycache__",
    ".idea", ".vscode", ".vs", "venv", ".venv", "env",
}

# Theme definitions
THEMES = {
    "light": {
        # HTML/CSS colors
        "pygments_style": "default",
        "bg": "#ffffff",
        "fg": "#1a1a2e",
        "heading_color": "#16213e",
        "code_bg": "#f4f4f8",
        "code_fg": "#c7254e",
        "code_border": "#e0e0e0",
        "link_color": "#0066cc",
        "border_color": "#dddddd",
        "table_stripe": "#f9f9f9",
        "table_border": "#cccccc",
        "blockquote_bg": "#f9f9f9",
        "blockquote_border": "#cccccc",
        # Tkinter widget colors
        "widget_bg": "#f5f5f5",
        "widget_fg": "#333333",
        "toolbar_bg": "#e8e8e8",
        "toolbar_fg": "#333333",
        "status_bg": "#e8e8e8",
        "status_fg": "#555555",
        "tree_bg": "#ffffff",
        "tree_fg": "#333333",
        "tree_selected_bg": "#0078d7",
        "tree_selected_fg": "#ffffff",
        "btn_bg": "#e0e0e0",
        "btn_fg": "#333333",
    },
    "dark": {
        # HTML/CSS colors
        "pygments_style": "monokai",
        "bg": "#1e1e2e",
        "fg": "#cdd6f4",
        "heading_color": "#89b4fa",
        "code_bg": "#313244",
        "code_fg": "#f38ba8",
        "code_border": "#45475a",
        "link_color": "#89b4fa",
        "border_color": "#45475a",
        "table_stripe": "#262637",
        "table_border": "#45475a",
        "blockquote_bg": "#262637",
        "blockquote_border": "#585b70",
        # Tkinter widget colors
        "widget_bg": "#181825",
        "widget_fg": "#cdd6f4",
        "toolbar_bg": "#181825",
        "toolbar_fg": "#cdd6f4",
        "status_bg": "#181825",
        "status_fg": "#a6adc8",
        "tree_bg": "#1e1e2e",
        "tree_fg": "#cdd6f4",
        "tree_selected_bg": "#89b4fa",
        "tree_selected_fg": "#1e1e2e",
        "btn_bg": "#313244",
        "btn_fg": "#cdd6f4",
    },
}

DEFAULT_THEME = "light"
