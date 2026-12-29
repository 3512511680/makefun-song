# one-line song on repeat
from pathlib import Path; TEXT = 'Bohemian Rhapsody by Queen — six minutes, four genres, and I still press replay just to nail the opera section alone in my kitchen at midnight.'; Path('/output').mkdir(parents=True, exist_ok=True); Path('/output/entry.txt').write_text(TEXT, encoding='utf-8'); print(TEXT)
