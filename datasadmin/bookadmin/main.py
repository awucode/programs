from pathlib import Path
from json import loads,dumps

f = Path("books.json")
if not f.exists():
    f.write_text("{}")

books = loads(f.read_text())
