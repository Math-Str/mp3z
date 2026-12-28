#head
import sys
from pathlib import Path
import pygame
import tkinter as tk
from tkinter import ttk
#modules
import state
import resources
#band-aid solution
from mp3z import root , nome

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
    if not state.fila:
        state.tocando = False
        nome.config(text="Nenhuma música.")
        return

    #security lock
    if times >= len(state.fila):
        state.tocando = False
        nome.config(text="Nenhuma faixa reproduzível.")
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

        root.after(0, lambda t=times + 1: tocar(t))
        return

    state.tocando = True
    state.pausado = False

    nome.config(text=Path(caminho).nome)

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
