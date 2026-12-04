#20261203_kpopmodder: Validate the ordered manifest, duplicate assignments and orphan fragments before byte assembly.
"""Read source declarations; retain output and fragment order verbatim."""

import json
from pathlib import Path
from typing import NamedTuple

from .paths import checked_path


class OutputSpec(NamedTuple):
    name: str
    path: Path
    parts: tuple[Path, ...]


def load_manifest(root, manifest_path):
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    if (not isinstance(manifest, dict) or type(manifest.get('version')) is not int
            or manifest.get('version') != 1 or not isinstance(manifest.get('outputs'), list)):
        raise ValueError('Unsupported runtime manifest schema')
    seen_outputs, seen_parts, result = set(), set(), []
    for entry in manifest['outputs']:
        if not isinstance(entry, dict):
            raise ValueError('Each output must be an object')
        output = checked_path(root, entry['path'], source=False)
        name = str(output.resolve()).casefold()
        if name in seen_outputs:
            raise ValueError(f'Duplicate output: {entry["path"]}')
        seen_outputs.add(name)
        if (not isinstance(entry.get('responsibility'), str) or not entry['responsibility'].strip()
                or not isinstance(entry.get('parts'), list) or not entry['parts']):
            raise ValueError(f'Missing responsibility or fragments: {entry["path"]}')
        parts, output_parts = [], set()
        for part in entry['parts']:
            source = checked_path(root, part, source=True)
            key = part.casefold()
            if key in output_parts:
                raise ValueError(f'Fragment listed more than once in {entry["path"]}: {part}')
            output_parts.add(key)
            seen_parts.add(key)
            parts.append(source)
        result.append(OutputSpec(entry['path'], output, tuple(parts)))
    orphans = {p.relative_to(root).as_posix().casefold()
               for p in (root / 'src/runtime').rglob('*.part')} - seen_parts
    if orphans:
        raise ValueError('Unlisted source fragments: ' + ', '.join(sorted(orphans)))
    return result, len(seen_parts)
