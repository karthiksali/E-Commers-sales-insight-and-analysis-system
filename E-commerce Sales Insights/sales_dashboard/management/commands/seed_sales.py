from datetime import date, timedelta
from decimal import Decimal
from django.core.management.base import BaseCommand
from sales_dashboard.models import SalesRecord

class Command(BaseCommand):
    help = 'Insert sample real-world sales data for testing dashboard analysis'

    def handle(self, *args, **kwargs):
        rows = [
            ('ORD1001',0,'Rahul','Bengaluru','Karnataka','Electronics','Bluetooth Speaker',2,1800,100,'UPI'),
            ('ORD1002',1,'Anita','Hyderabad','Telangana','Fashion','Sports Shoes',1,2500,150,'Card'),
            ('ORD1003',2,'Kiran','Chennai','Tamil Nadu','Grocery','Rice Bag 25kg',3,1450,0,'Cash'),
            ('ORD1004',3,'Meena','Bengaluru','Karnataka','Electronics','Smart Watch',1,3200,200,'UPI'),
            ('ORD1005',4,'John','Mumbai','Maharashtra','Home Appliances','Mixer Grinder',1,4100,300,'Net Banking'),
            ('ORD1006',5,'Priya','Pune','Maharashtra','Fashion','Cotton Shirt',4,799,99,'UPI'),
            ('ORD1007',6,'Sameer','Delhi','Delhi','Electronics','Wireless Mouse',5,650,50,'Card'),
            ('ORD1008',7,'Nisha','Bengaluru','Karnataka','Grocery','Cooking Oil 5L',2,850,0,'Cash'),
            ('ORD1009',8,'Arjun','Chennai','Tamil Nadu','Home Appliances','Electric Kettle',2,1200,100,'UPI'),
            ('ORD1010',9,'Farah','Hyderabad','Telangana','Electronics','Power Bank',3,999,99,'Card'),
        ]
        for order_id, days, customer, city, state, category, product, qty, price, discount, payment in rows:
            SalesRecord.objects.get_or_create(
                order_id=order_id,
                defaults={
                    'sale_date': date.today() - timedelta(days=days),
                    'customer_name': customer,
                    'city': city,
                    'state': state,
                    'category': category,
                    'product_name': product,
                    'quantity': qty,
                    'unit_price': Decimal(price),
                    'discount': Decimal(discount),
                    'payment_mode': payment,
                }
            )
        self.stdout.write(self.style.SUCCESS('Sample sales data inserted successfully.'))
