from django import forms
from .models import SalesRecord

class SalesRecordForm(forms.ModelForm):
    class Meta:
        model = SalesRecord
        fields = ['order_id','sale_date','customer_name','city','state','category','product_name','quantity','unit_price','discount','payment_mode']
        widgets = {
            'sale_date': forms.DateInput(attrs={'type': 'date'}),
        }
