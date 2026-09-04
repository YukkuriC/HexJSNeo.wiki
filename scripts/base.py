from pathlib import Path

root_dir = (Path(__file__) / '../..').resolve()


def each_file(callback):
    for g in root_dir.glob('**/*.md'):
        gp = Path(g)
        if gp.name.startswith('_'):
            continue
        callback(g)
