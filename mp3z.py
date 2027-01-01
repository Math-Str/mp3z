#head
import sys
from pathlib import Path
import pygame
#modules
import state
import functions
import gui

#run
if gui.arquivo:
   if Path(gui.arquivo).is_file():
       state.fila.append(gui.arquivo)
       functions.tocar()
   else:
       print("Arquivo não encontrado.")

functions.verificar_eventos()
gui.root.mainloop()
