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

#logic
try:
    pygame.mixer.init()
except pygame.error as erro:
    print(f"Erro ao inicializar o áudio: {erro}")
    sys.exit(1)

root = tk.Tk()
root.title("MP3Z")

#icon use
if sys.platform == "win32":
    try:
        root.iconbitmap(resources.resource_path("assets/favicon.ico",
must_exist=True))
    except (tk.TclError, OSError)as e:
        print(f"Aviso: favicon.ico não carregado({e}).")

#window and frame configuration
root.geometry("510x128")

color = "#B8DAFF"
root.configure(bg=color)

frame = tk.Frame(
    root,
    bd=3,
    relief="flat",
    highlightthickness=8,
    highlightbackground="black",
    highlightcolor="black",
    bg=color
)
frame.pack()

root.resizable(False, False)

arquivo = sys.argv[1] if len(sys.argv) > 1 else None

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
        root.after(500, verificar_eventos)

#interface
nome = tk.Label(
    frame,
    text="Nenhuma música.",
    wraplength=280,
    bg=color
)
nome.pack(pady=12)

botoes = tk.Frame(frame, bg=color)
botoes.pack()

ttk.Button(
    botoes, text="Abrir", command=functions.abrir).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Play", command=functions.tocar).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Pause", command=functions.pausar).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Stop", command=functions.parar).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Proxima", command=functions.proxima).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Anterior", command=functions.anterior).pack(side="left", padx=3)

#volume
nivel_volume = tk.DoubleVar(value=0.7)

escala = ttk.Scale(
    frame,
    from_=0,
    to=1,
    variable=nivel_volume,
    command=functions.volume,
    length=228
)
escala.pack(anchor="center", pady=(15, 5))

def rolar_volume(event):
    PASSO = 0.05

    if event.num == 4:      #linux
        delta = PASSO
    elif event.num == 5:    #linux
        delta = -PASSO
    else:                   #windows / macOS
        delta = PASSO * (event.delta / 120)

    novo = min(1.0, max(0.0, nivel_volume.get() + delta))
    nivel_volume.set(novo)
    functions.volume(novo)
    return "break"          #break the event

escala.bind("<MouseWheel>", rolar_volume)
escala.bind("<Button-4>", rolar_volume)
escala.bind("<Button-5>", rolar_volume)

pygame.mixer.music.set_volume(0.7)

#run
if arquivo:
   if Path(arquivo).is_file():
       state.fila.append(arquivo)
       functions.tocar()
   else:
       print("Arquivo não encontrado.")

verificar_eventos()
root.mainloop()
