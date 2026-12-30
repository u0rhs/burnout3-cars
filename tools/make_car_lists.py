#!/usr/bin/env python3
"""Writes car-lists/<pack>.md from the packs' car.ini files: each car's name, its donor's class and car, and whether it
has an engine sound of its own. Run it on a folder that holds pack folders (one maker's, for example):

    python3 -I tools/make_car_lists.py <folder with "0 Blacklist Cars", "1 Burnout 2 Cars", ...> [look.csv]

look.csv (for the beta and prototype packs): a CSV with the columns folder, why and, if given, different (a short
phrase: "other paints", "other livery", "other front bumper"). Without `different` the phrase comes from `why`.

A pack folder not in PACKS stops it: add the pack there first (its file name, title and maker).

Reads only car.ini files; writes only into car-lists/. The car files themselves never go into this repository."""
import pathlib
import re
import sys

# the game's classes, as SELECT CAR names them (the donor's folder on the disc)
CLASSES = {'COMP': 'Compact', 'MSCL': 'Muscle', 'CUPE': 'Coupe', 'SPRT': 'Sports', 'SUPR': 'Super',
           'HSPC': 'Special', 'HEVY': 'Heavyweight'}
# the pack folders' names (without their number) -> (file, title, maker)
PACKS = {'Blacklist Cars': ('blacklist', 'Blacklist', 'Braia'), 'Burnout 2 Cars': ('burnout-2', 'Burnout 2', 'Braia'),
         'Burnout Legends Cars': ('burnout-legends', 'Burnout Legends', 'Braia'),
         'Revenge and Dominator Cars': ('revenge-and-dominator', 'Revenge and Dominator', 'Braia; the Revenge cars were also ported by oob (Fresh_Burnout3)'),
         'Traffic Cars': ('traffic', 'Traffic', 'Braia'),
         'Burnout 3 Beta Cars': ('burnout-3-beta', 'Burnout 3 Beta', 'oob (Fresh_Burnout3)'),
         'Revenge Prototype Cars': ('revenge-prototypes', 'Revenge Prototypes', 'oob (Fresh_Burnout3)'),
         'Super Type 1 DX and GT Cars': ('super-type-1-dx-gt', 'Super Type 1 DX and GT', 'Azzie')}
# a pack whose cars drive with handling of their own through a mod: its list says so
OWN_HANDLING = {'super-type-1-dx-gt': 'Super Type 1 DX and GT: driving (super-type-1-dxgt.b3mod)'}
# a pack whose cars are early versions of finished ones: its list says what differs from the finished car
DIFF_PACKS = {'burnout-3-beta', 'revenge-prototypes'}


def read_ini(path):
    out = {}
    for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
        if '=' in line and not line.lstrip().startswith(('#', ';')):
            k, v = line.split('=', 1)
            out[k.strip().lower()] = v.strip()
    return out


def read_diff(path):
    import csv
    out = {}
    if not path:
        return out
    with open(path, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            d = (r.get('different') or '').strip()
            if not d:
                why = (r.get('why') or '').lower()
                d = 'other paints' if 'other paints' in why else 'looks different' if 'looks different' in why else ''
            out[r['folder'].strip()] = d
    return out


def read_build(path):
    """look.csv's `build` column, if it has one: the build a car comes from (June 8 build, Crash and Burn, Japanese beta)"""
    import csv
    out = {}
    if not path:
        return out
    with open(path, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            if (r.get('build') or '').strip():
                out[r['folder'].strip()] = r['build'].strip()
    return out


def main(src, dst, diff_csv=None):
    diff = read_diff(diff_csv)
    build = read_build(diff_csv)
    totals = []
    for pack in sorted(p for p in src.iterdir() if p.is_dir()):
        key = re.sub(r'^\d+\s+', '', pack.name)
        if key not in PACKS:
            sys.exit(f'unknown pack folder: {pack.name}')
        slug, title, maker = PACKS[key]
        rows = []
        numbers = 0   # cars with driving numbers of their own (car.ini's [driving]: keys "group|name")
        for car in sorted(c for c in pack.iterdir() if c.is_dir()):
            ini = read_ini(car / 'car.ini')
            numbers += any('|' in k for k in ini)
            cls, _, num = ini['donor'].partition('/')
            own = 'yes' if 'hwd' in ini and 'lwd' in ini else ''
            extra = f" {diff.get(car.name, '')} |" if slug in DIFF_PACKS else ''
            frm = slug in DIFF_PACKS and any(k in build for k in [c.name for c in pack.iterdir()])
            if frm:
                extra = f" {build.get(car.name, '')} |" + extra
            rows.append(f"| {len(rows) + 1} | {ini['name']} | {CLASSES.get(cls.upper(), cls)} | {cls.upper()}/{num.upper()} | {own} |{extra} `{car.name}` |")
        classes = {}
        for r in rows:
            c = r.split(' | ')[2]
            classes[c] = classes.get(c, 0) + 1
        drive = (f'Each one drives with {maker}\'s own handling numbers (in its `car.ini`: Burnout 3 Native 1.6.2 and newer; on 1.6.1 '
                 f'the mod {OWN_HANDLING[slug]} gives them the same), on its donor, the game\'s car it was made to replace; online every '
                 f'player\'s copy drives it with the donor\'s handling. They race against rivals of the donor\'s class.'
                 if slug in OWN_HANDLING and numbers == len(rows) else
                 f'With the mod {OWN_HANDLING[slug]} on, they drive with handling of their own; without it, with the handling of '
                 f'their donor, the game\'s car they were made to replace. They race against rivals of the donor\'s class.'
                 if slug in OWN_HANDLING else
                 'Each one drives with the handling of its donor, the game\'s car it was made to replace, and races against '
                 'rivals of its donor\'s class.')
        body = (f'# {title}: {len(rows)} cars\n\nAll cars by {maker}. {drive} Generated from the cars\' `car.ini` files by '
                f'`tools/make_car_lists.py`.\n\n'
                f'By class: ' + ', '.join(f'{c} {n}' for c, n in sorted(classes.items(), key=lambda x: -x[1])) + '.\n\n' +
                ('| # | Name | Class | Donor | Own engine sound | From | Different from the finished car | Folder |\n|---|---|---|---|---|---|---|---|\n'
                 if slug in DIFF_PACKS and any(k in build for k in [c.name for c in pack.iterdir()]) else
                 '| # | Name | Class | Donor | Own engine sound | Different from the finished car | Folder |\n|---|---|---|---|---|---|---|\n'
                 if slug in DIFF_PACKS else '| # | Name | Class | Donor | Own engine sound | Folder |\n|---|---|---|---|---|---|\n') + '\n'.join(rows) + '\n')
        (dst / f'{slug}.md').write_text(body, encoding='utf-8')
        totals.append((title, len(rows)))
    print(', '.join(f'{t} {n}' for t, n in totals), '=', sum(n for _, n in totals))


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(pathlib.Path(sys.argv[1]), pathlib.Path(__file__).resolve().parent.parent / 'car-lists',
         sys.argv[2] if len(sys.argv) == 3 else None)
