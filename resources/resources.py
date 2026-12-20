#head
import sys
from pathlib import Path
import pygame
import tkinter as tk
from tkinter import ttk
#modules
import state

#path
def resource_path(relative_path, *, must_exist=False):
    if getattr(sys, 'frozen', False):
        base = getattr(sys, "_MEIPASS", None)
        if base:
            base_path = Path(base)
        else:
            base_path = Path(sys.executable).resolve().parent
    else:
        base_path = Path(__file__).resolve().parent

    caminho = base_path / relative_path
    if must_exist and not caminho.isfile():
        raise FileNotFoundError(caminho)
    return str(caminho)