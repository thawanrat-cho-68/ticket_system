from django.urls import path
from . import views

urlpatterns = [
    path('pay/<int:order_id>/', views.payment_process, name='payment-process'),
]