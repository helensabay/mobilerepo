from django.db import models
from users.models import User


class PickupSlot(models.Model):
    pickupslot_id = models.AutoField(primary_key=True)
    time = models.TimeField()
    capacity = models.IntegerField()

    def __str__(self):
        return f"{self.time} (cap: {self.capacity})"


class Staff(models.Model):
    staff_id = models.AutoField(primary_key=True)
    fullname = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    assigned_station = models.CharField(max_length=50)

    def __str__(self):
        return self.fullname


class Order(models.Model):
    order_id = models.AutoField(primary_key=True)
    status = models.CharField(max_length=50)
    date = models.DateField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    pickup_slot = models.ForeignKey(PickupSlot, on_delete=models.CASCADE)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)

    def __str__(self):
        return f"Order {self.order_id} - {self.status}"


class OrderItem(models.Model):
    order_item_id = models.AutoField(primary_key=True)
    quantity = models.IntegerField()
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    # MenuItem will be linked later from menu_app

    def __str__(self):
        return f"Item {self.order_item_id} (Order {self.order.order_id})"
