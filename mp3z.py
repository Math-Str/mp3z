#head
import sys
from pathlib import Path
import pygame
import tkinter as tk
from tkinter import ttk

#path
def resource_path(relative_path):
    if getattr(sys, 'frozen', False):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent

    return str(base_path / relative_path)

#logic
pygame.mixer.init()

root = tk.Tk()
root.title("MP3Z")

if sys.platform == "win32":
    try:
        root.iconbitmap(resource_path("assets/favicon.ico"))
    except tk.TclError:
        pass

root.geometry("340x95")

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

#playlist
fila = []
indice = 0

#event
tocando = False

def verificar_eventos():
    global tocando

    if tocando and not pygame.mixer.music.get_busy():
        tocando = False
        proxima()

    root.after(500, verificar_eventos)

#functions
def abrir():
    global indice

    from tkinter.filedialog import askopenfilenames

    arquivos = askopenfilenames(
        filetypes=[("MP3", "*.mp3")]
    )
    if arquivos:
        fila.extend(arquivos)

        if len(fila) == len(arquivos):
            indice = 0
            tocar()

def tocar():
    global tocando

    if fila:
        pygame.mixer.music.load(fila[indice])
        pygame.mixer.music.play()
        tocando = True
        nome.config(text=Path(fila[indice]).name)

def proxima():
    global indice

    if fila:
        indice = (indice + 1) % len(fila)
        tocar()

def anterior():
    global indice
    if fila:
        indice = (indice - 1) % len(fila)
        tocar()

def pausar():
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.pause()
    else:
        pygame.mixer.music.unpause()

def parar():
    global tocando

    tocando = False
    pygame.mixer.music.stop()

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

ttk.Button(botoes, text="Abrir", command=abrir).pack(side="left", padx=3)
ttk.Button(botoes, text="Play", command=tocar).pack(side="left", padx=3)
ttk.Button(botoes, text="Pause", command=pausar).pack(side="left", padx=3)
ttk.Button(botoes, text="Stop", command=parar).pack(side="left", padx=3)

#run
if arquivo:
    tocar()

verificar_eventos()
root.mainloop()
