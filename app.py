from threading import RLock

from flask import Flask

from warehouse.demo_data import demo_warehouse
from warehouse.service import Warehouse


def create_app(store: Warehouse | None = None) -> Flask:
    app = Flask(__name__)
    app.extensions["warehouse"] = demo_warehouse() if store is None else store
    lock = RLock()

    @app.before_request
    def start_operation():
        lock.acquire()

    @app.teardown_request
    def finish_operation(error):
        lock.release()

    @app.get("/")
    def overview():
        return "Smart Warehouse"

    return app
