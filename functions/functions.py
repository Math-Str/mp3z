#head
from pathlib import Path
import pygame
#modules
import state

#function
def abrir():
    from tkinter.filedialog import askopenfilenames

    arquivos = askopenfilenames(
        filetypes=[
            ("MP3", "*.mp3"),
            ("WAV", "*.wav"),
            ("OGG", "*.ogg"),
            ("FLAC", "*.flac"),
            ("ALL files", "*.*")
        ]
    )
    if arquivos:
        state.fila.extend(arquivos)

        if len(state.fila) == len(arquivos):
            state.indice = 0
            tocar()

def volume(valor):
    try:
        pygame.mixer.music.set_volume(float(valor))
    except Exception as erro:
        print(f"Erro ao ajustar volume: {erro}")

def _clean_player():
    """
    Clean the mixer before loading another track.
    """
    for fn in (pygame.mixer.music.stop,
               getattr(pygame.mixer.music,"unload", None)):
        if fn is None:
            continue
        try:
            fn()
        except Exception:
            pass
    state.tocando = False
    state.pausado = False

def tocar(times=0):
    import gui
    if not state.fila:
        state.tocando = False
        gui.nome.config(text="Nenhuma música.")
        return

    #security lock
    if times >= len(state.fila):
        state.tocando = False
        gui.nome.config(text="Nenhuma faixa reproduzível.")
        print("Nenhuma faixa reproduzível na fila.")
        return

    state.indice %= len(state.fila)
    caminho = state.fila[state.indice]
    _clean_player()

    try:
        if not Path(caminho).is_file():
            raise OSError("Arquivo não encontrado")
        pygame.mixer.music.load(caminho)
        pygame.mixer.music.play()
    except Exception as erro:       #pygame.error, OSError,
# ValueError, ...

        print(f"Erro ao reproduzir '{caminho}': {erro}")
        state.indice = (state.indice + 1) % len(state.fila)

#do not let the pile get out of hand

        gui.root.after(0, lambda t=times + 1: tocar(t))
        return

    state.tocando = True
    state.pausado = False

    gui.nome.config(text=Path(caminho).name)

def proxima():
    if state.fila:
        state.indice = (state.indice + 1) % len(state.fila)
        tocar()

def anterior():
    if state.fila:
        state.indice = (state.indice - 1) % len(state.fila)
        tocar()

def pausar():
    if state.tocando and not state.pausado:
        pygame.mixer.music.pause()
        state.pausado = True

    elif state.pausado:
        pygame.mixer.music.unpause()
        state.pausado = False

def parar():
    pygame.mixer.music.stop()
    state.tocando = False
    state.tocando = False

#event

def verificar_eventos():
    """
    Polls whether the current track has finished and advances to the next one.
    Reschedules itself every 500 ms via gui.root.after. Returns none.
    """
    import gui
    try:
        if state.tocando and not state.pausado:
            if not pygame.mixer.music.get_busy():
                state.tocando = False
                proxima()
    except Exception as erro:
        print(f"Erro no monitor de faixa: {erro}")
        state.tocando = False
    finally:
        gui.root.after(500, verificar_eventos)
