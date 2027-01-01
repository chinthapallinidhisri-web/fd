from flask import Flask, render_template_string, request, redirect
app = Flask(__name__)
menu = {
    1: {"name": "Pizza", "price": 200},
    2: {"name": "Burger", "price": 100},
    3: {"name": "Biryani", "price": 180},
    4: {"name": "Sandwich", "price": 80}
}
cart = []
@app.route("/")
def home():
    items = ""
    for item_id, food in menu.items():
        items += f"""
        <p>{food['name']} - Rs.{food['price']}
        <a href='/add/{item_id}'>Add to Cart</a></p>
        """
    return f"<h1>Food Delivery Website</h1>{items}<a href='/cart'>View Cart</a>"
@app.route("/add/<int:item_id>")
def add(item_id):
    if item_id in menu:
        cart.append(menu[item_id])
    return redirect("/")
@app.route("/cart")
def view_cart():
    total = sum(item["price"] for item in cart)
    items = "".join(
        f"<p>{item['name']} - Rs.{item['price']}</p>"
        for item in cart
    )
    return f"<h1>Your Cart</h1>{items}<h3>Total: Rs.{total}</h3><a href='/'>Continue Shopping</a>"
if __name__ == "__main__":
    app.run(debug=True)


