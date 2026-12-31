# Licenças de terceiros — MeuProjeto

Este diretório reúne os textos completos das licenças de todos os
componentes de terceiros embutidos no executável (PyInstaller) e no
instalador (Inno Setup) de MeuProjeto 1.0, projeto distribuído
sob GPL-3.0.

Gerado por `coletar_licencas.py`. Para refazer:

    python coletar_licencas.py

Os textos não foram editados: cada arquivo é cópia literal da origem
indicada abaixo e está registrado em `MANIFEST.sha256`.

## Arquivos e origem

| Arquivo | Componente | Licença | Origem |
|---|---|---|---|
| `LICENSE-GPL-3.0.txt` | @@PROJETO@@ (este projeto) | GPL-3.0 | https://www.gnu.org/licenses/gpl-3.0.txt |
| `LICENSE-Inno-Setup.txt` | Inno Setup @@INNOVER@@ | Inno Setup License | https://raw.githubusercontent.com/jrsoftware/issrc/main/license.txt |
| `LICENSE-LGPL-2.1.txt` | pygame @@PGVER@@ | LGPL-2.1 | https://www.pygame.org/docs/LGPL.txt |
| `LICENSE-PyInstaller.txt` | PyInstaller @@PIVER@@ | GPL-2.0-or-later + Bootloader Exception (Apache-2.0/MIT em partes) | C:\Users\admin\PycharmProjects\PythonProject1\.venv\Lib\site-packages\pyinstaller-6.22.3.dist-info\licenses\COPYING.txt |
| `LICENSE-Python-3.12.txt` | Python @@PYVER@@ (runtime + stdlib) | PSF License v2 + licenças de terceiros | C:\Users\admin\AppData\Local\Programs\Python\Python312\LICENSE.txt |
| `LICENSE-Tcl-Tk.txt` | Tcl e Tk (DLLs e dados do tkinter) | Tcl/Tk license (BSD-like) | https://raw.githubusercontent.com/tcltk/tcl/main/license.terms + C:\Users\admin\AppData\Local\Programs\Python\Python312\tcl\tk8.6\license.terms |
| `pygame-deps/LICENSE.FLAC.txt` | biblioteca nativa do wheel do pygame — `LICENSE.FLAC.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.FLAC.txt |
| `pygame-deps/LICENSE.fluidsynth.txt` | biblioteca nativa do wheel do pygame — `LICENSE.fluidsynth.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.fluidsynth.txt |
| `pygame-deps/LICENSE.freetype.txt` | biblioteca nativa do wheel do pygame — `LICENSE.freetype.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.freetype.txt |
| `pygame-deps/LICENSE.jpeg.txt` | biblioteca nativa do wheel do pygame — `LICENSE.jpeg.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.jpeg.txt |
| `pygame-deps/LICENSE.mpg123.txt` | biblioteca nativa do wheel do pygame — `LICENSE.mpg123.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.mpg123.txt |
| `pygame-deps/LICENSE.numpy.txt` | biblioteca nativa do wheel do pygame — `LICENSE.numpy.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.numpy.txt |
| `pygame-deps/LICENSE.ogg-vorbis.txt` | biblioteca nativa do wheel do pygame — `LICENSE.ogg-vorbis.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.ogg-vorbis.txt |
| `pygame-deps/LICENSE.opus.txt` | biblioteca nativa do wheel do pygame — `LICENSE.opus.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.opus.txt |
| `pygame-deps/LICENSE.opusfile.txt` | biblioteca nativa do wheel do pygame — `LICENSE.opusfile.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.opusfile.txt |
| `pygame-deps/LICENSE.png.txt` | biblioteca nativa do wheel do pygame — `LICENSE.png.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.png.txt |
| `pygame-deps/LICENSE.portmidi.txt` | biblioteca nativa do wheel do pygame — `LICENSE.portmidi.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.portmidi.txt |
| `pygame-deps/LICENSE.sdl2.txt` | biblioteca nativa do wheel do pygame — `LICENSE.sdl2.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.sdl2.txt |
| `pygame-deps/LICENSE.sdl2_image.txt` | biblioteca nativa do wheel do pygame — `LICENSE.sdl2_image.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.sdl2_image.txt |
| `pygame-deps/LICENSE.sdl2_mixer.txt` | biblioteca nativa do wheel do pygame — `LICENSE.sdl2_mixer.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.sdl2_mixer.txt |
| `pygame-deps/LICENSE.sse2neon-h.txt` | biblioteca nativa do wheel do pygame — `LICENSE.sse2neon-h.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.sse2neon-h.txt |
| `pygame-deps/LICENSE.tiff.txt` | biblioteca nativa do wheel do pygame — `LICENSE.tiff.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.tiff.txt |
| `pygame-deps/LICENSE.webp.txt` | biblioteca nativa do wheel do pygame — `LICENSE.webp.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.webp.txt |
| `pygame-deps/LICENSE.zlib.txt` | biblioteca nativa do wheel do pygame — `LICENSE.zlib.txt` | ver o próprio arquivo | https://raw.githubusercontent.com/pygame/pygame/2.6.1/docs/licenses/LICENSE.zlib.txt |

## Por que cada um está aqui

- **LICENSE-GPL-3.0.txt** — licença do próprio MeuProjeto; mantenha também
  na raiz do repositório.
- **LICENSE-LGPL-2.1.txt** — texto da GNU LGPL 2.1, sob a qual o pygame
  @@PYGAME_VERSION@@ é distribuído (fonte: documentação do pygame). A
  LGPL-2.1 é compatível com a GPL-3.0: a combinação pode ser distribuída
  sob GPL-3.0, desde que o texto da LGPL acompanhe.
- **pygame-deps/** — licenças das bibliotecas nativas que vêm dentro do
  wheel do pygame e que o PyInstaller copia para o executável: SDL2,
  SDL2_image, SDL2_mixer, SDL_gfx, FreeType, libpng, libjpeg, zlib,
  Ogg/Vorbis, Opus, FLAC, mpg123, modplug, portmidi, TIFF, WebP,
  FluidSynth, etc. O copyright de cada uma está no próprio arquivo.
- **LICENSE-Python-3.12.txt** — runtime do Python 3.12 (`python312.dll`,
  `python3.dll` e biblioteca padrão: `pathlib`, `sys`, `tkinter` e o que
  mais o programa importar). O `LICENSE.txt` do Python já inclui a PSF
  License e as licenças de terceiros embutidas na stdlib (OpenSSL,
  libffi, etc.).
- **LICENSE-Tcl-Tk.txt** — Tcl e Tk (os dois `license.terms`), trazidos
  porque `tkinter` é usado: `tcl86t.dll`, `tk86t.dll` e as pastas
  `_tcl_data`/`_tk_data` entram no pacote.
- **LICENSE-PyInstaller.txt** — PyInstaller @@PYINSTALLER_VERSION@@:
  código sob GPL-2.0-or-later com a *Bootloader Exception*, que permite
  embutir o bootloader em programas de qualquer licença e distribuir o
  executável gerado sem restrição adicional; run-time hooks em Apache-2.0,
  `isolated/` em MIT, e os headers das licenças estão no próprio arquivo.
- **LICENSE-Inno-Setup.txt** — Inno Setup @@INNO_VERSION@@, cujo motor de
  instalação fica embutido em `MeuProjeto-Setup.exe`. A licença dispensa
  crédito na tela do instalador e permite redistribuir o binário; manter
  o `license.txt` na pasta do aplicativo é a prática recomendada.

## Obrigações práticas (GPL-3.0 + PyInstaller + LGPL)

1. **Código-fonte correspondente.** O executável gerado pelo PyInstaller é
   obra combinada com o seu código GPL-3.0, então quem recebe o instalador
   precisa poder obter o código-fonte correspondente: o seu código, os
   arquivos `.iss`, o script de build e as versões exatas das dependências.
   Publique o repositório (https://github.com/USUARIO/REPO) e aponte para ele em
   `SOURCE-OFFER.txt`, no diálogo "Sobre" e no README.
   A *Bootloader Exception* do PyInstaller trata só do bootloader; não
   altera as obrigações da GPL-3.0 do seu programa.
2. **LGPL-2.1 do pygame.** Com `--onefile` o usuário não consegue trocar o
   pygame por conta própria; a forma usual de atender à LGPL é fornecer o
   código do pygame (público) mais os scripts de build — coberto pela
   publicação do repositório. Para eliminar a discussão, gere com
   `--onedir` e deixe as DLLs do pygame como arquivos soltos ao lado do
   exe.
3. **Inno Setup.** Não exige tela de crédito; o "About" padrão do
   instalador já traz o crédito.
4. **Runtime MSVC.** `vcruntime140.dll` e `api-ms-win-crt-*.dll` são
   redistribuídos nos termos do Visual Studio Redistributable da
   Microsoft; não há texto obrigatório a copiar, apenas mencionar em
   "Sobre", se quiser ser exaustivo.

## Incluir no Inno Setup (`.iss`)

```ini
[Files]
Source: "licenses\*"; DestDir: "{app}\licenses"; Flags: recursesubdirs ignoreversion
```

Se quiser usar a GPL-3.0 como página de licença do instalador, adicione em
`[Setup]`:

```ini
LicenseFile=licenses\LICENSE-GPL-3.0.txt
```

(A página de licença não substitui os arquivos da pasta `licenses`.)

## Diálogo "Sobre" (exemplo)

```
MeuProjeto 1.0 — © 2026 Seu Nome
Licenciado sob GNU GPL v3. Código-fonte: https://github.com/USUARIO/REPO
Componentes de terceiros: Python 3.12 (PSF License), pygame @@PYGAME_VERSION@@
(LGPL-2.1), Tcl/Tk, PyInstaller (GPL-2.0 + Bootloader Exception) e
Inno Setup. Licenças completas na pasta licenses\.
```
