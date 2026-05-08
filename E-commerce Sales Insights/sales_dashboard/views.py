from decimal import Decimal
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, F, DecimalField, ExpressionWrapper
from django.shortcuts import render, redirect, get_object_or_404
from .forms import SalesRecordForm
from .models import SalesRecord

sales_expr = ExpressionWrapper(F('quantity') * F('unit_price') - F('discount'), output_field=DecimalField(max_digits=12, decimal_places=2))

def grouped_sales(field):
    return list(
        SalesRecord.objects.values(field)
        .annotate(total_sales=Sum(sales_expr), total_quantity=Sum('quantity'), orders=Count('id'))
        .order_by('-total_sales')
    )

@login_required
def dashboard(request):
    records = SalesRecord.objects.all().order_by('-sale_date')
    total_sales = records.aggregate(total=Sum(sales_expr))['total'] or Decimal('0')
    total_orders = records.count()
    total_quantity = records.aggregate(total=Sum('quantity'))['total'] or 0
    avg_order = total_sales / total_orders if total_orders else 0

    context = {
        'total_sales': total_sales,
        'total_orders': total_orders,
        'total_quantity': total_quantity,
        'avg_order': avg_order,
        'category_sales': grouped_sales('category'),
        'product_sales': grouped_sales('product_name')[:10],
        'city_sales': grouped_sales('city')[:10],
        'payment_sales': grouped_sales('payment_mode'),
        'recent_sales': records[:8],
        'labels_category': [x['category'] for x in grouped_sales('category')],
        'data_category': [float(x['total_sales'] or 0) for x in grouped_sales('category')],
        'labels_payment': [x['payment_mode'] for x in grouped_sales('payment_mode')],
        'data_payment': [float(x['total_sales'] or 0) for x in grouped_sales('payment_mode')],
    }
    return render(request, 'sales_dashboard/dashboard.html', context)

@login_required
def add_sale(request):
    form = SalesRecordForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Sales record added successfully.')
        return redirect('dashboard')
    return render(request, 'sales_dashboard/sale_form.html', {'form': form, 'title': 'Add Sales Data'})

@login_required
def edit_sale(request, pk):
    sale = get_object_or_404(SalesRecord, pk=pk)
    form = SalesRecordForm(request.POST or None, instance=sale)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Sales record updated successfully.')
        return redirect('sales_list')
    return render(request, 'sales_dashboard/sale_form.html', {'form': form, 'title': 'Edit Sales Data'})

@login_required
def delete_sale(request, pk):
    sale = get_object_or_404(SalesRecord, pk=pk)
    if request.method == 'POST':
        sale.delete()
        messages.success(request, 'Sales record deleted successfully.')
        return redirect('sales_list')
    return render(request, 'sales_dashboard/delete_confirm.html', {'sale': sale})

@login_required
def sales_list(request):
    records = SalesRecord.objects.all().order_by('-sale_date')
    q = request.GET.get('q', '').strip()
    if q:
        records = records.filter(product_name__icontains=q) | records.filter(customer_name__icontains=q) | records.filter(category__icontains=q) | records.filter(city__icontains=q)
    return render(request, 'sales_dashboard/sales_list.html', {'records': records, 'q': q})
