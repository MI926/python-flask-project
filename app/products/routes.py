from flask import render_template
from . import products_bp

@products_bp.route("/")
def list_products():
    return render_template("products/list.html")

@products_bp.route("/<int:id>")
def product_detail(id):
    return render_template("products/detail.html", product_id=id)
