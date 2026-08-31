import json
import traceback

path = r'C:\Users\Jabulani.Mcineka\workspace\Complete-guide-to-python-for-data-engineering\Hands_on_File.ipynb'
with open(path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

ns = {}
for i, cell in enumerate(nb.get('cells', []), 1):
    src = ''.join(cell.get('source', []))
    if cell.get('cell_type') != 'code' or not src.strip():
        continue
    try:
        exec(compile(src, f'<cell {i}>', 'exec'), ns)
        print(f'CELL {i}: OK')
    except Exception as e:
        print(f'CELL {i}: ERROR: {type(e).__name__}: {e}')
        traceback.print_exc(limit=1)
