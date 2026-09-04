from base import *


def resolve_footer(path: Path):
    print(path)
    path_dir = path.parent
    path_dir_rel = ('Home' / path_dir.relative_to(root_dir)).parts

    parts = [f'[{p}](./{p})' for p in path_dir_rel]

    footer_dir = path_dir / '_Footer.md'
    with footer_dir.open('w', encoding='utf-8') as f:
        print(' > '.join(parts), file=f)


each_file(resolve_footer)
