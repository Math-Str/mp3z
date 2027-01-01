#head
import sys
from pathlib import Path
import pygame
import tkinter as tk
#modules
import state
import functions
import gui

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
