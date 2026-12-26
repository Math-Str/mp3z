#head
import sys
from pathlib import Path
import pygame
import tkinter as tk
from tkinter import ttk
#modules
import state
import resources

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
    for fn is None:
        continue
    try:
        fn()
    except Exception:
        pass
    state.tocando = False
    state.pausado = False

    ##########

    
def tocar():
    if arquivo:
        pygame.mixer.music.load(arquivo)
        pygame.mixer.music.play()
        nome.config(text=arquivo.split("/")[-1])

def pausar():
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.pause()
    else:
        pygame.mixer.music.unpause()

def parar():
    pygame.mixer.music.stop()

#Yet have to create the interface module, cleaning it from the main code
#and import it here, to use it.
