from flask import Flask, request, jsonify
from commands import create_cart, add_product, remove_product, finalize_cart
from queries import view_cart
import uuid

app = Flask(__name__)


@app.route("/cart/create", methods=["POST"])
def create_new_cart():
    user_id = str(uuid.uuid4())
    create_cart(user_id)
    return jsonify({"user_id": user_id})


@app.route("/cart/<user_id>/add", methods=["POST"])
def add_to_cart(user_id):
    data = request.json
    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)
    add_product(user_id, product_id, quantity)
    return jsonify({"message": "Produkt dodany."})


@app.route("/cart/<user_id>/remove", methods=["POST"])
def remove_from_cart(user_id):
    data = request.json
    product_id = data.get("product_id")
    remove_product(user_id, product_id)
    return jsonify({"message": "Produkt usunięty."})


@app.route("/cart/<user_id>/view", methods=["GET"])
def view_user_cart(user_id):
    cart_data = view_cart(user_id)
    return jsonify(cart_data)


@app.route("/cart/<user_id>/finalize", methods=["POST"])
def finalize_user_cart(user_id):
    finalize_cart(user_id)
    return jsonify({"message": "Koszyk sfinalizowany."})


if __name__ == "__main__":
    app.run(debug=True)
