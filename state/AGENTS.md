state.py is the shared mutable state of the player: it defines global variables only, with no functions, no classes, and no side effects on import.

Contents

    fila = [] — the playlist: a list of track paths (absolute path strings, as returned by askopenfilenames). Mutated in place by functions.abrir() via fila.extend(...); indexed by the other modules.
    indice = 0 — the index of the currently selected track within fila; always kept normalized modulo len(fila) by tocar, proxima and anterior.
    tocando = False — playback flag: set True when a track actually starts, False on stop, on empty/unplayable queue, and inside _clean_player().
    pausado = False — pause flag: toggled by functions.pausar(), reset to False when a track starts or the player is cleaned.

Notes for AGENTS.md

    This module is the cross-module coupling point: gui.py imports it only indirectly, functions.py reads and writes all four names directly (state.fila, state.indice, state.tocando, state.pausado). Renaming any of them breaks both modules.
    State is process-global and lives only in memory — the playlist is not persisted to disk, so it is lost on exit.
    No locking or thread safety: all mutation happens on the Tk main thread (callbacks and root.after), so keep it that way.
    fila is a module-level list mutated by reference; never rebind it (state.fila = [...]) in one module if another may hold the old reference — mutate it instead.

By Lumo.
