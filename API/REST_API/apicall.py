from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
cart = []


@app.route("/")
def index():
    return render_template("index.html", cart=cart)


@app.route("/api/add", methods=["POST"])
def add_to_cart():
    name = request.form.get("name", "").strip()

    if name:
        cart.append({"name": name})

    return redirect(url_for("index"))


@app.route("/api/delete", methods=["POST"])
def delete_from_cart():
    product_name = request.form.get("name", "")
    cart[:] = [product for product in cart if product["name"] != product_name]

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)