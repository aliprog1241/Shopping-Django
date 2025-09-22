from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Order

def checkout(request, pk):
    order = get_object_or_404(Order, pk=pk)
    total_price = sum(
        item.product.price * item.quantity
        for item in order.orderitem_set.all()
    )
    return JsonResponse({'total_price': f'{total_price:.2f}'})
