from flask import Flask, request, render_template
from services import update_rates, convert_currency, get_last_update
from db import init_db

app = Flask(__name__)

init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/update")
def update():
    update_rates()
    return {"status": "ok"}


@app.route("/last-update")
def last_update():
    return {"last_update": get_last_update()}


@app.route("/convert")
def convert():
    from_cur = request.args.get("from")
    to_cur = request.args.get("to")
    amount = float(request.args.get("amount"))

    result = convert_currency(from_cur, to_cur, amount)

    if result is None:
        return {"error": "Currency not found"}

    return {"result": result}


if __name__ == "__main__":
    app.run(debug=True)
