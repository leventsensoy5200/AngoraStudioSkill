"""Offline lookup of community hero suggestions (Python 3.10+)."""
import argparse
import json
from pathlib import Path
import unicodedata

CATALOG = Path(__file__).resolve().parent / 'catalog' / 'heroes.tr.json'


def normalize(value):
    # Turkish dotted/dotless I are treated as equivalent for search only.
    return ' '.join(unicodedata.normalize('NFC', value).replace('İ', 'i').replace('I', 'ı').casefold().replace('ı', 'i').split())


def entries():
    return json.loads(CATALOG.read_text(encoding='utf-8'))['entries']


def lookup(sector):
    key = normalize(sector)
    if not key:
        raise ValueError('Sector cannot be empty')
    return [row for row in entries() if normalize(row['sector']) == key]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sector', nargs='?', help='Exact sector name in Turkish')
    parser.add_argument('--list', action='store_true', help='List all suggestions')
    args = parser.parse_args()
    if args.list == (args.sector is not None):
        parser.error('Choose a sector or --list')
    try:
        matches = entries() if args.list else lookup(args.sector)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(matches, ensure_ascii=False, indent=2))
    return 0 if matches else 1


if __name__ == '__main__':
    raise SystemExit(main())
