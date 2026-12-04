#20261203_kpopmodder: Centralize the allowed source/output path policy without weakening escape and link checks.
"""Validate build paths; no file content or manifest schema handling."""

from pathlib import PurePosixPath


RUNTIME_ROOTS = frozenset(('common', 'events', 'history', 'interface', 'localisation',
                           'map', 'gfx', 'portraits', 'music', 'sound'))
RUNTIME_SUFFIXES = frozenset(('.txt', '.yml', '.gfx', '.gui', '.asset', '.csv', '.lua'))


def checked_path(root, value, *, source):
    if not isinstance(value, str) or '\\' in value:
        raise ValueError(f'Expected a relative POSIX path: {value!r}')
    rel = PurePosixPath(value)
    if (rel.is_absolute() or not rel.parts or rel.as_posix() != value
            or any(p in ('.', '..') or ':' in p for p in rel.parts)):
        raise ValueError(f'Unsafe path: {value!r}')
    path = root.joinpath(*rel.parts)
    cursor = path
    while cursor != root:
        if cursor.is_symlink() or getattr(cursor, 'is_junction', lambda: False)():
            raise ValueError(f'Links are not allowed in build paths: {value!r}')
        cursor = cursor.parent
    if not path.resolve().is_relative_to(root):
        raise ValueError(f'Path escapes the repository: {value!r}')
    if source:
        if rel.parts[:2] != ('src', 'runtime') or rel.suffix != '.part':
            raise ValueError(f'Fragment must be under src/runtime/ and end in .part: {value}')
    elif rel.parts[0] not in RUNTIME_ROOTS or rel.suffix not in RUNTIME_SUFFIXES:
        raise ValueError(f'Output is not an allowed runtime text file: {value}')
    return path
