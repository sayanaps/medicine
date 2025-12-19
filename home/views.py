from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import HttpResponse
from .models import*
from django.shortcuts import render, redirect, get_object_or_404
from .models import Prescription
from home.models import Order 
from django.shortcuts import render
from .models import Medicine
from django.db.models import Q
from .models import Cart, Medicine, Order
from .models import Product, Order, OrderItem, Address
from .models import Order, Payment



# Create your views here.

def index(request):
    return render(request,'index.html')

def reg_view(request):
    if request.method=='POST':
        FullName=request.POST.get('name')
        MobileNumber=request.POST.get('mobile')
        Email=request.POST.get('email')
        password=request.POST.get('password')
        Address=request.POST.get('Address')

        # save the db
        obj=reg_tbl.objects.create(
           FullName=FullName,
        #table_rows=html
           MobileNumber=MobileNumber,
           Email=Email,
           password=password,
           Address=Address
        )
        obj.save()
        return render(request,'login.html')
    return render(request,'register.html')

ADMIN_EMAIL='MedAdmin@gmail.com'
ADMIN_PWD='admin888'

def login_view(request):
    if request.method=='POST':
        Email=request.POST.get('email')
        password=request.POST.get('password')
        if Email==ADMIN_EMAIL and password==ADMIN_PWD:
            request.session['role']='admin'
            request.session['Email']=Email
            return redirect('admin_home')

        obj=reg_tbl.objects.filter(Email=Email,password=password)
        if obj.exists():
            user=obj.first()
            request.session['role']='user'
            request.session['mail']= user.Email
            request.session['user_id']=user.id
            return redirect('user_home')
        else:
            msg='invalid mail and password'
        return render(request,'login.html',{'msg':msg})
    return render(request,'login.html')

def admin_home(request):
    prescriptions = Prescription.objects.all()
    return render(request, 'admin_home.html', {'prescriptions': prescriptions})

def view_total_users(request):
    total_users = User.objects.filter(is_staff=False).count()
    users = User.objects.filter(is_staff=False)

    return render(request, 'view_total_users.html', {
        'total_users': total_users,
        'users': users
    })

def view_total_medicines(request):
    medicines = Medicine.objects.all()
    total_medicines = medicines.count()

    return render(request, 'view_total_medicines.html', {
        'medicines': medicines,
        'total_medicines': total_medicines
    })

def manage_medicines(request):
    medicines = Medicine.objects.all()
    return render(request, 'manage_medicines.html', {'medicines': medicines})

def add_medicine(request):
    if request.method == 'POST':
        Medicine.objects.create(
            name=request.POST['name'],
            category=request.POST['category'],
            description=request.POST['description'],
            price=request.POST['price'],
            stock=request.POST['stock']
        )
        return redirect('manage_medicines')

    return render(request, 'add_medicine.html')

def edit_medicine(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)

    if request.method == 'POST':
        medicine.name = request.POST['name']
        medicine.category = request.POST['category']
        medicine.description = request.POST['description']
        medicine.price = request.POST['price']
        medicine.stock = request.POST['stock']
        medicine.save()
        return redirect('manage_medicines')

    return render(request, 'edit_medicine.html', {'medicine': medicine})

def delete_medicine(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    medicine.delete()
    return redirect('manage_medicines')

def view_pending_prescriptions(request):
    prescriptions = Prescription.objects.filter(status='Pending').order_by('-uploaded_on')
    return render(request, "view_pending_prescriptions.html", {"prescriptions": prescriptions})


def approve_prescription(request, pk):
    pres = get_object_or_404(Prescription, pk=pk)
    pres.status = 'Approved'
    pres.save()
    return redirect('view_pending_prescriptions')

def reject_prescription(request, pk):
    pres = get_object_or_404(Prescription, pk=pk)
    pres.status = 'Rejected'
    pres.save()
    return redirect('view_pending_prescriptions')

def view_total_orders(request):
    orders = Order.objects.all().order_by('-order_date')
    return render(request, 'admin_orders.html', {'orders': orders})

def verify_prescriptions(request):
    prescriptions = Prescription.objects.filter(status='Pending').order_by('-uploaded_on')
    return render(request, "verify_prescriptions.html", {"prescriptions": prescriptions})

# Approve prescription
def approve_prescription(request, pk):
    pres = get_object_or_404(Prescription, pk=pk)
    if request.method == "POST":
        pres.status = "Approved"
        pres.admin_remark = request.POST.get("admin_remark", "")
        pres.verified_on = timezone.now()
        pres.save()
        return redirect('verify_prescriptions')
    return render(request, "prescription_approve.html", {"prescription": pres})

# Reject prescription
def reject_prescription(request, pk):
    pres = get_object_or_404(Prescription, pk=pk)
    if request.method == "POST":
        pres.status = "Rejected"
        pres.admin_remark = request.POST.get("admin_remark", "")
        pres.verified_on = timezone.now()
        pres.save()
        return redirect('verify_prescriptions')
    return render(request, "prescription_reject.html", {"prescription": pres})

def view_orders(request):
    orders = Order.objects.all().order_by('-order_date')
    return render(request, "admin_orders.html", {"orders": orders})

def update_order_status(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    if request.method == "POST":
        new_status = request.POST.get("status")
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
        return redirect('view_orders')
    return render(request, "update_order_status.html", {"order": order, "status_choices": Order.STATUS_CHOICES})

def user_home(request):
    return render(request,'user_home.html')


def display_medicines(request):
    medicines = Medicine.objects.all()
    return render(request, 'display_medicines.html', {
        'medicines': medicines
    })

def search_medicines(request):
    query = request.GET.get('q', '')

    medicines = Medicine.objects.filter(
        Q(name__icontains=query) |
        Q(category__icontains=query)
    ) if query else Medicine.objects.all()

    context = {
        'medicines': medicines,
        'query': query
    }
    return render(request, 'search_medicines.html', context)

def add_to_cart(request, med_id):
    medicine = get_object_or_404(Medicine, id=med_id)

    if medicine.stock <= 0:
        messages.error(request, "Medicine out of stock")
        return redirect('display_medicines')

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        medicine=medicine
    )

    if not created:
        if cart_item.quantity + 1 > medicine.stock:
            messages.warning(request, "Not enough stock available")
            return redirect('view_cart')
        cart_item.quantity += 1
    else:
        cart_item.quantity = 1

    cart_item.save()
    messages.success(request, "Medicine added to cart")
    return redirect('view_cart')

def view_cart(request):
    cart_items = Cart.objects.filter(user=request.user)

    total_price = 0
    for item in cart_items:
        total_price += item.medicine.price * item.quantity

    return render(request, 'user/cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })

def update_cart_quantity(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)

    if request.method == "POST":
        qty = int(request.POST.get('quantity'))

        if qty <= 0:
            cart_item.delete()
        elif qty > cart_item.medicine.stock:
            messages.error(request, "Stock not available")
        else:
            cart_item.quantity = qty
            cart_item.save()

    return redirect('view_cart')

def remove_from_cart(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    cart_item.delete()
    messages.success(request, "Item removed from cart")
    return redirect('view_cart')

def place_order(request):
    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        messages.warning(request, "Cart is empty")
        return redirect('view_cart')

    for item in cart_items:
        if item.quantity > item.medicine.stock:
            messages.error(request, f"Not enough stock for {item.medicine.name}")
            return redirect('view_cart')

    for item in cart_items:
        Order.objects.create(
            user=request.user,
            medicine=item.medicine,
            quantity=item.quantity,
            total_price=item.quantity * item.medicine.price,
            address=request.POST.get('address'),
            status='Pending'
        )

        item.medicine.stock -= item.quantity
        item.medicine.save()

    cart_items.delete()   # ✅ AUTO CLEAR CART

    messages.success(request, "Order placed successfully")
    return redirect('track_orders')

def upload_prescription(request):
    if request.method == 'POST':
        form = PrescriptionUploadForm(request.POST, request.FILES)
        if form.is_valid():
            prescription = form.save(commit=False)
            prescription.user = request.user  # safe now, because user is logged in
            prescription.save()
            return redirect('user_home')
    else:
        form = PrescriptionUploadForm()
    
    return render(request, 'upload_prescription.html', {'form': form})

def place_order(request):
    products = Product.objects.filter(stock__gt=0)
    addresses = Address.objects.filter(user=request.user)
    
    if request.method == 'POST':
        address_id = request.POST.get('address')
        address = get_object_or_404(Address, id=address_id)
        order = Order.objects.create(user=request.user, address=address)
        
        # Example: adding all products as 1 quantity each (replace with cart logic)
        for product in products:
            OrderItem.objects.create(order=order, product=product, quantity=1)
            product.stock -= 1
            product.save()
        
        return redirect('order_history')
    
    return render(request, 'place_order.html', {'products': products, 'addresses': addresses})


def update_order_status(request, order_id, status):
    order = get_object_or_404(Order, id=order_id)
    if status in dict(Order._meta.get_field('status').choices).keys():
        order.status = status
        order.save()
    return redirect('order_history')


def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'order_history.html', {'orders': orders})

def make_payment(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    # If payment already exists, redirect to order history
    if hasattr(order, 'payment'):
        return redirect('order_history')

    if request.method == 'POST':
        method = request.POST.get('method')
        # Calculate total amount
        amount = sum(item.product.price * item.quantity for item in order.items.all())
        
        # Create Payment
        payment = Payment.objects.create(
            order=order,
            method=method,
            amount=amount,
            status='Success',  # In real system, this is updated after gateway confirmation
            transaction_id=f"TXN{order.id}{order.user.id}"  # Example transaction ID
        )
        
        # Update Order status after successful payment
        order.status = 'Processing'
        order.save()
        
        return redirect('order_history')

    # GET request - show payment options
    return render(request, 'payment.html', {'order': order})