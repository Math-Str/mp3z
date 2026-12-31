The module is the playback controller of a Tkinter/pygame music player. It holds no UI widgets of its own; it drives the shared state module (fila, indice, tocando, pausado) and reaches into gui lazily (import inside tocar) to update the track label.

Responsibilities

    abrir() — Opens a multi-select file dialog (MP3, WAV, OGG, FLAC, or any file), appends the chosen paths to state.fila, and, if the queue was empty before the selection, sets state.indice = 0 and calls tocar() to start playback.
    volume(valor) — Sets pygame.mixer.music volume from a floatable value; exceptions (e.g. mixer not initialised) are printed and swallowed.
    _clean_player() — Stops and unloads the current track before loading another, ignoring errors if unload is unavailable, and resets tocando/pausado to False.
    tocar(times=0) — Plays state.fila[state.indice], wrapping the index modulo queue length. Empty queue → clears tocando and shows "Nenhuma música.". If the file is missing, or load/play raises, it logs the error, advances the index, and retries the next track via gui.root.after(0, lambda t=times + 1: tocar(t)) — using the Tk event loop instead of recursion, capped so it never retries more than len(fila) times ("Nenhuma faixa reproduzível."). On success it sets tocando=True, pausado=False, and puts the filename in gui.nome.
    proxima() / anterior() — Advance or rewind one position, wrapping in both directions, then call tocar().
    pausar() — Toggles between pause and unpause based on the current flags.
    parar() — Stops playback and clears tocando.

Quirks and caveats to record

    import resources is unused here.
    state.tocando = False is written twice in parar().
    Playback is one-shot: nothing auto-advances to the next track when a song ends, and nothing polls pygame.mixer.music.get_busy().
    Failure handling is deliberately broad (Exception) and silent apart from print; the player skips unplayable files rather than surfacing an error dialog.
    volume() passes the value straight to pygame, so callers must supply the 0.0–1.0 range pygame expects.
    tocar depends on gui.nome and gui.root.after, and the import of gui inside the function exists to avoid a circular import at module load.

by Lumo.
