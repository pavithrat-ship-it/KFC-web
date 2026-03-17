from flask import Flask, render_template, redirect, request, url_for
import mysql.connector

app = Flask(__name__)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Care123",
    database="kfc_db"
)

cursor = db.cursor()

# MENU DATA
menu = [
{"id":1,"name":"Hot Crispy Chicken","price":199,"image":"chicken.jpg"},
{"id":2,"name":"Zinger Burger","price":149,"image":"burger.jpg"},
{"id":3,"name":"Chicken Wings","price":129,"image":"wings.jpg"},
{"id":4,"name":"Chicken Popcorn","price":99,"image":"popcorn.jpg"},
{"id":5,"name":"Chicken Bucket","price":399,"image":"bucket.jpg"},
{"id":6,"name":"Chicken Wrap","price":179,"image":"wrap.jpg"},
{"id":7,"name":"Spicy Wings","price":139,"image":"spicywings.jpg"},
{"id":8,"name":"French Fries","price":89,"image":"fries.jpg"}
]

cart = []

# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# MENU PAGE
@app.route("/menu")
def menu_page():
    return render_template("menu.html", menu=menu)


# ADD TO CART
@app.route("/add_to_cart/<int:id>")
def add_to_cart(id):

    for item in menu:
        if item["id"] == id:
            cart.append(item)
            break

    return redirect(url_for("cart_page"))


# CART PAGE
@app.route("/cart")
def cart_page():

    total = sum(item["price"] for item in cart)

    return render_template("cart.html", cart=cart, total=total)


# CHECKOUT PAGE
@app.route("/checkout")
def checkout():

    total = sum(item["price"] for item in cart)

    return render_template("checkout.html", total=total)


# PLACE ORDER (SAVE TO DATABASE)
@app.route("/place_order", methods=["POST"])
def place_order():

    if len(cart) == 0:
        return redirect(url_for("menu_page"))

    name = request.form.get("name")
    phone = request.form.get("phone")
    address = request.form.get("address")
    payment = request.form.get("payment")

    total = sum(item["price"] for item in cart)

    sql = """
    INSERT INTO orders (name, phone, address, payment_method, total_amount)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (name, phone, address, payment, total)

    cursor.execute(sql, values)
    db.commit()

    cart.clear()

    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)