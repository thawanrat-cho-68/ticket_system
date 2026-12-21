from django.shortcuts import render, get_object_or_404, redirect
from django.db import transaction
from events.models import Event
from .models import Order
from .forms import OrderCreateForm

def order_create(request, event_id):
    event = get_object_or_404(Event, pk=event_id)
    error_message = None

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            qty = form.cleaned_data['quantity']
            with transaction.atomic():
                event_locked = Event.objects.select_for_update().get(pk=event.pk)
                if event_locked.available_tickets >= qty:
                    order = form.save(commit=False)
                    order.event = event_locked
                    order.total_price = event_locked.price * qty
                    order.save()

                    event_locked.available_tickets -= qty
                    event_locked.save()
                    return redirect('order-success', order_id=order.pk)
                else:
                    error_message = f"ขออภัย บัตรคงเหลือไม่เพียงพอ (เหลือเพียง {event_locked.available_tickets} ใบ)"
    else:
        form = OrderCreateForm()

    return render(request, 'orders/order_form.html', {
        'event': event,
        'form': form,
        'error_message': error_message
    })

def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, 'orders/order_success.html', {'order': order})