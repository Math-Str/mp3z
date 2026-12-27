import sys
import pygame
import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("MP3Z")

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
#bruh its all broken !
