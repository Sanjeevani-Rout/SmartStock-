
from django import forms
from .models import Product, Order, Supplier


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name',
            'category',
            'sku',
            'price',
            'stock_quantity',
            'minimum_stock',
            'supplier',
        ]


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'customer_name',
            'product',
            'quantity',
            'status',
        ]
class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = [
            'name',
            'email',
            'phone',
            'address',
        ]        
