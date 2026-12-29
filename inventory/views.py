from django.shortcuts import render, redirect, get_object_or_404
from django.db import models, transaction
from .models import Product, Supplier, Order
from .forms import ProductForm, OrderForm, SupplierForm
from django.contrib import messages
from django.core.mail import send_mail


def home(request):
    total_products = Product.objects.count()

    active_orders = Order.objects.filter(
        status__in=['Pending', 'Processing']
    ).count()

    low_stock_items = Product.objects.filter(
        stock_quantity__lte=models.F('minimum_stock')
    ).count()

    low_stock_products = Product.objects.filter(
        stock_quantity__lte=models.F('minimum_stock')
    )
    recent_orders = Order.objects.all().order_by('-order_date')[:5]

    total_suppliers = Supplier.objects.count()

    context = {
        'total_products': total_products,
        'active_orders': active_orders,
        'low_stock_items': low_stock_items,
        'low_stock_products': low_stock_products,
        'total_suppliers': total_suppliers,
        'recent_orders': recent_orders,
    }

    return render(request, 'inventory/home.html', context)


def product_list(request):
    products = Product.objects.all().order_by('name')

    return render(request, 'inventory/product_list.html', {
        'products': products
    })


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()

    return render(request, 'inventory/add_product.html', {
        'form': form
    })

def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)

        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)

    return render(request, 'inventory/edit_product.html', {
        'form': form,
        'product': product
    })
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'inventory/delete_product.html', {
        'product': product
    })

def add_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                order = form.save(commit=False)

                product = Product.objects.select_for_update().get(
                    pk=order.product_id
                )

                if order.quantity <= 0:
                    form.add_error('quantity', 'Quantity must be greater than zero.')

                elif order.quantity > product.stock_quantity:
                    form.add_error(
                        'quantity',
                        'Not enough stock available.'
                    )

                else:
                    order.product = product
                    order.status = 'Pending'
                    order.save()

                    product.stock_quantity -= order.quantity
                    product.save()

                    return redirect('order_list')

    else:
        form = OrderForm()

    return render(request, 'inventory/add_order.html', {
        'form': form
    })
def order_list(request):
    orders = Order.objects.all().order_by('-order_date')

    return render(request, 'inventory/order_list.html', {
        'orders': orders
    })
def update_order_status(request, pk):
    if request.method == 'POST':
        with transaction.atomic():
            order = get_object_or_404(
                Order.objects.select_for_update(),
                pk=pk
            )

            new_status = request.POST.get('status')

            if new_status in dict(Order.STATUS_CHOICES):
                if order.status != 'Cancelled' and new_status == 'Cancelled':
                    product = Product.objects.select_for_update().get(
                        pk=order.product_id
                    )
                    product.stock_quantity += order.quantity
                    product.save()

                elif order.status == 'Cancelled' and new_status != 'Cancelled':
                    product = Product.objects.select_for_update().get(
                        pk=order.product_id
                    )

                    if order.quantity <= product.stock_quantity:
                        product.stock_quantity -= order.quantity
                        product.save()
                    else:
                        return redirect('order_list')

                order.status = new_status
                order.save()

    return redirect('order_list')
def supplier_list(request):
    suppliers = Supplier.objects.all().order_by('name')
    return render(request, 'inventory/supplier_list.html', {
        'suppliers': suppliers
    })
def add_supplier(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('supplier_list')
    else:
        form = SupplierForm()

    return render(request, 'inventory/add_supplier.html', {
        'form': form
    })
def edit_supplier(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)

    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            return redirect('supplier_list')
    else:
        form = SupplierForm(instance=supplier)

    return render(request, 'inventory/edit_supplier.html', {
        'form': form,
        'supplier': supplier
    })
def delete_supplier(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)

    if request.method == 'POST':
        supplier.delete()
        return redirect('supplier_list')

    return render(request, 'inventory/delete_supplier.html', {
        'supplier': supplier
    })
def supplier_detail(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    products = Product.objects.filter(supplier=supplier).order_by('name')

    return render(request, 'inventory/supplier_detail.html', {
        'supplier': supplier,
        'products': products
    })
def update_stock(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 0))
        action = request.POST.get('action')

        if quantity > 0:
            if action == 'add':
                product.stock_quantity += quantity
            elif action == 'remove' and quantity <= product.stock_quantity:
                product.stock_quantity -= quantity

            product.save()

        return redirect('product_list')

    return render(request, 'inventory/update_stock.html', {
        'product': product
    })
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if name and email and subject and message:
            send_mail(
                subject,
                f"From: {name}\nEmail: {email}\n\n{message}",
                None,
                ['smartstock@example.com'],
                fail_silently=False,
            )

            messages.success(request, 'Your message has been submitted successfully!')
            return redirect('home')
        else:
            messages.error(request, 'Please fill in all fields.')

    return redirect('home')