"""File tree sidebar using ttk.Treeview."""

import os
import tkinter as tk
from tkinter import ttk

from config import SUPPORTED_EXTENSIONS, SKIP_DIRS


class FileTreePanel:
    def __init__(self, parent, on_file_select=None):
        """Create the file tree panel.

        Args:
            parent: Parent tkinter widget.
            on_file_select: Callback(filepath) when a markdown file is selected.
        """
        self.on_file_select = on_file_select
        self.root_path = None

        self.container = tk.Frame(parent)

        # Header label
        self.header = tk.Label(
            self.container, text="Files", anchor="w",
            font=("Segoe UI", 10, "bold"), padx=8, pady=4,
        )
        self.header.pack(fill=tk.X)

        # Treeview with scrollbar
        self.tree_frame = tk.Frame(self.container)
        self.tree_frame.pack(fill=tk.BOTH, expand=True)

        self.scrollbar = ttk.Scrollbar(self.tree_frame, orient=tk.VERTICAL)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree = ttk.Treeview(
            self.tree_frame,
            yscrollcommand=self.scrollbar.set,
            selectmode="browse",
        )
        self.tree.pack(fill=tk.BOTH, expand=True)
        self.scrollbar.config(command=self.tree.yview)

        # Bind selection event
        self.tree.bind("<<TreeviewSelect>>", self._on_select)

        # Store full paths in a dict: iid -> absolute path
        self._path_map = {}

    def pack(self, **kwargs):
        self.container.pack(**kwargs)

    def load_directory(self, dirpath):
        """Populate tree with markdown files from a directory."""
        self.tree.delete(*self.tree.get_children())
        self._path_map.clear()
        self.root_path = os.path.normpath(dirpath)

        self.header.config(text=os.path.basename(self.root_path))
        self._scan_dir(self.root_path, "")

    def load_single_file(self, filepath):
        """Show a single file in the tree."""
        self.tree.delete(*self.tree.get_children())
        self._path_map.clear()
        self.root_path = os.path.dirname(os.path.normpath(filepath))

        self.header.config(text=os.path.basename(filepath))
        iid = self.tree.insert("", "end", text=os.path.basename(filepath), open=True)
        self._path_map[iid] = os.path.normpath(filepath)
        self.tree.selection_set(iid)

    def select_file(self, filepath):
        """Select a specific file in the tree."""
        filepath = os.path.normpath(filepath)
        for iid, path in self._path_map.items():
            if path == filepath:
                self.tree.selection_set(iid)
                self.tree.see(iid)
                break

    def _scan_dir(self, dirpath, parent_iid):
        """Recursively scan directory and populate tree."""
        try:
            entries = sorted(os.listdir(dirpath))
        except PermissionError:
            return

        # Separate dirs and files
        dirs = []
        files = []
        for entry in entries:
            if entry.startswith("."):
                continue
            full = os.path.join(dirpath, entry)
            if os.path.isdir(full):
                if entry not in SKIP_DIRS:
                    # Only include dirs that contain markdown files
                    if self._has_markdown_files(full):
                        dirs.append(entry)
            elif os.path.isfile(full):
                _, ext = os.path.splitext(entry)
                if ext.lower() in SUPPORTED_EXTENSIONS:
                    files.append(entry)

        # Add directories
        for dirname in dirs:
            full_dir = os.path.join(dirpath, dirname)
            iid = self.tree.insert(
                parent_iid, "end", text=f"📁 {dirname}", open=False
            )
            self._path_map[iid] = full_dir
            # Add a placeholder child so the expand arrow appears
            self.tree.insert(iid, "end", text="")
            # Bind expand to lazy-load children
            self.tree.bind(
                "<<TreeviewOpen>>",
                lambda e: self._on_expand(e),
                add="+",
            )

        # Add files
        for filename in files:
            full_file = os.path.join(dirpath, filename)
            iid = self.tree.insert(
                parent_iid, "end", text=f"  📄 {filename}"
            )
            self._path_map[iid] = full_file

    def _on_expand(self, event):
        """Lazy-load directory contents when expanded."""
        iid = self.tree.focus()
        path = self._path_map.get(iid)
        if not path or not os.path.isdir(path):
            return

        # Remove placeholder children
        children = self.tree.get_children(iid)
        if children and self.tree.item(children[0])["text"] == "":
            self.tree.delete(children[0])
            self._scan_dir(path, iid)

    def _on_select(self, event):
        """Handle file selection."""
        selection = self.tree.selection()
        if not selection:
            return
        iid = selection[0]
        path = self._path_map.get(iid)
        if path and os.path.isfile(path) and self.on_file_select:
            self.on_file_select(path)

    def _has_markdown_files(self, dirpath):
        """Check if directory contains markdown files (recursively)."""
        try:
            for entry in os.listdir(dirpath):
                if entry.startswith("."):
                    continue
                full = os.path.join(dirpath, entry)
                if os.path.isfile(full):
                    _, ext = os.path.splitext(entry)
                    if ext.lower() in SUPPORTED_EXTENSIONS:
                        return True
                elif os.path.isdir(full) and entry not in SKIP_DIRS:
                    if self._has_markdown_files(full):
                        return True
        except (PermissionError, OSError):
            pass
        return False

    def apply_theme(self, colors):
        """Apply theme colors to the sidebar widgets."""
        self.container.config(bg=colors["widget_bg"])
        self.tree_frame.config(bg=colors["widget_bg"])
        self.header.config(bg=colors["widget_bg"], fg=colors["widget_fg"])

        style = ttk.Style()
        style.configure(
            "Treeview",
            background=colors["tree_bg"],
            foreground=colors["tree_fg"],
            fieldbackground=colors["tree_bg"],
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background=colors["widget_bg"],
            foreground=colors["widget_fg"],
        )
        style.map(
            "Treeview",
            background=[("selected", colors["tree_selected_bg"])],
            foreground=[("selected", colors["tree_selected_fg"])],
        )
