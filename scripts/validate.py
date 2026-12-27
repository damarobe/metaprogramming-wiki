from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]
assert not list(root.rglob('*.pdf')), 'PDF distribution prohibited'
inventory = json.loads((root/'metadata/slide-inventory.json').read_text(encoding='utf-8'))
assert len(inventory) == 469
assert len(list((root/'docs/lectures').glob('*.md'))) == 11
for row in inventory:
    assert (root/'docs/assets/slides'/row['image']).is_file(), row
print(f'Validated {len(inventory)} slide images, all 11 chapters, and no PDF files.')
