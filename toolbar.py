"""Toolbar with navigation buttons and theme toggle."""

import tkinter as tk


class Toolbar:
    def __init__(self, parent, callbacks):
        """Create the toolbar.

        Args:
            parent: Parent tkinter widget.
            callbacks: Dict with keys:
                'open_file', 'open_folder', 'go_back', 'go_forward', 'toggle_theme'
        """
        self.callbacks = callbacks

        self.frame = tk.Frame(parent, height=40)
        self.frame.pack_propagate(False)

        btn_config = {
            "relief": "flat",
            "bd": 0,
            "padx": 10,
            "pady": 4,
            "font": ("Segoe UI", 10),
            "cursor": "hand2",
        }

        self.btn_open = tk.Button(
            self.frame, text="Open File",
            command=callbacks["open_file"], **btn_config,
        )
        self.btn_open.pack(side=tk.LEFT, padx=(8, 2), pady=4)

        self.btn_open_folder = tk.Button(
            self.frame, text="Open Folder",
            command=callbacks["open_folder"], **btn_config,
        )
        self.btn_open_folder.pack(side=tk.LEFT, padx=2, pady=4)

        self.btn_back = tk.Button(
            self.frame, text="< Back",
            command=callbacks["go_back"], **btn_config,
        )
        self.btn_back.pack(side=tk.LEFT, padx=2, pady=4)

        self.btn_forward = tk.Button(
            self.frame, text="Forward >",
            command=callbacks["go_forward"], **btn_config,
        )
        self.btn_forward.pack(side=tk.LEFT, padx=2, pady=4)

        # File path display
        self.path_label = tk.Label(
            self.frame, text="", anchor="w",
            font=("Segoe UI", 9), padx=8,
        )
        self.path_label.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=4)

        # Theme toggle
        self.btn_theme = tk.Button(
            self.frame, text="Theme",
            command=callbacks["toggle_theme"], **btn_config,
        )
        self.btn_theme.pack(side=tk.RIGHT, padx=(2, 8), pady=4)

    def pack(self, **kwargs):
        self.frame.pack(**kwargs)

    def set_path(self, text):
        """Update the file path display."""
        self.path_label.config(text=text)

    def update_theme_label(self, theme_name):
        """Update the theme button text."""
        icon = "Light" if theme_name == "light" else "Dark"
        self.btn_theme.config(text=f"Theme ({icon})")

    def apply_theme(self, colors):
        """Apply theme colors to toolbar widgets."""
        self.frame.config(bg=colors["toolbar_bg"])
        for btn in (self.btn_open, self.btn_open_folder,
                    self.btn_back, self.btn_forward, self.btn_theme):
            btn.config(
                bg=colors["btn_bg"],
                fg=colors["btn_fg"],
                activebackground=colors["btn_fg"],
                activeforeground=colors["btn_bg"],
            )
        self.path_label.config(
            bg=colors["toolbar_bg"],
            fg=colors["toolbar_fg"],
        )
