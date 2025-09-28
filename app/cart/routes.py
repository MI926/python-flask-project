from flask import render_template
from . import cart_bp

@cart_bp.route("/")
def show_cart():
    return render_template("cart/cart.html")
