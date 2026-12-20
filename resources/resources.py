#head
import sys
from pathlib import Path

#path
def resource_path(relative_path, *, must_exist=False):
    if getattr(sys, 'frozen', False):
        bases = [Path(getattr(sys, "_MEIPASS", ".")),
Path(sys.executable).resolve().parent]
    else:
        bases = [Path(__file__).resolve().parent,
Path(__file__).resolve().parent.parent]

    for base in bases:
        caminho =  base / relative_path
        if caminho.is_file():
            return str(caminho)

    if must_exist:
        raise FileNotFoundError(relative_path)
    return str(bases[0] / relative_path)
