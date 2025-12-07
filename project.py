from pathlib import Path
from send2trash import send2trash

SCRIPT = Path(__file__).resolve()
ROOT = Path('.'.resolve())

for filepath in ROOT.glob('**/*'):
    if filepath.is_dir():
        continue
    if filepath.resolve() == SCRIPT:
        continue
    
    suffix = filepath.suffix.upper()
    suffix_path = (ROOT / suffix.strip('.'))
    suffix_path.mkdir(exist_ok=True)
    filepath.rename(suffix_path / filepath.name)
    
for d in sorted(ROOT.glob('**/*'), reverse=True):
    if d.is_dir():
        try:
            next(d.iterdir())
        except StopIteration:
            send2trash(str(d))