r"""Build the book (A4, paged). Run from lecture-notes/.

  python build.py           # latexmk -> build/main.pdf, copied to build/book.pdf (what sync-pdfs.ps1 copies)

Check afterwards:  grep -E "\.tex:[0-9]+:|undefined|Overfull" build/main.log
(The continuous-scroll build, scroll.py, was dropped on 2026-12-22.)
"""
import os, shutil, subprocess, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
code = subprocess.call(['latexmk', '-pdf', '-outdir=build', '-interaction=nonstopmode', '-file-line-error', 'main.tex'])
if code == 0:
    try:
        shutil.copyfile('build/main.pdf', 'build/book.pdf')
    except OSError as e:
        print(f'Could not update build/book.pdf: {e}')
sys.exit(code)
