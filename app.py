from flask import Flask, render_template
app = Flask(__name__)



@app.route("/")
def home():
    return render_template("index.html")

@app.route("/shop")
def shop():
    return render_template("shop.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/product")
def product():
    return render_template("product.html")

@app.route("/journal")
def journal():
    return render_template("journal.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/faq")
def faq():
    return render_template("faq.html")

@app.route("/cart")
def cart():
    return render_template("cart.html")

if __name__=="__main__":
    app.run(debug=True)