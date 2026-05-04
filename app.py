"""Main application class orchestrating all components."""

import os
import tkinter as tk
from tkinter import filedialog, ttk, messagebox

from config import WINDOW_TITLE, WINDOW_WIDTH, WINDOW_HEIGHT, SIDEBAR_DEFAULT_WIDTH
from theme import ThemeManager
from renderer import MarkdownRenderer
from sidebar import FileTreePanel
from viewer import DocumentViewer
from toolbar import Toolbar


class MainApplication(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(WINDOW_TITLE)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.minsize(600, 400)

        # Core components
        self.theme_manager = ThemeManager()
        self.renderer = MarkdownRenderer(self.theme_manager)

        # State
        self.current_file = None
        self.current_dir = None
        self.history = []
        self.history_index = -1

        # Use clam theme for full control over ttk widget colors
        style = ttk.Style()
        style.theme_use("clam")

        # Build UI
        self._build_ui()
        self._apply_theme()
        self._bind_shortcuts()

        # Center on screen
        self.update_idletasks()
        x = (self.winfo_screenwidth() - WINDOW_WIDTH) // 2
        y = (self.winfo_screenheight() - WINDOW_HEIGHT) // 2
        self.geometry(f"+{x}+{y}")

    def _build_ui(self):
        # Status bar (bottom)
        self.status_bar = tk.Frame(self, height=24)
        self.status_bar.pack_propagate(False)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        self.status_label = tk.Label(
            self.status_bar, text="Ready", anchor="w",
            font=("Segoe UI", 9), padx=8,
        )
        self.status_label.pack(fill=tk.X)

        # Toolbar (top)
        self.toolbar = Toolbar(self, callbacks={
            "open_file": self.open_file_dialog,
            "open_folder": self.open_folder_dialog,
            "go_back": self.go_back,
            "go_forward": self.go_forward,
            "toggle_theme": self.toggle_theme,
        })
        self.toolbar.pack(side=tk.TOP, fill=tk.X)

        # Main paned window (sidebar + viewer)
        self.paned = ttk.PanedWindow(self, orient=tk.HORIZONTAL)
        self.paned.pack(fill=tk.BOTH, expand=True)

        # Sidebar
        sidebar_frame = tk.Frame(self.paned, width=SIDEBAR_DEFAULT_WIDTH)
        sidebar_frame.pack_propagate(False)
        self.sidebar = FileTreePanel(
            sidebar_frame, on_file_select=self._on_file_select
        )
        self.sidebar.pack(fill=tk.BOTH, expand=True)

        # Viewer
        viewer_frame = tk.Frame(self.paned)
        self.viewer = DocumentViewer(
            viewer_frame, on_navigate=self._on_navigate_link
        )
        self.viewer.pack(fill=tk.BOTH, expand=True)
        self.viewer.clear()

        self.paned.add(sidebar_frame, weight=0)
        self.paned.add(viewer_frame, weight=1)

    def _bind_shortcuts(self):
        self.bind("<Control-o>", lambda e: self.open_file_dialog())
        self.bind("<Control-O>", lambda e: self.open_folder_dialog())
        self.bind("<Control-t>", lambda e: self.toggle_theme())
        self.bind("<Control-q>", lambda e: self.destroy())
        self.bind("<F5>", lambda e: self._reload_current())

    # --- File operations ---

    def open_file_dialog(self):
        filepath = filedialog.askopenfilename(
            title="Open Markdown File",
            filetypes=[
                ("Markdown files", "*.md *.markdown *.mdown *.mkd *.mkdn"),
                ("All files", "*.*"),
            ],
        )
        if filepath:
            self._open_file(filepath)
            self.sidebar.load_single_file(filepath)
            if self.current_dir is None:
                self.current_dir = os.path.dirname(filepath)

    def open_folder_dialog(self):
        dirpath = filedialog.askdirectory(title="Open Folder")
        if dirpath:
            self.current_dir = dirpath
            self.sidebar.load_directory(dirpath)
            self.status_label.config(text=f"Opened: {dirpath}")

    def _open_file(self, filepath, add_history=True):
        """Open and render a markdown file."""
        filepath = os.path.normpath(filepath)
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()
        except UnicodeDecodeError:
            with open(filepath, "r", encoding="latin-1") as f:
                text = f.read()
        except OSError as e:
            messagebox.showerror("Error", f"Cannot open file:\n{e}")
            return

        self.current_file = filepath
        base_path = os.path.dirname(filepath)

        html = self.renderer.render(text, base_path)
        self.viewer.set_html(html)

        self.toolbar.set_path(filepath)
        self.status_label.config(
            text=f"{os.path.basename(filepath)}  |  {self.theme_manager.current.capitalize()} theme"
        )
        self.title(f"{os.path.basename(filepath)} - {WINDOW_TITLE}")

        if add_history:
            # Trim forward history when opening a new file
            self.history = self.history[: self.history_index + 1]
            self.history.append(filepath)
            self.history_index = len(self.history) - 1

    def _reload_current(self):
        """Reload the current file from disk."""
        if self.current_file:
            self._open_file(self.current_file, add_history=False)

    def _on_file_select(self, filepath):
        """Handle file selection from sidebar."""
        self._open_file(filepath)

    def _on_navigate_link(self, url):
        """Handle local .md link navigation."""
        if self.current_file:
            base = os.path.dirname(self.current_file)
            target = os.path.normpath(os.path.join(base, url))
            if os.path.isfile(target):
                self._open_file(target)
                self.sidebar.select_file(target)

    # --- Navigation ---

    def go_back(self):
        if self.history_index > 0:
            self.history_index -= 1
            filepath = self.history[self.history_index]
            self._open_file(filepath, add_history=False)
            self.sidebar.select_file(filepath)

    def go_forward(self):
        if self.history_index < len(self.history) - 1:
            self.history_index += 1
            filepath = self.history[self.history_index]
            self._open_file(filepath, add_history=False)
            self.sidebar.select_file(filepath)

    # --- Theme ---

    def toggle_theme(self):
        new_theme = self.theme_manager.toggle()
        self._apply_theme()
        # Re-render current file with new theme
        if self.current_file:
            self._open_file(self.current_file, add_history=False)

    def _apply_theme(self):
        """Apply current theme to all widgets."""
        colors = self.theme_manager.get_widget_colors()

        self.config(bg=colors["bg"])
        self.status_bar.config(bg=colors["status_bg"])
        self.status_label.config(bg=colors["status_bg"], fg=colors["status_fg"])

        self.toolbar.apply_theme(colors)
        self.toolbar.update_theme_label(self.theme_manager.current)
        self.sidebar.apply_theme(colors)

        # Style the paned window sash
        style = ttk.Style()
        style.configure("TPanedwindow", background=colors["bg"])

    # --- Public API ---

    def open_path(self, path):
        """Open a file or directory on startup."""
        if os.path.isfile(path):
            self._open_file(path)
            self.sidebar.load_single_file(path)
            self.current_dir = os.path.dirname(path)
        elif os.path.isdir(path):
            self.current_dir = path
            self.sidebar.load_directory(path)
            self.status_label.config(text=f"Opened: {path}")
