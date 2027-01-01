"""
product_images.py - finds the photograph of a product (Products pages only).

HOW IT WORKS (simple)
---------------------
Every product has a "slug" made from its name, for example
    "Virgin Coconut Oil"            ->  virgin-coconut-oil
    "Coconut Oil (Hair and Skin)"   ->  coconut-oil-hair-and-skin

If a file with that name exists in  static/img/products/  (.webp, .jpg, .jpeg
or .png), the Products pages show it. If it does not exist, a clean
"photo coming soon" panel is shown instead, so a broken-image icon can never appear.

The full list of file names is in  PRODUCT_PHOTO_GUIDE.txt
Use  tools/import_photos.py  to crop, resize and compress your photos.
"""

import os
import re

from flask import url_for

PHOTO_FOLDER = os.path.join("static", "img", "products")
EXTENSIONS = (".webp", ".jpg", ".jpeg", ".png")


def slugify(name):
    """'Coconut Oil (Edible)' -> 'coconut-oil-edible'"""
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def register_product_images(app):
    folder = os.path.join(app.root_path, PHOTO_FOLDER)

    def product_photo(name):
        """Return the web address of the product photo, or None if there is none yet."""
        slug = slugify(name)
        for ext in EXTENSIONS:
            path = os.path.join(folder, slug + ext)
            if os.path.isfile(path):
                version = int(os.path.getmtime(path))  # new photo shows immediately
                return url_for("static", filename=f"img/products/{slug}{ext}", v=version)
        return None

    app.jinja_env.globals["product_photo"] = product_photo
    app.jinja_env.globals["product_slug"] = slugify
