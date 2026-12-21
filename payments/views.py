import uuid
from django.shortcuts import render, get_object_or_404, redirect
from orders.models import Order
from .models import Payment

def payment_process(request, order_id):
    order = get_object_or_404(Order, pk=order_id)

    if request.method == 'POST':
        if order.status == 'PENDING':
            Payment.objects.create(
                order=order,
                amount=order.total_price,
                payment_method=request.POST.get('payment_method', 'PromptPay QR'),
                transaction_ref=f"TXN-{uuid.uuid4().hex[:10].upper()}"
            )
            order.status = 'PAID'
            order.save()
        return redirect('order-success', order_id=order.pk)

    return render(request, 'payments/payment_form.html', {'order': order})