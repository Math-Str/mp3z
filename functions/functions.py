#head
import sys
import pygame
import tkinter as tk
from tkinter import ttk
#modules
import interface

#function
def abrir():
    global arquivo
    from tkinter.filedialog import askopenfilename
    arquivo = askopenfilename(filetypes=[("MP3", "*.mp3")])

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