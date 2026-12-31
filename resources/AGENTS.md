resources.py is a one-function path helper that resolves asset paths correctly both when running from source and when bundled by PyInstaller (or similar freezer).

resource_path(relative_path, *, must_exist=False)

    Candidate bases
        Frozen (sys.frozen truthy, i.e. running from a PyInstaller bundle): checks sys._MEIPASS first (the temporary extraction directory, defaulting to "." if the attribute is absent), then the directory containing the resolved executable (sys.executable).
        Not frozen (running from source): checks the directory of __file__ first, then its parent directory. This lets a path be resolved either relative to the module's own folder or to the project root one level up.
    Resolution — Iterates the bases in order and returns the first base / relative_path that exists as a file.
    Fallback — If nothing exists: raises FileNotFoundError(relative_path) when must_exist=True; otherwise returns the path under the first base anyway, so the caller gets a plausible string and fails later when it tries to open it.
    Returns a str, not a Path.

Notes for AGENTS.md

    relative_path is a single string argument; callers pass one segment or a joined subpath, not multiple parts.
    Search order is significant: for frozen builds the bundle contents win over files sitting next to the executable; for source runs the module directory wins over the project root. So a file placed in both locations resolves to the first match.
    The must_exist keyword is keyword-only (note the *).
    The function has no dependencies beyond sys and pathlib, and importing the module has no side effects.
    Currently no other module imports it — functions.py lists import resources but never calls it; the likely intent is to route image/icon or sound assets through it.

by Lumo
