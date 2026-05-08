from django.contrib import admin
from .models import SalesRecord

@admin.register(SalesRecord)
class SalesRecordAdmin(admin.ModelAdmin):
    list_display = ('order_id', 'sale_date', 'customer_name', 'category', 'product_name', 'quantity', 'unit_price', 'discount', 'payment_mode')
    list_filter = ('category', 'payment_mode', 'city', 'state', 'sale_date')
    search_fields = ('order_id', 'customer_name', 'product_name', 'city')
    ordering = ('-sale_date',)

admin.site.site_header = 'Sales Analytics Admin'
admin.site.site_title = 'Sales Admin'
admin.site.index_title = 'Manage Sales Data'
