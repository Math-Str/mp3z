#head
import sys
from pathlib import Path
import pygame
import tkinter as tk
from tkinter import ttk
#modules
import state
import resources
import functions
import gui

#logic
try:
    pygame.mixer.init()
except pygame.error as erro:
    print(f"Erro ao inicializar o áudio: {erro}")
    sys.exit(1)

#icon use
if sys.platform == "win32":
    try:
        gui.root.iconbitmap(resources.resource_path("assets/favicon.ico",
must_exist=True))
    except (tk.TclError, OSError)as e:
        print(f"Aviso: favicon.ico não carregado({e}).")

#event
def verificar_eventos():
    """
    Polls whether the current track has finished and advances to the next one.
    Reschedules itself every 500 ms via root.after. Returns None.
    """
    try:
        if state.tocando and not state.pausado:
            if not pygame.mixer.music.get_busy():
                state.tocando = False
                functions.proxima()
    except Exception as erro:
        print(f"Erro no monitor de faixa: {erro}")
        state.tocando = False
    finally:
        gui.root.after(500, verificar_eventos)

#run
if gui.arquivo:
   if Path(gui.arquivo).is_file():
       state.fila.append(gui.arquivo)
       functions.tocar()
   else:
       print("Arquivo não encontrado.")

verificar_eventos()
gui.root.mainloop()
