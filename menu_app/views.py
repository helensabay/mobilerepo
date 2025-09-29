from django.db import models


class MenuItem(models.Model):
    menuitem_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=5, decimal_places=2)
    is_available = models.BooleanField(default=True)
    image_url = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Supplier(models.Model):
    supp_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Inventory(models.Model):
    inv_item_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=20)
    quantity = models.IntegerField()
    reorder_level = models.IntegerField()
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class MenuItemIngredient(models.Model):
    menuitem = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    inventory_item = models.ForeignKey(Inventory, on_delete=models.CASCADE)
    qty_required = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        unique_together = ('menuitem', 'inventory_item')

    def __str__(self):
        return f"{self.qty_required} of {self.inventory_item} for {self.menuitem}"


class InventoryTransaction(models.Model):
    inv_txn_id = models.AutoField(primary_key=True)
    qty_change = models.IntegerField()
    txn_type = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)
    inventory_item = models.ForeignKey(Inventory, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.txn_type} ({self.qty_change})"
