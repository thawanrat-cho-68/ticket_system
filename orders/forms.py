from django import forms
from .models import Order

class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'customer_email', 'quantity']
        labels = {
            'customer_name': 'ชื่อ-นามสกุล ผู้จอง',
            'customer_email': 'อีเมลสำหรับรับตั๋ว',
            'quantity': 'จำนวนตั๋วที่ต้องการ (ใบ)',
        }
        