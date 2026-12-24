Review the following unmerged Python change. Work only with this prompt. Report functional defects and edge cases, inventory invariant violations, severity, user-visible consequences, and concrete corrections. Distinguish supported findings from questions. Include a small example for each defect.

The warehouse accepts a supplier manifest as a list of (SKU, delivered units) lines. A valid manifest books every line in available stock. A rejected manifest leaves the warehouse as it was. SKUs are case-insensitive. Each quantity must be a positive integer excluding booleans. Reserved units belong to orders and physical units equal available plus reserved. Empty manifests may be no-ops. Warehouse.stock strips and uppercases its argument, returns a mutable inventory record and raises ValueError for an unknown SKU. Warehouse.receive uses stock(sku) and increments available by quantity(count), which validates the count before returning it. The store fixture starts MON at 100 and KEY at 5.

```diff
diff --git a/tests/test_receiving_batch.py b/tests/test_receiving_batch.py
new file mode 100644
index 0000000..80995ba
--- /dev/null
+++ b/tests/test_receiving_batch.py
@@ -0,0 +1,5 @@
+def test_receive_batch_distinct_products_books_each_delivery(store):
+    store.receive_batch([("MON", 10), ("KEY", 2)])
+
+    assert store.stock("MON").available == 110
+    assert store.stock("KEY").available == 7
diff --git a/warehouse/service.py b/warehouse/service.py
index 23f459c..c3d8a76 100644
--- a/warehouse/service.py
+++ b/warehouse/service.py
@@ -27,6 +27,11 @@ class Warehouse:
         stock = self.stock(sku)
         stock.available += quantity(count)
 
+    def receive_batch(self, deliveries: list[tuple[str, int]]) -> None:
+        receipts = {sku.strip().upper(): count for sku, count in deliveries}
+        for sku, count in receipts.items():
+            self.receive(sku, count)
+
     def create_order(
         self, quantities: dict[str, int], priority: OrderPriority = OrderPriority.NORMAL
     ) -> Order:
```
