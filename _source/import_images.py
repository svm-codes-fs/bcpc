"""Unpack the photo zips saved from the old site into assets/img/, sized for the web.

Usage:  python _source/import_images.py <zip> [<zip> ...]

Each zip entry is named by its path under wp-content/uploads/ (for example
2024/09/05.jpg). The script writes the photo to assets/img/<same path> and
records old path -> new path in _source/images.json, which build.py uses to
point every page at the local copy.

- Large photos are scaled down to 1600px on the longest side.
- Opaque PNG photos over 300 KB are saved as JPEG (logos keep transparency).
- Phone-camera rotation (EXIF) is applied, so photos stay upright.
- Names with non-ASCII characters get a short ASCII name.
"""
import hashlib
import io
import json
import os
import re
import sys
import zipfile

from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'img')
MANIFEST = os.path.join(ROOT, '_source', 'images.json')
MAX_SIDE = 1600


def local_name(path):
    folder, name = path.rsplit('/', 1)
    stem, ext = os.path.splitext(name)
    if not re.fullmatch(r'[A-Za-z0-9._-]+', stem):
        stem = 'img-' + hashlib.md5(path.encode()).hexdigest()[:10]
    return folder, stem, ext.lower()


def has_alpha(im):
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        alpha = im.convert('RGBA').getchannel('A')
        return alpha.getextrema()[0] < 255
    return False


def process(path, data, taken):
    folder, stem, ext = local_name(path)
    im = Image.open(io.BytesIO(data))
    im = ImageOps.exif_transpose(im)
    resized = max(im.size) > MAX_SIDE
    if resized:
        im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)

    as_jpeg = ext in ('.jpg', '.jpeg') or (ext == '.png' and len(data) > 300_000 and not has_alpha(im))
    if as_jpeg:
        new_ext = '.jpg' if ext == '.png' else ext
        rel = f'{folder}/{stem}{new_ext}'
        if ext == '.png' and rel in taken:          # a real .jpg already has this name
            rel = f'{folder}/{stem}-png{new_ext}'
        if not resized and ext != '.png' and len(data) <= 400_000:
            blob = data                               # already small: keep the original bytes
        else:
            buf = io.BytesIO()
            im.convert('RGB').save(buf, 'JPEG', quality=82, optimize=True, progressive=True)
            blob = buf.getvalue()
    else:
        rel = f'{folder}/{stem}{ext}'
        if resized:
            buf = io.BytesIO()
            im.save(buf, 'PNG', optimize=True)
            blob = buf.getvalue()
        else:
            blob = data
    dest = os.path.join(OUT, *rel.split('/'))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, 'wb') as f:
        f.write(blob)
    return rel, len(data), len(blob)


def main(zips):
    manifest = json.load(open(MANIFEST, encoding='utf-8')) if os.path.exists(MANIFEST) else {}
    entries = []
    for z in zips:
        with zipfile.ZipFile(z) as zf:
            entries += [(n, zf.read(n)) for n in zf.namelist() if not n.endswith('/')]
    # names that already exist as real .jpg files, so converted PNGs don't overwrite them
    taken = {'/'.join(local_name(n)[:2]) + local_name(n)[2] for n, _ in entries}
    before = after = 0
    for name, data in entries:
        rel, a, b = process(name, data, taken)
        manifest[name] = rel
        before += a
        after += b
    with open(MANIFEST, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=1, sort_keys=True)
    print(f'{len(entries)} photos: {before / 1048576:.1f} MB -> {after / 1048576:.1f} MB in assets/img '
          f'({len(manifest)} in manifest)')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
