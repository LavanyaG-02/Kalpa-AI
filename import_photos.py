"""
tools/import_photos.py - prepares product photographs for the Products page.

WHAT IT DOES
------------
1. Reads the photos you put in the folder   product_photos_inbox/
   (the file name must be the product "slug", e.g.  virgin-coconut-oil.jpg
    - see PRODUCT_PHOTO_GUIDE.txt for the exact name of every product).
2. Fixes phone-camera rotation, crops to a 3:4 portrait shape (the same for every
   product) and, if the photo is large, shrinks it to 750 x 1000 pixels.
   Small photos are never enlarged (that would only make them blurry).
3. Saves a compressed JPEG into   static/img/products/   (about 80-150 KB each,
   so the page loads fast).
4. Adds a line for each photo to  static/img/products/CREDITS.txt  so you keep
   a record of where every photo came from and its licence.

HOW TO RUN (Windows, from the project folder)
---------------------------------------------
    python tools\\import_photos.py            (convert the photos in the inbox)
    python tools\\import_photos.py --check    (show which products still need a photo)

Needs the Pillow package, for THIS TOOL ONLY (the website itself does not need it):
    pip install Pillow
"""

import difflib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from PIL import Image, ImageOps  # noqa: E402

from product_images import slugify  # noqa: E402
from shop_data import PRODUCTS  # noqa: E402

INBOX = os.path.join(ROOT, "product_photos_inbox")
OUT = os.path.join(ROOT, "static", "img", "products")
CREDITS = os.path.join(OUT, "CREDITS.txt")
WIDTH, HEIGHT = 750, 1000          # 3:4 portrait (maximum size)
MIN_WIDTH = 500                    # warn below this (the photo would look soft)
KNOWN = {slugify(p[0]): p[0] for p in PRODUCTS}
EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff")


def have_photo(slug):
    return any(os.path.isfile(os.path.join(OUT, slug + e)) for e in (".webp", ".jpg", ".jpeg", ".png"))


def check():
    print("Product photo status\n" + "-" * 60)
    missing = 0
    for slug, name in KNOWN.items():
        ok = have_photo(slug)
        missing += 0 if ok else 1
        print(f"  [{'OK' if ok else '--'}] {slug:<40} {name}")
    print("-" * 60)
    print(f"{len(KNOWN) - missing} of {len(KNOWN)} products have a photo.")


def convert(path, slug):
    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        width = im.width
        # crop to 3:4 around the centre; shrink only if larger than the maximum
        crop_w = min(im.width, im.height * 3 // 4)
        crop_h = crop_w * 4 // 3
        left, top = (im.width - crop_w) // 2, (im.height - crop_h) // 2
        im = im.crop((left, top, left + crop_w, top + crop_h))
        if crop_w > WIDTH:
            im = im.resize((WIDTH, HEIGHT), Image.LANCZOS)
    target = os.path.join(OUT, slug + ".jpg")
    im.save(target, "JPEG", quality=82, optimize=True, progressive=True)
    return width, os.path.getsize(target) // 1024


def main():
    os.makedirs(INBOX, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    if "--check" in sys.argv:
        check()
        return
    files = [f for f in sorted(os.listdir(INBOX)) if f.lower().endswith(EXTENSIONS)]
    if not files:
        print(f"No photos found in {INBOX}\nPut your photos there (named like virgin-coconut-oil.jpg) and run again.")
        check()
        return
    done = 0
    for f in files:
        stem = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(f)[0].lower()).strip("-")
        if stem not in KNOWN:
            hint = difflib.get_close_matches(stem, KNOWN.keys(), n=1)
            print(f"  SKIPPED  {f}  - no product with this name." + (f" Did you mean '{hint[0]}'?" if hint else ""))
            continue
        try:
            width, kb = convert(os.path.join(INBOX, f), stem)
        except Exception as error:  # a damaged or unsupported file
            print(f"  FAILED   {f}  - {error}")
            continue
        warn = "  (low resolution - use a larger photo if you can)" if width < MIN_WIDTH else ""
        print(f"  OK       {f}  ->  static/img/products/{stem}.jpg  ({kb} KB){warn}")
        with open(CREDITS, "a", encoding="utf-8") as c:
            c.write(f"{stem}.jpg | source: (write the photographer / website here) | licence: (write the licence here)\n")
        done += 1
    print(f"\nConverted {done} photo(s).\n")
    check()


if __name__ == "__main__":
    main()
