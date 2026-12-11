from threading import RLock

from flask import Flask, abort, g, redirect, render_template, request, url_for

from warehouse.demo_data import demo_warehouse
from warehouse.models import Product
from warehouse.service import Warehouse


def create_app(store: Warehouse | None = None) -> Flask:
    app = Flask(__name__)
    app.extensions["warehouse"] = demo_warehouse() if store is None else store
    lock = RLock()

    @app.before_request
    def start_operation():
        lock.acquire()
        g.operation_locked = True

    @app.teardown_request
    def finish_operation(error):
        if g.pop("operation_locked", False):
            lock.release()

    @app.get("/")
    def overview():
        warehouse = app.extensions["warehouse"]
        return render_template("overview.html", store=warehouse, totals=warehouse.summary())

    @app.get("/inventory")
    def inventory():
        return render_template("inventory.html", stocks=app.extensions["warehouse"].inventory.values())

    @app.errorhandler(ValueError)
    def invalid_operation(error):
        return render_template("error.html", message=str(error)), 400

    @app.post("/inventory/products")
    def add_product():
        form = request.form
        threshold = integer(form["threshold"]) if form.get("threshold") else None
        product = Product(form["sku"], form["name"], form["category"], threshold)
        app.extensions["warehouse"].register(product, integer(form["initial"]))
        return redirect(url_for("inventory"), 303)

    @app.post("/inventory/receive")
    def receive():
        app.extensions["warehouse"].receive(request.form["sku"], integer(request.form["count"]))
        return redirect(url_for("inventory"), 303)

    @app.get("/orders")
    def orders():
        warehouse = app.extensions["warehouse"]
        completed = [order for order in reversed(warehouse.orders.values()) if not order.active]
        return render_template("orders.html", pending=warehouse.pending(), completed=completed,
                               stocks=warehouse.inventory.values())

    @app.post("/orders")
    def create_order():
        warehouse = app.extensions["warehouse"]
        order = warehouse.create_order(form_quantities(), request.form["priority"])
        return redirect(url_for("order_details", order_id=order.id), 303)

    @app.get("/orders/<int:order_id>")
    def order_details(order_id):
        warehouse = app.extensions["warehouse"]
        order = warehouse.orders.get(order_id)
        if order is None:
            abort(404)
        return render_template("order.html", order=order, store=warehouse)

    @app.post("/orders/<int:order_id>/<action>")
    def update_order(order_id, action):
        warehouse = app.extensions["warehouse"]
        if order_id not in warehouse.orders:
            abort(404)
        if action == "reserve":
            warehouse.reserve(order_id)
        elif action == "cancel":
            warehouse.cancel(order_id)
        elif action == "ship-all":
            warehouse.ship(order_id)
        elif action == "ship":
            warehouse.ship(order_id, form_quantities())
        elif action == "return":
            warehouse.return_goods(order_id, form_quantities())
        else:
            abort(404)
        return redirect(url_for("order_details", order_id=order_id), 303)

    @app.post("/demo/reset")
    def reset_demo():
        app.extensions["warehouse"] = demo_warehouse()
        return redirect(url_for("overview"), 303)

    return app


def integer(value: str) -> int:
    try:
        return int(value)
    except ValueError:
        raise ValueError("Enter a whole number for the quantity.") from None


def form_quantities() -> dict[str, int]:
    return {key[4:]: integer(value) for key, value in request.form.items()
            if key.startswith("qty:") and value.strip()}
