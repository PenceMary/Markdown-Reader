"""mdReader - A desktop Markdown reader.

Usage:
    python main.py                  # Launch with empty viewer
    python main.py path/to/file.md  # Open a specific file
    python main.py path/to/folder   # Open a folder
"""

import sys
from app import MainApplication


def main():
    app = MainApplication()

    # Open file or folder if provided as argument
    if len(sys.argv) > 1:
        app.open_path(sys.argv[1])

    app.mainloop()


if __name__ == "__main__":
    main()
