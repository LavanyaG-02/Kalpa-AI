"""
shop.py - Products page, cart, checkout, demo payment and orders.

All shop pages are added to the Flask app by register_shop(app), which is
called once from app.py.

Notes for beginners:
- The cart is kept in the browser "session" (a signed cookie), not in the database.
- An order is saved in the database only when the customer presses "Place order".
- The payment page is a DEMO. It never asks for card numbers and no money moves.
"""

import re
import secrets
from datetime import datetime

from flask import (abort, flash, redirect, render_template, request, session,
                   url_for)

import shop_db
from product_images import register_product_images
from shop_data import CATEGORIES

MAX_QTY = 50


def register_shop(app):
    shop_db.init_db(app)
    app.teardown_appcontext(shop_db.close_db)

    def db():
        return shop_db.get_db(app)

    # ---------- small helpers ----------
    def csrf_token():
        """A secret value stored in the session and sent with every form (blocks forged posts)."""
        if "csrf" not in session:
            session["csrf"] = secrets.token_hex(16)
        return session["csrf"]

    def check_csrf():
        sent = request.form.get("csrf", "")
        if not sent or not secrets.compare_digest(sent, session.get("csrf", "")):
            abort(400)

    app.jinja_env.globals["csrf_token"] = csrf_token
    register_product_images(app)  # product photo lookup (used only by the Products pages)

    @app.context_processor
    def cart_count():
        return {"cart_count": sum(session.get("cart", {}).values())}

    def get_cart_lines():
        """Return (lines, total). Each line is a product row plus quantity and line total."""
        cart = session.get("cart", {})
        lines, total = [], 0
        for product_id, qty in cart.items():
            product = db().execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
            if product is None:
                continue
            qty = max(1, min(int(qty), MAX_QTY, product["stock"]))
            line_total = product["price"] * qty
            lines.append({"product": product, "qty": qty, "line_total": line_total})
            total += line_total
        return lines, total

    def my_order(order_no):
        """An order can be opened only by the browser that placed it or looked it up with the phone number."""
        if order_no not in session.get("my_orders", []):
            abort(404)
        order = db().execute("SELECT * FROM orders WHERE order_no = ?", (order_no,)).fetchone()
        if order is None:
            abort(404)
        items = db().execute("SELECT * FROM order_items WHERE order_id = ?", (order["id"],)).fetchall()
        return order, items

    def remember_order(order_no):
        mine = session.get("my_orders", [])
        if order_no not in mine:
            mine.append(order_no)
        session["my_orders"] = mine[-20:]

    # ---------- catalogue ----------
    @app.route("/products")
    def products():
        search = request.args.get("q", "").strip()[:60]
        category = request.args.get("category", "")
        sort = request.args.get("sort", "name")

        sql, params = "SELECT * FROM products WHERE 1=1", []
        if search:
            sql += " AND (name LIKE ? OR short_text LIKE ? OR uses LIKE ?)"
            params += [f"%{search}%"] * 3
        if category in CATEGORIES:
            sql += " AND category = ?"
            params.append(category)
        order_by = {"price_low": "price ASC", "price_high": "price DESC"}.get(sort, "name ASC")
        rows = db().execute(sql + " ORDER BY " + order_by, params).fetchall()
        return render_template("products.html", products=rows, categories=CATEGORIES,
                               search=search, category=category, sort=sort)

    @app.route("/products/<int:product_id>")
    def product_detail(product_id):
        product = db().execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        if product is None:
            abort(404)
        related = db().execute(
            "SELECT * FROM products WHERE category = ? AND id != ? LIMIT 3",
            (product["category"], product_id)).fetchall()
        return render_template("product_detail.html", product=product, related=related)

    # ---------- cart ----------
    @app.route("/cart")
    def cart():
        lines, total = get_cart_lines()
        return render_template("cart.html", lines=lines, total=total)

    @app.route("/cart/add/<int:product_id>", methods=["POST"])
    def cart_add(product_id):
        check_csrf()
        product = db().execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        if product is None:
            abort(404)
        try:
            qty = int(request.form.get("quantity", 1))
        except ValueError:
            qty = 1
        qty = max(1, min(qty, MAX_QTY))
        cart_data = dict(session.get("cart", {}))
        new_qty = min(cart_data.get(str(product_id), 0) + qty, MAX_QTY, product["stock"])
        if product["stock"] < 1:
            flash(f"Sorry, {product['name']} is out of stock.", "error")
            return redirect(request.referrer or url_for("products"))
        cart_data[str(product_id)] = new_qty
        session["cart"] = cart_data
        flash(f"Added {product['name']} to your cart.", "success")
        return redirect(request.form.get("next") if request.form.get("next", "").startswith("/") and not request.form.get("next", "").startswith("//") else url_for("cart"))

    @app.route("/cart/update", methods=["POST"])
    def cart_update():
        check_csrf()
        cart_data = {}
        for key, value in request.form.items():
            if key.startswith("qty_") and key[4:].isdigit():
                try:
                    qty = int(value)
                except ValueError:
                    continue
                if qty > 0:
                    cart_data[key[4:]] = min(qty, MAX_QTY)
        session["cart"] = cart_data
        flash("Cart updated.", "success")
        return redirect(url_for("cart"))

    @app.route("/cart/remove/<int:product_id>", methods=["POST"])
    def cart_remove(product_id):
        check_csrf()
        cart_data = dict(session.get("cart", {}))
        cart_data.pop(str(product_id), None)
        session["cart"] = cart_data
        flash("Item removed.", "success")
        return redirect(url_for("cart"))

    # ---------- checkout ----------
    @app.route("/checkout", methods=["GET", "POST"])
    def checkout():
        lines, total = get_cart_lines()
        if not lines:
            flash("Your cart is empty.", "error")
            return redirect(url_for("products"))

        form = {"name": "", "phone": "", "address": "", "pincode": ""}
        errors = []
        if request.method == "POST":
            check_csrf()
            form = {k: request.form.get(k, "").strip() for k in form}
            if not 2 <= len(form["name"]) <= 80:
                errors.append("Please enter your name (2 to 80 characters).")
            if not re.fullmatch(r"[6-9]\d{9}", form["phone"]):
                errors.append("Enter a valid 10-digit Indian mobile number.")
            if not 10 <= len(form["address"]) <= 250:
                errors.append("Please enter your full address (10 to 250 characters).")
            if not re.fullmatch(r"\d{6}", form["pincode"]):
                errors.append("Enter a valid 6-digit PIN code.")

            if not errors:
                connection = db()
                try:
                    connection.execute("BEGIN")
                    # Check stock again inside the transaction, then reduce it.
                    for line in lines:
                        row = connection.execute("SELECT stock FROM products WHERE id = ?",
                                                 (line["product"]["id"],)).fetchone()
                        if row["stock"] < line["qty"]:
                            raise ValueError(f"Only {row['stock']} of {line['product']['name']} left in stock.")
                    order_no = "KV" + datetime.now().strftime("%y%m%d") + secrets.token_hex(2).upper()
                    cursor = connection.execute(
                        "INSERT INTO orders (order_no, customer_name, phone, address, pincode, total, status) "
                        "VALUES (?, ?, ?, ?, ?, ?, 'Awaiting payment')",
                        (order_no, form["name"], form["phone"], form["address"], form["pincode"], total))
                    for line in lines:
                        p = line["product"]
                        connection.execute(
                            "INSERT INTO order_items (order_id, product_id, name, unit, price, quantity) "
                            "VALUES (?, ?, ?, ?, ?, ?)",
                            (cursor.lastrowid, p["id"], p["name"], p["unit"], p["price"], line["qty"]))
                        connection.execute("UPDATE products SET stock = stock - ? WHERE id = ?",
                                           (line["qty"], p["id"]))
                    connection.commit()
                except ValueError as problem:
                    connection.rollback()
                    errors.append(str(problem))
                else:
                    session["cart"] = {}
                    remember_order(order_no)
                    return redirect(url_for("payment", order_no=order_no))
        return render_template("checkout.html", lines=lines, total=total, form=form, errors=errors)

    # ---------- demo payment ----------
    @app.route("/pay/<order_no>", methods=["GET", "POST"])
    def payment(order_no):
        order, items = my_order(order_no)
        if order["status"] != "Awaiting payment":
            return redirect(url_for("order_done", order_no=order_no))
        if request.method == "POST":
            check_csrf()
            method = request.form.get("method", "")
            if method not in ("UPI", "Card", "Cash on delivery"):
                abort(400)
            status = "Placed - pay on delivery" if method == "Cash on delivery" else "Paid (demo)"
            db().execute("UPDATE orders SET payment_method = ?, status = ? WHERE id = ?",
                         (method, status, order["id"]))
            db().commit()
            return redirect(url_for("order_done", order_no=order_no))
        return render_template("payment.html", order=order, items=items)

    @app.route("/order/<order_no>")
    def order_done(order_no):
        order, items = my_order(order_no)
        return render_template("order.html", order=order, items=items)

    @app.route("/orders", methods=["GET", "POST"])
    def orders():
        error = ""
        if request.method == "POST":
            check_csrf()
            order_no = request.form.get("order_no", "").strip().upper()
            phone = request.form.get("phone", "").strip()
            row = db().execute("SELECT * FROM orders WHERE order_no = ? AND phone = ?",
                               (order_no, phone)).fetchone()
            if row is None:
                error = "No order found. Check the order number and the phone number."
            else:
                remember_order(order_no)
                return redirect(url_for("order_done", order_no=order_no))
        mine = session.get("my_orders", [])
        rows = []
        if mine:
            marks = ",".join("?" * len(mine))
            rows = db().execute(f"SELECT * FROM orders WHERE order_no IN ({marks}) ORDER BY id DESC", mine).fetchall()
        return render_template("orders.html", orders=rows, error=error)
