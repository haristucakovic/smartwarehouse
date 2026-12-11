from threading import RLock

from flask import Flask, g, render_template

from warehouse.demo_data import demo_warehouse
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

    return app
