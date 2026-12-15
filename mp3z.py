#head
import sys
from pathlib import Path
import pygame
import tkinter as tk
from tkinter import ttk
#modules
import state

#path
def resource_path(relative_path):
    if getattr(sys, 'frozen', False):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent

    return str(base_path / relative_path)

#logic
try:
    pygame.mixer.init()
except pygame.error as erro:
    print(f"Erro ao inicializar o áudio: {erro}")
    sys.exit(1)

root = tk.Tk()
root.title("MP3Z")

if sys.platform == "win32":
    try:
        root.iconbitmap(resource_path("assets/favicon.ico"))
    except tk.TclError:
        pass

root.geometry("510x90")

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

    :return:
    """
    global tocando

    if state.tocando and not state.pausado:
        if not pygame.mixer.music.get_busy():
            state.tocando = False
            proxima()

    root.after(500, verificar_eventos)

#functions
def abrir():
    global indice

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
            indice = 0
            tocar()

def volume(valor):
    pygame.mixer.music.set_volume(float(valor))

def tocar():
    global tocando, pausado

    if state.fila:
        try:
            pygame.mixer.music.load(state.fila[state.indice])
            pygame.mixer.music.play()

        except (pygame.error, OSError) as erro:
            print(f"Erro ao reproduzir faixa: {erro}")

        tocando = True
        pausado = False

        nome.config(text=Path(state.fila[indice]).name)

def proxima():
    global indice

    if state.fila:
        indice = (indice + 1) % len(fila)
        tocar()

def anterior():
    global indice
    if state.fila:
        indice = (indice - 1) % len(fila)
        tocar()

def pausar():
    global pausado

    if tocando and not pausado:
        pygame.mixer.music.pause()
        pausado = True

    elif pausado:
        pygame.mixer.music.unpause()
        pausado = False

def parar():
    global tocando, pausado

    pygame.mixer.music.stop()
    tocando = False
    pausado = False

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
    botoes, text="Abrir", command=abrir).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Play", command=tocar).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Pause", command=pausar).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Stop", command=parar).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Proxima", command=proxima).pack(side="left", padx=3)
ttk.Button(
    botoes, text="Anterior", command=anterior).pack(side="left", padx=3)

#run
if arquivo:
   if Path(arquivo).is_file():
       state.fila.append(arquivo)
       tocar()
   else:
       print("Arquivo não encontrado.")

verificar_eventos()
root.mainloop()
