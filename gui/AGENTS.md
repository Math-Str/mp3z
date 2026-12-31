This is the application entry point and GUI layer: it initialises the mixer, builds the Tkinter window and all widgets in the global namespace so that the other modules (functions, gui) can reach them, and wires widget callbacks to the functions module.

Responsibilities

    Startup — Imports pygame, tkinter/ttk, and the project's functions module. Calls pygame.mixer.init() inside try; on pygame.error it prints the error and exits with status 1. Exits before any window is created if there is no audio device.
    Window — Creates the Tk root titled "MP3Z", fixed size 510x128, non-resizable, background #B8DAFF; packs a Frame with a flat relief and an 8-pixel black highlight border.
    Argument — Reads an optional first positional CLI argument into the module-level arquivo (left None if absent).
    Track label — nome, a wrapping Label (280 px wrap) inside the frame, default text "Nenhuma música."; other modules write the current track name to it.
    Buttons — A botoes frame with six ttk.Buttons in a row: Abrir → functions.abrir, Play → functions.tocar, Pause → functions.pausar, Stop → functions.parar, Proxima → functions.proxima, Anterior → functions.anterior.
    Volume — A DoubleVar nivel_volume (initial 0.7) bound to a ttk.Scale from 0 to 1 (228 px) whose command is functions.volume, so dragging calls it on every change. Separately, pygame.mixer.music.set_volume(0.7) sets the initial mixer volume at the end of the module.
    Mouse-wheel volume — rolar_volume(event) handles <MouseWheel> and the Linux <Button-4>/<Button-5>, moves the variable by 0.05 per notch (Windows/macOS scaled by event.delta / 120), clamps to 0.0–1.0, calls functions.volume(novo), and returns "break" to stop further propagation.

Notes for AGENTS.md

    There is no if __name__ == "__main__": guard: importing this module builds the window and initialises the mixer as a side effect.
    Module-level globals root, frame, nome and nivel_volume are the API other modules rely on (functions.tocar uses gui.nome and gui.root.after); renaming them breaks the player.
    No root.mainloop() appears in this file — unless another module starts the loop (likely inside functions, which imports it lazily), the window would not stay open. Worth confirming when documenting the run command.
    Volume logic is duplicated: the DoubleVar default, the ttk.Scale range, the explicit set_volume(0.7) call, and the scroll step 0.05 are four separate places to keep in sync.
    import sys, pygame, tk, ttk all appear both at the top and, partly, in functions; the circular relationship is broken by functions importing gui only inside tocar().
    The arquivo CLI argument is stored but never used in this file.


by Lumo
