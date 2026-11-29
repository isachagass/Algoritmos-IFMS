from pathlib import Path
import os

pasta = Path('dados')
pasta.mkdir(parents=True, exist_ok=True)

arquivo = pasta / 'estoque.txt'

with open( arquivo, 'w', encoding='utf-8') as novo:
    novo.write("Novooooo")
