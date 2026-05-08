from django.db import models

class SalesRecord(models.Model):
    PAYMENT_CHOICES = [
        ('Cash', 'Cash'), ('UPI', 'UPI'), ('Card', 'Card'), ('Net Banking', 'Net Banking'),
    ]
    order_id = models.CharField(max_length=30, unique=True)
    sale_date = models.DateField()
    customer_name = models.CharField(max_length=100)
    city = models.CharField(max_length=80)
    state = models.CharField(max_length=80, default='')
    category = models.CharField(max_length=80)
    product_name = models.CharField(max_length=120)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_mode = models.CharField(max_length=30, choices=PAYMENT_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def gross_amount(self):
        return self.quantity * self.unit_price

    @property
    def net_sales(self):
        return self.gross_amount - self.discount

    def __str__(self):
        return f'{self.order_id} - {self.product_name}'
